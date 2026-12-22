#!/usr/bin/env python3
"""Nur Yolu dikey Shorts çizici (1440x2560, 30 fps, sesli).
Kullanım: python3 tools/dikey.py shorts/<ad>            -> shorts/<ad>/cikti/<ad>.mp4
          python3 tools/dikey.py shorts/<ad> --kare 3,30 -> shorts/<ad>/onizleme/t*.jpg (kontrol kareleri)
Girdi: shorts/<ad>/sahneler.json + ses.json (tts.py) + ses.mp3
sahneler.json: {"tts": "tts/<ad>.json", "sahneler": [{"parca": 0, "tip": "gorsel", "dosya": "gorsel/s01.png",
               "f0": [.5,.5], "f1": [.5,.45], "z": [1.0, 1.05]}, {"parca": 6, "tip": "ayet", "arapca": [...],
               "meal": "...", "kaynak": "..."}], "efekt": [["vurgu_darbe", parca, kayma_sn, "vurgu"], ...]}
Her sahne tts parçasının ilk kelimesinde başlar; bir sonraki sahneye kadar sürer. Geçiş 0,5 sn erime.
Yazılar sabit durur (ölçek/kayma yok), yalnız belirir: B1 geri bildirimi."""
import json, os, re, subprocess, sys, wave
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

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
        while nw[i:i + 2] != ilk:
            i += 1
            assert i < len(nw), f"parça bulunamadı: {p['metin'][:30]}"
        bas.append(ws[i]["start"])
        i += len(p["metin"].split())
    return ws, bas


def kapla(path):
    im = cv2.imread(path)
    s = max(W / im.shape[1], H / im.shape[0])
    return cv2.resize(im, (round(im.shape[1] * s) + 2, round(im.shape[0] * s) + 2), interpolation=cv2.INTER_AREA)


def kb_kare(im, sh, u):
    """yumuşak, yavaş yakınlaşma/kaydırma (u: 0..1)"""
    e = u * u * (3 - 2 * u)
    z = sh.get("z", [1.0, 1.05]); z = z[0] + (z[1] - z[0]) * e
    f0, f1 = sh.get("f0", [.5, .5]), sh.get("f1", [.5, .5])
    fx, fy = f0[0] + (f1[0] - f0[0]) * e, f0[1] + (f1[1] - f0[1]) * e
    h, w = im.shape[:2]
    cw, ch = W / z, H / z
    x0 = min(max(fx * w - cw / 2, 0), w - cw); y0 = min(max(fy * h - ch / 2, 0), h - ch)
    M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def yazi_rgba(metin, font, boy, renk, maxw, satir_ara=1.25, rtl=False):
    f = ImageFont.truetype(font, boy, layout_engine=ImageFont.Layout.RAQM)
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
        d.text(((im.width - tw) / 2, k * lh + boy * 0.1), s, font=f, fill=renk, direction=yon)
    a = np.array(im)
    ys = np.where(a[:, :, 3].max(1) > 0)[0]
    return a[ys[0]:ys[-1] + 1] if len(ys) else a


def ust_uste(dst, rgba, cx, y, alfa=1.0):
    h, w = rgba.shape[:2]; x = int(cx - w / 2); y = int(y)
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0 or alfa <= 0:
        return
    r = rgba[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = r[:, :, 3:4] / 255 * alfa
    dst[y0:y1, x0:x1] = (dst[y0:y1, x0:x1] * (1 - a) + r[:, :, [2, 1, 0]] * a).astype(np.uint8)


def ayet_kart(sh):
    """koyu kahverengi zemin (B1'de beğenilen) + Amiri Arapça + meal + kaynak"""
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.42) / H) ** 2)
    zem = np.clip(1.15 - r * 1.3, 0.35, 1.0)[..., None] * np.array([24, 33, 46], np.float32)
    doku = cv2.GaussianBlur(np.random.default_rng(4).normal(0, 6, (H // 4, W // 4)).astype(np.float32), (0, 0), 1.2)
    zem = np.clip(zem + cv2.resize(doku, (W, H))[..., None], 0, 255).astype(np.uint8)  # sabit doku (titreme yok)
    ar = [yazi_rgba(s, os.path.join(FONT, "Amiri-Regular.ttf"), 84, (232, 196, 108, 255), 1300, rtl=True) for s in sh["arapca"]]
    meal = yazi_rgba(sh["meal"], os.path.join(FONT, "Lora-Italic-Variable.ttf"), 62, (246, 234, 208, 255), 1180, 1.35)
    kay = yazi_rgba(sh["kaynak"], os.path.join(FONT, "Cardo-Italic.ttf"), 50, (214, 178, 90, 255), 1100)
    return zem, ar, meal, kay


def oran(t, a, b):
    return float(np.clip((t - a) / max(b - a, 1e-6), 0, 1))


def fon_yap(plan, pbas, sure, fw):
    """fon: kütüphane efektleri; anlatım baskın"""
    N = int(sure * SR); fon = np.zeros(N, np.float32)
    for adi, p, kay, sev in plan.get("efekt", []):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(KOK, "ses-kutuphanesi", adi + ".mp3"), "-ac", "1",
                              "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, "<i2").astype(np.float32) / 32768; x = x / (np.abs(x).max() + 1e-9)
        x = x * {"vurgu": 0.28, "olay": 0.18, "hafif": 0.10, "ortam": 0.045}[sev]
        f = int(0.4 * SR); x[-f:] *= np.linspace(1, 0, f)
        i0 = int(max(pbas[p] + kay, 0) * SR); n = max(min(len(x), N - i0), 0); fon[i0:i0 + n] += x[:n]
    with wave.open(fw, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((np.clip(fon, -1, 1) * 32767).astype("<i2").tobytes())


def main():
    kl = sys.argv[1]
    plan = json.load(open(os.path.join(kl, "sahneler.json"), encoding="utf-8"))
    ad = os.path.basename(os.path.normpath(kl))
    ws, pbas = zamanla(kl, plan)
    sure = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 os.path.join(kl, "ses.mp3")], capture_output=True, text=True).stdout) + 0.8
    sh = plan["sahneler"]
    for i, s in enumerate(sh):
        s["bas"] = 0.0 if i == 0 else pbas[s["parca"]] - 0.1
    for a, b in zip(sh, sh[1:]):
        a["son"] = b["bas"]
    sh[-1]["son"] = sure
    for s in sh:
        assert s["son"] - s["bas"] > 1.0, s
    cache = {}

    def sahne_kare(s, t):
        if s["tip"] == "gorsel":
            if s["dosya"] not in cache:
                cache[s["dosya"]] = kapla(os.path.join(kl, s["dosya"]))
            return kb_kare(cache[s["dosya"]], s, oran(t, s["bas"], s["son"] + GECIS))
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
    gruplar, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) == 3 or re.search(r"[.,:;!?]$", w["text"]):
            gruplar.append(cur); cur = []
    if cur:
        gruplar.append(cur)
    ayet_ar = [(s["bas"], s["son"]) for s in sh if s["tip"] == "ayet"]
    afont = ImageFont.truetype(os.path.join(FONT, "ArchivoBlack-Regular.ttf"), 76)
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
        if i + 1 < len(sh) and t > sh[i + 1]["bas"] - GECIS:  # erime geçişi
            a = oran(t, sh[i + 1]["bas"] - GECIS, sh[i + 1]["bas"])
            im = cv2.addWeighted(im, 1 - a, sahne_kare(sh[i + 1], sh[i + 1]["bas"]), a, 0)
        if not any(a <= t < b for a, b in ayet_ar):
            for gi, g in enumerate(gruplar):
                if g[0]["start"] - 0.05 <= t < g[-1]["end"] + 0.25:
                    j = max([k for k, w in enumerate(g) if w["start"] <= t] or [0])
                    ust_uste(im, altyazi(gi, j), W / 2, 1520)  # Shorts arayüzünün üstünde kalır
                    break
        if t < 0.3:
            im = (im * (0.4 + 0.6 * t / 0.3)).astype(np.uint8)
        return im

    if "--kare" in sys.argv:
        os.makedirs(os.path.join(kl, "onizleme"), exist_ok=True)
        for t in map(float, sys.argv[sys.argv.index("--kare") + 1].split(",")):
            cv2.imwrite(os.path.join(kl, "onizleme", f"t{t:05.1f}.jpg"), kare(int(t * FPS)))
        print("önizleme:", os.path.join(kl, "onizleme"))
        return

    od = os.path.join(kl, "cikti"); os.makedirs(od, exist_ok=True)
    fw = os.path.join(od, "fon.wav"); fon_yap(plan, pbas, sure, fw)

    out = os.path.join(od, ad + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", os.path.join(kl, "ses.mp3"), "-i", fw, "-filter_complex",
           "[1:a]apad[s];[s][2:a]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-x264-params", "bframes=0:ipratio=1.0:mbtree=0", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{sure:.2f}", "-movflags", "+faststart", out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(int(sure * FPS)):
        pr.stdin.write(kare(n).tobytes())
    pr.stdin.close(); assert pr.wait() == 0
    os.remove(fw)
    print("tamam", out)


if __name__ == "__main__":
    main()
