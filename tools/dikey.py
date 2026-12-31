#!/usr/bin/env python3
"""Nur Yolu dikey Shorts çizici (1440x2560, 30 fps, sesli).
Kullanım: python3 tools/dikey.py shorts/<ad>            -> shorts/<ad>/cikti/<ad>.mp4
          python3 tools/dikey.py shorts/<ad> --kare 3,30 -> shorts/<ad>/onizleme/t*.jpg (kontrol kareleri)
Girdi: shorts/<ad>/sahneler.json + ses.json (tts.py) + ses.mp3
sahneler.json: {"tts": "tts/<ad>.json", "sahneler": [{"parca": 0, "tip": "gorsel", "dosya": "gorsel/s01.png",
               "f0": [.5,.5], "f1": [.5,.45], "z": [1.0, 1.05]}, {"parca": 6, "tip": "ayet", "arapca": [...],
               "meal": "...", "kaynak": "..."}, {"parca": 7, "tip": "harita", "noktalar": ["MEKKE", "YEMEN"], "yol": false}],
               "efekt": [["vurgu_darbe", parca, kayma_sn, "vurgu"], ...], "kapak": "kapak.jpg"}
"klip": Flow klibi, büyütülmüş kareler ("dosya": "gorsel/x4/k1-%04d.jpg", "kare": kare sayısı). "acilis": 0 → ilk karede kararma yok.
Diğer tipler: "sayac" (deve ızgarası; "adimlar": [[parca, kayma_sn, sayı, "alt yazı"], ...]), "sa'y" (Safa–Merve arası yedi gidiş geliş).
"yazi": [{"metin": "360", "y": 330, "boy": 300, "say": 1.2, "an": 0.2, "renk": "sari"}]: görselin üstünde sabit yazı ("say": 0'dan sayma süresi).
İsteğe bağlı: sahnede "gecis": 0 (sert kesme; varsayılan 0,5 sn erime), "kapak": son 1 saniyede gösterilen kapak görseli.
Ses var olan bölümden kesilecekse önce tools/kes.py (tts alanı shorts/<ad>/parcalar.json olur).
Her sahne tts parçasının ilk kelimesinde başlar; bir sonraki sahneye kadar sürer. Geçiş 0,5 sn erime.
Yazılar sabit durur (ölçek/kayma yok), yalnız belirir: B1 geri bildirimi."""
import json, multiprocessing as mp, os, re, subprocess, sys, threading, wave
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)  # çoğaltılan süreçlerde OpenCV'nin kendi iş parçacıkları kilitleniyor; paralellik paralel_yaz'da
import dikey_harita as hr

W, H, FPS, GECIS = 1440, 2560, 30, 0.5
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(KOK, "yatay", "fontlar")
SR = 44100


def nrm(s):
    return re.sub(r"[^\wçğıöşüâîû]", "", s.lower().replace("’", "").replace("'", ""))


def zamanla(kl, plan):
    """her tts parçasının ilk kelimesinin ses.json'daki başlangıcı"""
    ws = [w for w in json.load(open(os.path.join(kl, "ses.json"), encoding="utf-8"))["words"] if w.get("type", "word") == "word"]
    nw = [nrm(w["text"]) for w in ws]
    parcalar = json.load(open(os.path.join(KOK, plan["tts"]), encoding="utf-8"))["parcalar"]
    bas, i = [], 0
    for p in parcalar:
        ilk = [nrm(x) for x in p["metin"].split()[:2]]
        while nw[i:i + len(ilk)] != ilk:
            i += 1
            assert i < len(nw), f"parça bulunamadı: {p['metin'][:30]}"
        bas.append(ws[i]["start"])
        i += len(p["metin"].split())
    return ws, bas


def kapla(path):
    """çıktının 2 katı boyda, 9:16 kırpılmış kaynak: küçülterek örneklenir, keskinlik kareden kareye oynamaz (B2 titreme düzeltmesi)"""
    im = cv2.imread(path); h, w = im.shape[:2]
    gh, gw = min(h, round(w * H / W)), min(w, round(h * W / H))
    im = im[(h - gh) // 2:(h - gh) // 2 + gh, (w - gw) // 2:(w - gw) // 2 + gw]
    return Image.fromarray(cv2.resize(im, (W * 2, H * 2), interpolation=cv2.INTER_LANCZOS4))


def kb_kare(im, sh, u):
    """sabit hızlı, yavaş yakınlaşma/uzaklaşma (u: 0..1)"""
    z = sh.get("z", [1.0, 1.05]); z = z[0] + (z[1] - z[0]) * u
    f0, f1 = sh.get("f0", [.5, .5]), sh.get("f1", [.5, .5])
    fx, fy = f0[0] + (f1[0] - f0[0]) * u, f0[1] + (f1[1] - f0[1]) * u
    w, h = im.size
    cw, ch = w / z, h / z
    x0 = min(max(fx * w - cw / 2, 0), w - cw); y0 = min(max(fy * h - ch / 2, 0), h - ch)
    return np.array(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)))


def yazi_rgba(metin, font, boy, renk, maxw, satir_ara=1.25, rtl=False, kontur=0, bant=False):
    f = ImageFont.truetype(font, boy, layout_engine=ImageFont.Layout.RAQM)
    if font.endswith("Montserrat.ttf"):
        f.set_variation_by_axes([800])
    yon = "rtl" if rtl else None
    satirlar, cur = [], ""
    for w in metin.split():  # sözcük kaydırma
        t = (cur + " " + w).strip()
        if f.getlength(t, direction=yon) <= maxw or not cur:
            cur = t
        else:
            satirlar.append(cur); cur = w
    satirlar.append(cur)
    lh = int(boy * satir_ara)
    im = Image.new("RGBA", (maxw + 40, lh * len(satirlar) + boy), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for k, s in enumerate(satirlar):
        tw = f.getlength(s, direction=yon)
        d.text(((im.width - tw) / 2, k * lh + boy * (0.35 if rtl else 0.1)), s, font=f, fill=renk, direction=yon, stroke_width=kontur, stroke_fill=(30, 19, 11, 255))
    a = np.array(im)
    ys = np.where(a[:, :, 3].max(1) > 0)[0]
    a = a[ys[0]:ys[-1] + 1] if len(ys) else a
    if bant:  # yazının arkasında yarı saydam koyu bant (açık zeminde de okunur)
        xs = np.where(a[:, :, 3].max(0) > 0)[0]; px, py = 44, 30; y = Image.fromarray(a[:, xs[0]:xs[-1] + 1])
        z = Image.new("RGBA", (y.width + 2 * px, y.height + 2 * py), (0, 0, 0, 0))
        ImageDraw.Draw(z).rounded_rectangle((0, 0, z.width - 1, z.height - 1), 34, fill=(12, 10, 8, 175)); z.alpha_composite(y, (px, py)); a = np.array(z)
    return a


def ust_uste(dst, rgba, cx, y, alfa=1.0):
    h, w = rgba.shape[:2]; x = int(cx - w / 2); y = int(y)
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0 or alfa <= 0:
        return
    r = rgba[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = r[:, :, 3:4] / 255 * alfa
    dst[y0:y1, x0:x1] = (dst[y0:y1, x0:x1] * (1 - a) + r[:, :, [2, 1, 0]] * a).astype(np.uint8)


def zemin_kart():
    """koyu kahverengi zemin (B1'de beğenilen)"""
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.42) / H) ** 2)
    zem = np.clip(1.15 - r * 1.3, 0.35, 1.0)[..., None] * np.array([24, 33, 46], np.float32)
    doku = cv2.GaussianBlur(np.random.default_rng(4).normal(0, 6, (H // 4, W // 4)).astype(np.float32), (0, 0), 1.2)
    return np.clip(zem + cv2.resize(doku, (W, H))[..., None], 0, 255).astype(np.uint8)  # sabit doku (titreme yok)


def ayet_kart(sh):
    """Amiri Arapça + meal + kaynak; "boy": yazı büyüklüğü çarpanı"""
    b = sh.get("boy", 1.0)
    zem = zemin_kart()
    ar = [yazi_rgba(s, os.path.join(FONT, "Amiri-Regular.ttf"), round(84 * b), (232, 196, 108, 255), 1300, rtl=True) for s in sh["arapca"]]
    meal = yazi_rgba(sh["meal"], os.path.join(FONT, "Lora-Italic-Variable.ttf"), round(62 * b), (246, 234, 208, 255), 1180, 1.35)
    kay = yazi_rgba(sh["kaynak"], os.path.join(FONT, "Cardo-Italic.ttf"), round(50 * b), (214, 178, 90, 255), 1200)
    return zem, ar, meal, kay


def deve_izgara(n):
    """10x10 deve; ilk n tanesi yanık"""
    if "z" not in _IZ:
        _IZ["z"] = zemin_kart()
        for ad in ("acik", "koyu"):
            im = Image.open(os.path.join(KOK, "tools", "varlik", f"deve_{ad}.png")); _IZ[ad] = np.array(im.resize((112, round(112 * im.height / im.width)), Image.LANCZOS))[:, :, :]
    if n not in _IZ:
        im = _IZ["z"].copy()
        for i in range(100):
            r, q = divmod(i, 10); ust_uste(im, _IZ["acik" if i < n else "koyu"], 720 + (q - 4.5) * 128, 640 + r * 108, 1.0 if i < n else 0.6)
        _IZ[n] = im
    return _IZ[n]


_IZ = {}


def oran(t, a, b):
    return float(np.clip((t - a) / max(b - a, 1e-6), 0, 1))


def fon_yap(plan, pbas, sure, fw, ws):
    """fon: kütüphane efektleri; konuşma varken kısılır, anlatım baskın"""
    N = int(sure * SR); fon = np.zeros(N, np.float32)
    for adi, p, kay, sev in plan.get("efekt", []):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(KOK, "ses-kutuphanesi", adi + ".mp3"), "-ac", "1",
                              "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, "<i2").astype(np.float32) / 32768; x = x / (np.abs(x).max() + 1e-9)
        x = x * {"vurgu": 0.28, "olay": 0.18, "hafif": 0.10, "ortam": 0.045}[sev]
        f = int(0.4 * SR); x[-f:] *= np.linspace(1, 0, f)
        i0 = int(max(pbas[p] + kay, 0) * SR); n = max(min(len(x), N - i0), 0); fon[i0:i0 + n] += x[:n]
    if plan.get("fon_kis"):  # konuşma sırasında fonun çarpanı (ör. 0.4)
        g = np.ones(N, np.float32)
        for w in ws:
            g[int(max(w["start"] - 0.15, 0) * SR):int((w["end"] + 0.2) * SR)] = plan["fon_kis"]
        kr = int(0.12 * SR); c = np.cumsum(np.r_[np.full(kr, g[0]), g, np.full(kr, g[-1])]); fon *= ((c[2 * kr:] - c[:-2 * kr]) / (2 * kr))[:N]
    with wave.open(fw, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((np.clip(fon, -1, 1) * 32767).astype("<i2").tobytes())

_KARE = None
def _kare_ciz(i): return _KARE(i)
def paralel_yaz(kare, n, boru, parca=8):
    """kare(0..n-1) -> bytes; bütün çekirdeklerde çizilir, boruya sırayla yazılır. En çok 64 kare bellekte bekler."""
    global _KARE
    _KARE = kare; sira = threading.Semaphore(64)
    def isler():
        for i in range(n): sira.acquire(); yield i
    with mp.get_context("fork").Pool(os.cpu_count() or 2) as havuz:
        try:
            for i, b in enumerate(havuz.imap(_kare_ciz, isler(), chunksize=parca)):
                boru.write(b); sira.release()
                if i % 300 == 0: print(i, flush=True)
        finally: sira.release(n)  # hata olursa iş dağıtıcı kilitli kalmasın


def main():
    kl = sys.argv[1]
    plan = json.load(open(os.path.join(kl, "sahneler.json"), encoding="utf-8"))
    ad = os.path.basename(os.path.normpath(kl))
    ws, pbas = zamanla(kl, plan)
    sure = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 os.path.join(kl, "ses.mp3")], capture_output=True, text=True).stdout) + plan.get("kuyruk", 0.8)  # döngülü Shorts: 0
    ks = 1.0 if plan.get("kapak") else 0.0; sure += ks
    sh = plan["sahneler"]
    for i, s in enumerate(sh):
        s["bas"] = 0.0 if i == 0 else pbas[s["parca"]] - 0.1
        s.setdefault("gecis", GECIS)
    if ks:
        sh.append({"tip": "gorsel", "dosya": plan["kapak"], "z": [1.0, 1.0], "bas": sure - ks, "gecis": 0.25})
    for a, b in zip(sh, sh[1:]):
        a["son"] = b["bas"]
    sh[-1]["son"] = sure
    for s in sh:
        assert s["son"] - s["bas"] > 0.9, s
    cache = {}
    RENK = {"sari": (255, 205, 60, 255), "krem": (246, 234, 208, 255), "beyaz": (255, 255, 255, 255)}

    def etiket(metin, boy, renk="beyaz", font="Archivo"):
        k = (metin, boy, renk, font)
        if k not in cache:
            yol = os.path.join(FONT, {"Archivo": "ArchivoBlack-Regular.ttf", "Cardo": "Cardo-Bold.ttf", "Montserrat": "Montserrat.ttf", "Amiri": "Amiri-Regular.ttf"}[font])
            cache[k] = yazi_rgba(metin, yol, boy, RENK[renk], 1320 if font != "Montserrat" else 1180, 1.6 if font == "Amiri" else 1.15, rtl=font == "Amiri", kontur=max(5, boy // 20), bant=font == "Montserrat")
        return cache[k]

    def sahne_kare(s, t):
        im = sahne_ham(s, t); tt = t - s["bas"]
        for y in s.get("yazi", []):
            m, an = y["metin"], y.get("an", 0.15)
            if y.get("say"):
                m = str(round(int(m) * (1 - (1 - oran(tt, an, an + y["say"])) ** 2)))
            r = etiket(m, y["boy"], y.get("renk", "beyaz"), y.get("font", "Archivo")); ust_uste(im, r, W / 2, y["y"], oran(tt, an, an + 0.3))
        return im

    def sahne_ham(s, t):
        if s["tip"] == "gorsel":
            if s["dosya"] not in cache:
                cache[s["dosya"]] = kapla(os.path.join(kl, s["dosya"]))
            return kb_kare(cache[s["dosya"]], s, oran(t, s["bas"], s["son"] + GECIS))
        if s["tip"] == "canli":  # hareketli sahne: erime boyunca da oynar
            import hareket
            return hareket.ciz(kl, s, t, s["gecis"] if s["bas"] else 0)
        if s["tip"] == "klip":
            n = min(int((t - s["bas"]) * FPS + 1e-6), s["kare"] - 1) + 1
            if cache.get("klip", (0,))[0] != (s["dosya"], n):
                cache["klip"] = ((s["dosya"], n), cv2.resize(cv2.imread(os.path.join(kl, s["dosya"] % n)), (W, H), interpolation=cv2.INTER_LANCZOS4))
            return cache["klip"][1].copy()
        if s["tip"] == "sayac":
            n, alt = next(((n, a) for p, k, n, a in reversed(s["adimlar"]) if pbas[p] + k <= t), s["adimlar"][0][2:])
            im = deve_izgara(n).copy()
            ust_uste(im, etiket(f"{n} DEVE", 190, "krem", "Cardo"), W / 2, 330)
            if alt:
                ust_uste(im, etiket(alt, 70, "sari"), W / 2, 535)
            return im
        if s["tip"] == "sa'y":
            if "say" not in cache:
                cache["say"] = hr.tepeler_zemini()
            im = cache["say"].copy(); tt = t - s["bas"]; adim = (s["son"] - s["bas"] - 0.6) / 7
            for i in range(7):
                u = oran(tt, 0.15 + i * adim, 0.15 + (i + 1) * adim)
                if u > 0:
                    v = np.linspace(0, 1, 40); y0, y1 = (hr.SAFA[1], hr.MERVE[1]) if i % 2 == 0 else (hr.MERVE[1], hr.SAFA[1])
                    hr.yol_ciz(im, np.c_[hr.SAFA[0] + (i - 3) * 62 * np.sin(np.pi * v), y0 + (y1 - y0) * v], u, bas=i == 6 or u < 1)
            for ad, (x, y) in (("MERVE", hr.MERVE), ("SAFA", hr.SAFA)):
                hr.nokta(im, x, y); r = etiket(ad, 110, "krem", "Cardo"); ust_uste(im, r, x, y + 58 if ad == "SAFA" else y - 62 - r.shape[0])
            n = min(int(max(tt - 0.15, 0) / adim) + 1, 7)
            ust_uste(im, etiket(str(n), 420, "sari"), 1130, 760); ust_uste(im, etiket("KEZ", 120, "krem", "Cardo"), 1130, 1130)
            return im
        if s["tip"] == "harita":
            if "hr" not in cache:
                cache["hr"] = (hr.zemin(), hr.yol_noktalari())
            im = cache["hr"][0].copy(); tt = t - s["bas"]
            if s.get("yol"):
                hr.yol_ciz(im, cache["hr"][1], oran(tt, 0.1, s["son"] - s["bas"] - 0.5))
            for ad in s["noktalar"]:
                x, y = hr.pj(*hr.YER[ad]); hr.nokta(im, x, y)
                r = cache.setdefault("y" + ad, yazi_rgba(ad, os.path.join(FONT, "Cardo-Bold.ttf"), 150 if ad == "YEMEN" else 104, (255, 242, 210, 255), 900, kontur=9))
                ust_uste(im, r, x, y + 58 if y > 1200 else y - 62 - r.shape[0])  # güneydeki ad noktanın altında: altyazıya binmez
            return im
        if id(s) not in cache:
            cache[id(s)] = ayet_kart(s)
        zem, ar, meal, kay = cache[id(s)]
        im = zem.copy(); tt = t - s["bas"]
        # blok (Arapça + meal + kaynak) dikeyde ortalanır; meal Arapçanın altından başlar (üst üste binmesin)
        h_ar = sum(x.shape[0] for x in ar) + 45 * (len(ar) - 1)
        y = 1100 - (h_ar + 110 + meal.shape[0] + 70 + kay.shape[0]) / 2
        for x in ar:
            ust_uste(im, x, W / 2, y, oran(tt, 0.2, 1.0)); y += x.shape[0] + 45
        y += 110 - 45
        ust_uste(im, meal, W / 2, y, oran(tt, 0.8, 1.6))
        ust_uste(im, kay, W / 2, y + meal.shape[0] + 70, oran(tt, 1.4, 2.0))
        return im

    # altyazı: 3 kelimelik gruplar, konuşulan kelime sarı; ayet kartında yok (meal kartta yazılı)
    # satır 1180 pikseli geçmez (kenara değmez); "Hz." isminden ayrılmaz
    afont = ImageFont.truetype(os.path.join(FONT, "ArchivoBlack-Regular.ttf"), 76)
    gruplar, cur = [], []
    for w in ws:
        if cur and (len(cur) == 3 or (len(cur) == 2 and w["text"] == "Hz.") or afont.getlength(" ".join(x["text"] for x in cur + [w])) > 1180):
            gruplar.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.,:;!?…][\"”]?$", w["text"]) and w["text"] != "Hz.":
            gruplar.append(cur); cur = []
    if cur:
        gruplar.append(cur)
    ayet_ar = [(s["bas"], s["son"]) for s in sh if s["tip"] == "ayet"]
    acache = {}

    def altyazi(gi, j):
        if (gi, j) not in acache:
            g = gruplar[gi]; sp = afont.getlength(" ")
            ls = [afont.getlength(w["text"]) for w in g]
            im = Image.new("RGBA", (int(sum(ls) + sp * (len(g) - 1)) + 40, 130), (0, 0, 0, 0))
            d = ImageDraw.Draw(im); x = 20
            for k, (w, lw) in enumerate(zip(g, ls)):
                d.text((x, 10), w["text"], font=afont, fill=(255, 214, 64, 255) if k == j else (255, 255, 255, 255),
                       stroke_width=7, stroke_fill=(0, 0, 0, 255))
                x += lw + sp
            acache[(gi, j)] = np.array(im)
        return acache[(gi, j)]

    def kare(n):
        t = n / FPS
        i = max(k for k, s in enumerate(sh) if s["bas"] <= t)
        im = sahne_kare(sh[i], t)
        g = sh[i + 1]["gecis"] if i + 1 < len(sh) else 0
        if g and t > sh[i + 1]["bas"] - g:  # erime geçişi
            a = oran(t, sh[i + 1]["bas"] - g, sh[i + 1]["bas"])
            im = cv2.addWeighted(im, 1 - a, sahne_kare(sh[i + 1], t if sh[i + 1]["tip"] == "canli" else sh[i + 1]["bas"]), a, 0)
        if not any(a <= t < b for a, b in ayet_ar):
            for gi, g in enumerate(gruplar):
                if g[0]["start"] - 0.05 <= t < g[-1]["end"] + 0.25:
                    j = max([k for k, w in enumerate(g) if w["start"] <= t] or [0])
                    ust_uste(im, altyazi(gi, j), W / 2, 1800)  # Shorts/Reels/TikTok alt arayüzünün (~%25) hemen üstü
                    break
        if t < plan.get("acilis", 0.3):
            im = (im * (0.4 + 0.6 * t / 0.3)).astype(np.uint8)
        return im

    if "--kare" in sys.argv:
        os.makedirs(os.path.join(kl, "onizleme"), exist_ok=True)
        for t in map(float, sys.argv[sys.argv.index("--kare") + 1].split(",")):
            cv2.imwrite(os.path.join(kl, "onizleme", f"t{t:05.1f}.jpg"), kare(int(t * FPS)))
        print("önizleme:", os.path.join(kl, "onizleme"))
        return

    od = os.path.join(kl, "cikti"); os.makedirs(od, exist_ok=True)
    fw = os.path.join(od, "fon.wav"); fon_yap(plan, pbas, sure, fw, ws)

    out = os.path.join(od, ad + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", os.path.join(kl, "ses.mp3"), "-i", fw, "-filter_complex",
           "[1:a]apad[s];[s][2:a]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-x264-params", "bframes=0:ipratio=1.0:mbtree=0", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{sure:.2f}", "-movflags", "+faststart", out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    paralel_yaz(lambda n: kare(n).tobytes(), int(sure * FPS), pr.stdin)
    pr.stdin.close(); assert pr.wait() == 0
    os.remove(fw)
    print("tamam", out)


if __name__ == "__main__":
    main()
