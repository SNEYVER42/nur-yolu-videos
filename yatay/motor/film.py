"""Yatay karma video çizici.
Kullanım:
  python3 motor/film.py <klasör>                  -> <klasör>/cikti/<ad>.mp4 (2560x1440, 30 fps, sesli)
  python3 motor/film.py <klasör> --onizleme 1,5,9 -> <klasör>/onizleme/*.jpg (tek kareler)
  python3 motor/film.py <klasör> --sheet          -> <klasör>/onizleme/sheet.jpg (saniyede 1 kare)
  python3 motor/film.py <klasör> --kelimeler      -> ses json'undaki kelimeleri zamanlarıyla yazar (plan için)
Plan biçimi: SKILL.md > "plan.json"."""
import sys, os, json, importlib, subprocess, multiprocessing as mp
import numpy as np, cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k as motor_k  # noqa: E402
from k import W, H, FPS, new, to_bgr, paint_img, grain, seg, ease, cl  # noqa: E402
import ek  # noqa: E402
import katalog, param, gorsel  # noqa: E402

CIKIS_W, CIKIS_H = 2560, 1440
GECIS_SN = {"kes": 0.0, "erit": 0.45, "karar": 0.6, "flas": 0.25, "iris": 0.6, "kaydir": 0.45, "yumusak": 0.8}
PLAN, KLASOR, CAPS, _CACHE = None, None, [], {}


def yukle(klasor):
    plan = json.load(open(os.path.join(klasor, "plan.json"), encoding="utf-8"))
    sh = plan["sahneler"]
    assert sh, "plan.json: sahne yok"
    sh.sort(key=lambda s: s["bas"])
    sure = plan.get("sure") or sh[-1]["son"]
    for i, s in enumerate(sh):
        assert s["son"] > s["bas"], f"sahne {i}: son <= bas"
        if i and abs(sh[i - 1]["son"] - s["bas"]) > 0.05:
            print(f"UYARI: sahne {i - 1} ile {i} arasında boşluk/çakışma ({sh[i - 1]['son']} -> {s['bas']})")
        tip = s.get("tip")
        if tip == "hazir":
            katalog.stil(s["stil"])
            if s["stil"] not in katalog.SECILI:
                print(f"UYARI: sahne {i}: {s['stil']} seçili tarzlarda yok")
        elif tip == "param":
            assert s["sablon"] in param.SABLON, f"sahne {i}: bilinmeyen şablon {s['sablon']}"
        elif tip == "gorsel":
            assert os.path.exists(os.path.join(klasor, s["dosya"])), f"sahne {i}: görsel yok {s['dosya']}"
        elif tip == "klip":
            assert os.path.exists(os.path.join(klasor, s["dosya"])), f"sahne {i}: klip yok {s['dosya']}"
        elif tip != "kod":
            raise ValueError(f"sahne {i}: tip hazir|param|gorsel|klip|kod olmalı")
    plan["sure"] = sure
    motor_k.OLCEK = plan.get("olcek", 1.0)
    return plan


def kelimeler(plan, klasor):
    yol = plan.get("kelimeler")
    if not yol:
        return []
    d = json.load(open(os.path.join(klasor, yol), encoding="utf-8"))
    return [w for w in d.get("words", d) if w.get("type", "word") == "word"]


def altyazi_grupla(ws, n=3, maxc=24):
    """Kelimeleri 1-3'lük öbeklere böler; noktalama öbeği kapatır."""
    out, cur = [], []
    for w in ws:
        cur.append(w)
        txt = " ".join(x["text"] for x in cur)
        if len(cur) >= n or len(txt) >= maxc or w["text"][-1:] in ".,!?;:":
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    items = []
    for i, g in enumerate(out):
        t0 = g[0]["start"]
        t1 = out[i + 1][0]["start"] if i + 1 < len(out) else g[-1]["end"] + 0.4
        items.append((t0, min(t1, g[-1]["end"] + 0.6), " ".join(x["text"] for x in g)))
    return items


def _init(plan, klasor, caps):
    global PLAN, KLASOR, CAPS
    PLAN, KLASOR, CAPS = plan, klasor, caps
    motor_k.OLCEK = plan.get("olcek", 1.0)  # alt süreç modülü baştan yükleyebilir (forkserver/spawn)


def _sahne_no(t):
    sh = PLAN["sahneler"]
    i = 0
    while i + 1 < len(sh) and sh[i + 1]["bas"] <= t + 1e-6:
        i += 1
    return i


def sahne_kare(i, t):
    s = PLAN["sahneler"][i]
    tr, d = t - s["bas"], s["son"] - s["bas"]
    tip = s["tip"]
    while len(_CACHE) > 12:  # uzun videoda bellek dolmasın: en eski sahne önbelleğini at
        _CACHE.pop(next(k_ for k_ in _CACHE if k_ != "_mod"))
    if tip == "gorsel":
        key = ("g", i)
        if key not in _CACHE:
            _CACHE[key] = (gorsel.yukle2 if PLAN.get("kamera") == 2 else gorsel.yukle)(os.path.join(KLASOR, s["dosya"]))
        kb = s.get("kb", [1.0, 1.12])
        if PLAN.get("kamera") == 2:
            return gorsel.kb2(_CACHE[key], tr / d, kb[0], kb[1])
        img = gorsel.kb(_CACHE[key], cl(tr / d), kb[0], kb[1], tuple(s.get("f0", [0.5, 0.5])), tuple(s.get("f1", [0.5, 0.5])))
        return img
    if tip == "klip":  # önceden render edilmiş video (minyatür motoru vb.)
        key = ("k", i)
        if key not in _CACHE:
            _CACHE[key] = cv2.VideoCapture(os.path.join(KLASOR, s["dosya"]))
        cap = _CACHE[key]
        n = max(int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) - 1, 0)
        cap.set(cv2.CAP_PROP_POS_FRAMES, min(int((s.get("ofset", 0.0) + tr) * cap.get(cv2.CAP_PROP_FPS)), n))
        ok, img = cap.read()
        gw, gh = round(W * motor_k.OLCEK), round(H * motor_k.OLCEK)
        if ok and img.shape[1] != gw:
            img = cv2.resize(img, (gw, gh), interpolation=cv2.INTER_AREA if img.shape[1] > gw else cv2.INTER_LANCZOS4)
        return img if ok else np.zeros((gh, gw, 3), np.uint8)
    srf, c = new()
    if tip == "hazir":
        ad, setup, draw, post = katalog.stil(s["stil"])
        key = ("h", s["stil"])
        if key not in _CACHE:
            _CACHE[key] = setup()
        tt = min(s.get("ofset", 0.0) + tr * s.get("hiz", 1.0), 9.95)
        ek.CAP_ACIK = False
        draw(c, tt, _CACHE[key])
        img = to_bgr(srf)
        return post(img, tt, _CACHE[key]) if post else img
    if tip == "param":
        param.SABLON[s["sablon"]](c, tr, d, s.setdefault("p", {}))
        return param.POST[s["sablon"]](to_bgr(srf), tr)
    if "_mod" not in _CACHE:
        sys.path.insert(0, KLASOR)
        _CACHE["_mod"] = importlib.import_module("sahneler")
    fn = getattr(_CACHE["_mod"], s["fonk"])
    fn(c, tr, d, s.get("p", {}))
    img = to_bgr(srf)
    return fn.post(img, tr) if hasattr(fn, "post") else img


def gecis(a, b, k, tur):
    """a: önceki sahne, b: yeni sahne, k: 0..1."""
    if tur in ("erit", "yumusak"):
        return cv2.addWeighted(a, 1 - ease(k), b, ease(k), 0)
    if tur == "karar":
        return (a * (1 - min(1, k * 2))).astype(np.uint8) if k < 0.5 else (b * min(1, (k - 0.5) * 2)).astype(np.uint8)
    if tur == "flas":
        return cv2.addWeighted(b, 1, np.full_like(b, 255), 0.9 * (1 - k), 0)
    if tur == "iris":
        m = np.zeros(b.shape[:2], np.uint8)
        cv2.circle(m, (W // 2, H // 2), int(ease(k) * 1150), 255, -1, cv2.LINE_AA)
        m = (m.astype(np.float32) / 255)[:, :, None]
        return (a * (1 - m) + b * m).astype(np.uint8)
    if tur == "kaydir":
        x = int(W * (1 - ease(k)))
        out = a.copy()
        out[:, x:] = b[:, : W - x]
        return out
    return b


def kare(f):
    t = f / FPS
    i = _sahne_no(t)
    s = PLAN["sahneler"][i]
    img = sahne_kare(i, t)
    tur = s.get("gecis", "erit" if i else "kes")
    gd = GECIS_SN.get(tur, 0)
    if i and gd and t - s["bas"] < gd:
        img = gecis(sahne_kare(i - 1, t), img, (t - s["bas"]) / gd, tur)
    if CAPS and s.get("altyazi", True):
        a = PLAN.get("altyazi", {})
        srf, c = new()
        paint_img(c, img)
        ek.CAP_ACIK = True
        ek.cap(c, t, CAPS, a.get("y", 1010), a.get("boyut", 52), a.get("renk", "#ffffff"), family=a.get("font", "Montserrat"),
               stroke=a.get("kontur", "#000000"), sw=a.get("kalinlik", 9), hl=a.get("vurgu_renk", "#ffd23f"),
               hlw=tuple(w.lower() for w in a.get("vurgu", [])))
        img = to_bgr(srf)
    return img


def render(klasor, plan, caps, parca=None, girdi=None):
    ad = plan.get("ad", os.path.basename(os.path.abspath(klasor)))
    os.makedirs(os.path.join(klasor, "cikti"), exist_ok=True)
    out = os.path.join(klasor, "cikti", f"{ad}.mp4")
    n = int(plan["sure"] * FPS)
    kareler = range(n)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{round(W * motor_k.OLCEK)}x{round(H * motor_k.OLCEK)}", "-r", str(FPS), "-i", "-"]
    ses = plan.get("ses")
    fon = plan.get("fon")
    if parca:  # (i, adet): sessiz parça
        i_, m_ = parca
        kareler = range(n * i_ // m_, n * (i_ + 1) // m_)
        out = os.path.join(klasor, "cikti", f"parca_{i_:02d}.mp4")
        ses = fon = None
    if girdi:  # parçaları birleştir: kare yerine hazır video
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", girdi]
    if ses:
        cmd += ["-i", os.path.join(klasor, ses)]
    if fon:
        cmd += ["-stream_loop", "-1", "-i", os.path.join(klasor, fon)]
    efekt = plan.get("efekt") if ses and fon else None  # konuşma altında kısılmayan ayrı efekt kanalı
    if efekt:
        cmd += ["-i", os.path.join(klasor, efekt)]
    vf = f"scale={CIKIS_W}:{CIKIS_H}:flags=lanczos:out_color_matrix=bt709:out_range=tv,unsharp=5:5:{0.45 if motor_k.OLCEK == 1 else 0.25 if plan.get('kamera') != 2 else 0}"
    if plan.get("doygunluk"):  # renk doygunluğu (B3: kullanıcı onaylı, canlı görünüm)
        vf += f",eq=saturation={plan['doygunluk']}"
    if ses and fon:
        db = plan.get("fon_db", -24)
        k, son = "[1:a]apad[a1]", "apad[a]"
        if plan.get("ses_db") is not None:  # anlatımı sıkıştırıp yükseltir, tepeyi -1,9 dB'de tutar (hedef ≈ -15,5 LUFS)
            k = f"[1:a]apad,acompressor=threshold=-24dB:ratio=2:attack=6:release=160:knee=6,volume={plan['ses_db']}dB[a1]"
            son = "aresample=192000,alimiter=limit=0.8:attack=4:release=60:level=0,aresample=48000,apad[a]"
        cmd += ["-filter_complex", f"{k};[a1]asplit[a2][a3];[2:a]volume={db}dB[f];[f][a3]sidechaincompress=threshold={0.06 if plan.get('ses_db') is not None else 0.03}:ratio=3:release=400[d];[a2][d]{'[3:a]' if efekt else ''}amix=inputs={3 if efekt else 2}:duration=first:normalize=0,{son}" + ("" if girdi else f";[0:v]{vf}[v]"),
                "-map", "0:v" if girdi else "[v]", "-map", "[a]"]
    else:
        if not girdi:
            cmd += ["-vf", vf]
        if ses:
            cmd += ["-map", "0:v", "-map", "1:a", "-af", "apad"]
    if girdi:  # parçalar zaten kodlandı: video kopyalanır
        cmd += ["-c:v", "copy"]
    else:
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-maxrate", "20M", "-bufsize", "40M",
                # B kare kapalı: B/P kareler farklı netlikte kodlanıp 7,5 Hz titreme yapıyordu (netlik nabzı %5 → %0,2)
                "-x264-params", "bframes=0:ipratio=1.0:mbtree=0", "-pix_fmt", "yuv420p",
                "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-r", str(FPS)]
    if ses:
        cmd += ["-c:a", "aac", "-b:a", "192k", "-t", f"{n / FPS:.3f}"]  # ses kısa kalırsa sessizlikle uzar
    cmd += ["-movflags", "+faststart", out]
    if girdi:
        subprocess.run(cmd, check=True)
        print("tamam", out)
        return out
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with mp.Pool(os.cpu_count() or 2, initializer=_init, initargs=(plan, klasor, caps)) as pool:
        for k_, img in enumerate(pool.imap(kare, kareler, chunksize=4)):
            assert img.shape == (round(H * motor_k.OLCEK), round(W * motor_k.OLCEK), 3), f"kare {k_}: boyut {img.shape}"
            ff.stdin.write(img.tobytes())
            if k_ % (FPS * 10) == 0:
                print(f"{(kareler[0] + k_) / FPS:.0f}/{plan['sure']:.0f} sn", flush=True)
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg hata verdi")
    print("tamam", out)
    return out


def main():
    a = sys.argv[1:]
    klasor = a[0]
    plan = yukle(klasor)
    ws = kelimeler(plan, klasor)
    if "--kelimeler" in a:
        for i, w in enumerate(ws):
            print(f"{i:4d} {w['start']:7.2f} {w['end']:7.2f} {w['text']}")
        return
    caps = altyazi_grupla(ws, plan.get("altyazi", {}).get("kelime", 3)) if plan.get("altyazi", {}).get("acik", True) else []
    _init(plan, klasor, caps)
    od = os.path.join(klasor, "onizleme")
    if "--onizleme" in a:
        os.makedirs(od, exist_ok=True)
        for t in [float(x) for x in a[a.index("--onizleme") + 1].split(",")]:
            cv2.imwrite(os.path.join(od, f"t{t:05.1f}.jpg"), kare(int(t * FPS)), [cv2.IMWRITE_JPEG_QUALITY, 90])
        print("önizleme:", od)
        return
    if "--sheet" in a:
        os.makedirs(od, exist_ok=True)
        ts = [x + 0.5 for x in range(int(plan["sure"]))]
        with mp.Pool(os.cpu_count() or 2, initializer=_init, initargs=(plan, klasor, caps)) as pool:
            ims = [cv2.resize(im, (384, 216)) for im in pool.map(kare, [int(t * FPS) for t in ts])]
        for im, t in zip(ims, ts):
            cv2.putText(im, f"{t:.1f}", (6, 22), 0, 0.6, (0, 255, 255), 2)
        while len(ims) % 6:
            ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.path.join(od, "sheet.jpg"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
        print("sheet:", os.path.join(od, "sheet.jpg"))
        return
    if ws:  # YouTube'a yüklenecek Türkçe altyazı (gömülü altyazı yerine; dublajlı dillerle çakışmaz)
        os.makedirs(os.path.join(klasor, "cikti"), exist_ok=True)
        st = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x % 1 * 1000):03d}"
        with open(os.path.join(klasor, "cikti", plan["ad"] + ".tr.srt"), "w", encoding="utf-8") as f:
            for i, (t0, t1, tx) in enumerate(altyazi_grupla(ws, 8, 60), 1):
                f.write(f"{i}\n{st(t0)} --> {st(t1)}\n{tx}\n\n")
    if "--parca" in a:
        i_, m_ = map(int, a[a.index("--parca") + 1].split("/"))
        return render(klasor, plan, caps, parca=(i_, m_))
    if "--birlestir" in a:
        m_ = int(a[a.index("--birlestir") + 1])
        lst = os.path.join(klasor, "cikti", "parcalar.txt")
        with open(lst, "w") as f:
            for i_ in range(m_):
                f.write(f"file '{os.path.abspath(os.path.join(klasor, 'cikti', f'parca_{i_:02d}.mp4'))}'\n")
        return render(klasor, plan, caps, girdi=lst)
    render(klasor, plan, caps)


if __name__ == "__main__":
    main()
