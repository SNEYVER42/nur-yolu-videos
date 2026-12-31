"""Hareketli sahne ("tip": "canli"): tek görselden derinlikli kamera + su, bulut, ateş, kütük, kumaş, ışık hareketi. dikey.py çağırır.
Kullanım: python3 tools/hareket.py shorts/<ad>            -> ses_ham.mp3 + ses_tam.json'dan döngü kesimli ses.mp3 + ses.json
          python3 tools/hareket.py shorts/<ad> --titreme  -> cikti/titreme.txt (kareden kareye kayma ölçümü)
Sahne alanları: "dosya": "s13-01" (hazir/ içinde, tools/hazirla.py çıktısı), "f0","f1": odak, "z": [ilk, son], "kay": derinlik kayması (px, 1440'ta),
"etki": {"ufuk": deniz ufku (0..1; su ve bulut için şart), "su": 1, "bulut": 1, "ates": 1, "kutuk": [cx, cy, yarıgen, yarıyük, sürüklenme_px], "kumas": 1, "yaprak": 1, "yelken": 1, "yalpa": derece,
"akarsu": 1 (nehir, şelale, kova; ufuk gerekmez), "lamba": [x, y] (titrek ışık), "yildiz": y (gökte bu yüksekliğe kadar göz kırpan yıldız), "parilti": [[x, y], ...], "toz": 1, "kus": [[x, y, hız, boy], ...], "isin": [x, y],
"nefes": 1 (baş ve omuz soluk alır), "nur": [x, y] (kenarsız ışık yavaşça güçlenip yumuşar), "zerre": [x, y] (yükselen altın ışık taneleri), "yagmur": 1, "sis": 1 (süzülen sis), "buhar": [x, y] (yükselen buhar), "tac": 1 (düşen beyaz taç yapraklar);
su, bulut, akarsu, yaprak, nefes, sis ve yagmur değeri şiddettir (1 = olağan)}; "saat": "bas" | "son" | saniye (hareket saatinin sıfırı); "ic": [x0, y0, x1, y1] görselin kullanılabilir alanı (boş şerit dışarıda kalır); "zref": döngüde ilk ve son sahnede aynı değer.
Bütün hareketler düzgün sinüs ve sabit hızdır: rastgele oynama yok, titreme olmaz. Görsel tek seferde örneklenir."""
import json, os, re, subprocess, sys
import cv2, numpy as np
W, H, K = 1440, 2560, 4  # K: yer değiştirme alanı çeyrek boyda hesaplanır
PI2 = 2 * np.pi
GY, GX = np.mgrid[0:H // K, 0:W // K].astype(np.float32); GX = (GX + .5) * K / W; GY = (GY + .5) * K / H
_C = {}


def yumusak(m, s): return cv2.GaussianBlur(m, (0, 0), s)
def basamak(x, a, b): v = np.clip((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v)


def maske(kl, ad, ufuk=None):
    """derinlik ve bölge ağırlıkları (756x1344, 0..1)"""
    k = ("m", kl, ad)
    if k in _C: return _C[k]
    def oku(n):
        p = os.path.join(kl, "hazir", f"{ad}_{n}.png")
        return cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) if os.path.exists(p) else None
    def ade(*n): return np.max([x / 255 for x in (oku("ade-" + a) for a in n) if x is not None] or [np.zeros((1344, 756), np.float32)], 0)
    d = oku("d") / 65535
    d = yumusak(cv2.dilate(d, np.ones((9, 9))), 5)  # yakındaki cismin kenarı bozulmasın, esneme arka planda kalsın
    ins = yumusak(cv2.dilate(np.maximum(ade("person"), (oku("insan") > 130).astype(np.float32)), np.ones((13, 13))), 5)
    m = {"d": d, "insan": ins, "ufuk": ufuk or 1}
    for n in ("ates", "yaprak", "yelken"): x = oku(n); m[n] = yumusak(basamak(x / max(x.max(), 1), .35, .7), 6)
    x = oku("su"); m["akarsu"] = yumusak(basamak(x / max(x.max(), 1), .3, .6), 6) * (1 - ins)
    if ufuk:  # deniz: ADE "sea" tutmuşsa o (korkuluk, iskele dışarıda kalır), tutmamışsa CLIPSeg; gök: ufkun üstündeki uzak bölge
        yy = np.linspace(0, 1, 1344, dtype=np.float32)[:, None]; su = ade("sea")
        su = yumusak(cv2.erode(su, np.ones((5, 5))), 5) if su.mean() > .08 else yumusak(basamak(oku("su") / 255, .2, .45), 5)
        m["su"] = su * (1 - ins) * basamak(yy, ufuk, ufuk + .012); m["gok"] = (1 - basamak(d, .2, .4)) * (1 - ins) * (1 - m["yelken"]) * (1 - basamak(yy, ufuk - .03, ufuk))
    ys = np.where((ade("person") > .5).any(1))[0]; m["kisi_y"] = (ys[0] / 1344, ys[-1] / 1344) if len(ys) else (0, 1)
    _C[k] = m
    return m


def kaynak(kl, s):
    """çekimin en yakın anına göre küçültülmüş görsel: 1 kaynak pikseli ~ 1 ekran pikseli, ince doku kaynamaz"""
    k = ("s", s["dosya"], s["f0"][0], tuple(s["z"]))
    if k not in _C:
        for e in [x for x in _C if x[0] == "s"][:-1]: del _C[e]  # bellekte en çok 2 büyük görsel
        im = cv2.imread(os.path.join(kl, "hazir", s["dosya"] + ".jpg"))
        g = round(W * max(s["z"]) * 1.05); _C[k] = cv2.resize(im, (g, round(g * H / W)), interpolation=cv2.INTER_AREA if g < im.shape[1] else cv2.INTER_CUBIC)
    return _C[k]


def ornek(m, X, Y): return cv2.remap(m.astype(np.float32), (X * m.shape[1] - .5).astype(np.float32), (Y * m.shape[0] - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def bulanti(x, y):
    """kenarsız döşenen yumuşak gürültü (0..1): sis ve buhar; x, y sürekli arttıkça kayar"""
    if "g" not in _C:
        n = np.tile(np.random.default_rng(7).random((256, 256), np.float32), (3, 3)); n = sum(yumusak(n, q) * q for q in (5, 11, 24))[256:512, 256:512]
        _C["g"] = np.pad(basamak(n, *np.percentile(n, (25, 98))).astype(np.float32), ((0, 1), (0, 1)), "wrap")
    return cv2.remap(_C["g"], (x % 1 * 256).astype(np.float32), (y % 1 * 256).astype(np.float32), cv2.INTER_LINEAR)


def ciz(kl, s, t, g):
    """t: video saati; g: önceki sahneyle erime süresi"""
    e = s.get("etki", {}); m = maske(kl, s["dosya"], e.get("ufuk")); src = kaynak(kl, s)
    u = (t - s["bas"] + g) / (s["son"] - s["bas"] + g)
    ref = s.get("saat", "bas"); tau = t - (s[ref] if isinstance(ref, str) else ref)
    z0, z1 = s["z"]; z = z0 * (z1 / z0) ** u; f0, f1 = s["f0"], s.get("f1", s["f0"])
    pay = .5 / z + .012
    ic = s.get("ic", [0, 0, 1, 1])
    fx, fy = (min(max(a + (b - a) * u, x + pay), y - pay) if 2 * pay < y - x else (x + y) / 2 for a, b, x, y in zip(f0, f1, ic[:2], ic[2:]))
    kay = s.get("kay", 30) / W * (u - .5) * 2 / z; yak = .35 * np.log(z / s.get("zref", (z0 * z1) ** .5))
    aci = np.radians(e.get("yalpa", 0)) * np.sin(PI2 * tau / 5.2)
    gx, gy = GX - .5, (GY - .5) * H / W
    gx, gy = gx * np.cos(aci) - gy * np.sin(aci), (gx * np.sin(aci) + gy * np.cos(aci)) * W / H
    X, Y = fx + gx / z, fy + gy / z; d = ornek(m["d"], X, Y)
    for _ in range(3):  # ters eşleme: derinlik, kaymış noktadan yeniden okunur
        b = d - .5; X = fx + gx / z * (1 - yak * b) + kay * b; Y = fy + gy / z * (1 - yak * b); d = ornek(m["d"], X, Y)
    dx, dy = np.zeros_like(X), np.zeros_like(X)
    if e.get("su"):
        w = ornek(m["su"], X, Y) * e["su"]; r = np.clip((Y - m["ufuk"]) / (1 - m["ufuk"]), 0, 1); p = np.log(.12 + r) * 1.6; A = .0125 * (.12 + r) / (1 + .25 * (z - 1))
        dx += w * A * (np.sin(PI2 * (tau / 3.6 - 1.3 * p + 1.2 * X)) + .45 * np.sin(PI2 * (tau / 2.4 + 2.1 * p - 1.9 * X)))
        dy += w * A * .42 * (np.sin(PI2 * (tau / 3.1 - 1.6 * p + 1.6 * X)) + .4 * np.sin(PI2 * (tau / 2.2 + 1.1 * p + 2.3 * X)))
    if e.get("akarsu"):
        w = ornek(m["akarsu"], X, Y) * e["akarsu"]
        dx += w * .0045 * np.sin(PI2 * (tau / 1.9 - 7 * Y + 2 * X)); dy += w * .004 * (np.sin(PI2 * (tau / 1.5 - 9 * Y + 3 * X)) + .5 * np.sin(PI2 * (tau / 2.3 + 5 * X)))
    if e.get("bulut"): dx -= ornek(m["gok"], X, Y) * .0055 * tau * e["bulut"] * np.clip((m["ufuk"] - Y) / .25, 0, 1)
    if e.get("yelken"): dx += ornek(m["yelken"], X, Y) * .006 * np.sin(PI2 * (tau / 3.8 + Y * .8))
    if e.get("yaprak"): dx += e["yaprak"] * ornek(m["yaprak"], X, Y) * .0035 * np.sin(PI2 * (tau / 2.7 + X * 1.3 + Y * 1.7)); dy += e["yaprak"] * ornek(m["yaprak"], X, Y) * .002 * np.sin(PI2 * (tau / 3.3 + X * 2))
    if e.get("kumas"):  # yalnız eteğin ucu esintiyle oynar; gövde, el ve ayak durur
        a, b = m["kisi_y"]; q = (Y - a) / (b - a); dx += ornek(m["insan"], X, Y) * basamak(q, .5, .82) * (1 - basamak(q, .86, .95)) * .0032 * np.sin(PI2 * (tau / 2.6 - q * 1.4 + X * 2))
    if e.get("nefes"):  # baş ve omuz birlikte yükselir, belden aşağısı durur
        a, b = m["kisi_y"]; dy += e["nefes"] * ornek(m["insan"], X, Y) * (1 - basamak((Y - a) / (b - a), .25, .7)) * .0022 * np.sin(PI2 * tau / 3.8)
    if e.get("ates"):
        w = ornek(m["ates"], X, Y); dx += w * .007 * np.sin(PI2 * (tau / .95 + Y * 13)); dy += w * .009 * np.sin(PI2 * (tau / .8 + Y * 9 + X * 6))
    if e.get("kutuk"):  # yüzen kütük: bütün olarak iner kalkar, döner, uzaklaşır; çevresindeki su yumuşakça uyar
        cx, cy, rx, ry, sur = e["kutuk"]; c = sur * tau / W
        w = 1 - basamak(np.hypot((X - cx - c) / rx, (Y - cy) / ry), .8, 1.7)
        a = np.radians(1.6) * np.sin(PI2 * tau / 3.7); iy = .0042 * np.sin(PI2 * tau / 2.9 + .6) - .0042 * np.sin(.6)
        dx = dx * (1 - w) + w * (-c + a * (Y - cy) * H / W); dy = dy * (1 - w) + w * (-iy - a * (X - cx) * W / H)
    im = cv2.remap(src, cv2.resize(((X + dx) * src.shape[1] - .5).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR),
                   cv2.resize(((Y + dy) * src.shape[0] - .5).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
    # ışık: su ve ateş parlaması, ışık huzmesi (yumuşak kazanç haritası)
    kz = np.ones_like(X)
    if e.get("su"): kz += .11 * ornek(m["su"], X, Y) * np.maximum(np.sin(PI2 * (tau / 2.6 + 3 * X + 7 * Y)) * np.sin(PI2 * (tau / 3.7 - 4 * X + 11 * Y)), 0)
    if e.get("ates"):
        ys, xs = np.nonzero(m["ates"] > .5); ax, ay = xs.mean() / 756, ys.mean() / 1344
        kz += (.12 * np.sin(PI2 * tau / 1.3) + .08 * np.sin(PI2 * tau / .83 + 1)) * np.exp(-(((X - ax) ** 2 + ((Y - ay) * H / W) ** 2) / .16))
    if e.get("akarsu"): kz += .10 * ornek(m["akarsu"], X, Y) * np.maximum(np.sin(PI2 * (tau / 1.7 - 12 * Y + 5 * X)) * np.sin(PI2 * (tau / 2.9 + 9 * X)), 0)
    if e.get("lamba"):
        lx, ly = e["lamba"]; kz += (.10 * np.sin(PI2 * tau / 1.7) + .06 * np.sin(PI2 * tau / 1.1 + 1)) * np.exp(-(((X - lx) ** 2 + ((Y - ly) * H / W) ** 2) / .05))
    if e.get("isin"):
        ax, ay = e["isin"]; q = np.arctan2(X - ax, (Y - ay) * H / W + 1e-4); r = np.hypot(X - ax, (Y - ay) * H / W)
        v = np.sin(q * 11 + PI2 * tau / 6.5) + .6 * np.sin(q * 19 - PI2 * tau / 8.3)
        kz += .15 * np.exp(-r / .7) * basamak(r, .05, .2) * np.where(v < 0, .3 * v, v)  # koyu çizgi hafif: açık gökte gri leke olmasın
    if e.get("nur"):
        ax, ay = e["nur"]; kz += (.12 + .10 * np.sin(PI2 * tau / 4.4)) * np.exp(-(((X - ax) ** 2 + ((Y - ay) * H / W) ** 2) / .13))
    if any(e.get(n) for n in ("su", "akarsu", "lamba", "ates", "isin", "nur")):
        im = cv2.multiply(im, cv2.merge([cv2.resize(kz.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)] * 3), dtype=cv2.CV_8U)

    if e.get("sis") or e.get("buhar"):  # rengi sahnenin kendi ışığından gelir: gecede parlamaz
        al = np.zeros_like(X)
        if e.get("sis"): al += .5 * e["sis"] * (1 - .7 * d) * np.clip(.6 * bulanti(X * .7 - tau * .028, Y * 2.6) + .6 * bulanti(X * 1.1 + tau * .019 + .4, Y * 3.8 + .3), 0, 1)
        if e.get("buhar"):
            ax, ay = e["buhar"]; h = np.clip(ay - Y, 0, None)
            al += .8 * (.3 + .7 * bulanti((X - ax) * 5 + .02 * np.sin(PI2 * (tau / 3.4 + h * 4)), Y * 3.2 + tau * .26)) * np.exp(-((X - ax) / (.035 + .55 * h)) ** 2) * basamak(h, 0, .03) * (1 - basamak(h, .08, .24))
        al = cv2.resize(np.clip(al, 0, .8).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
        rk = cv2.resize(yumusak(cv2.resize(im, (90, 160), interpolation=cv2.INTER_AREA).astype(np.float32), 14) * 1.1 + (110 if e.get("buhar") else 42), (W, H), interpolation=cv2.INTER_LINEAR)
        im = (im * (1 - al) + np.minimum(rk, 250) * al).astype(np.uint8)

    def yer(px, py):  # görsel noktası -> ekran pikseli
        b = float(ornek(m["d"], np.float32([[px]]), np.float32([[py]]))[0, 0]) - .5
        x, y = (px - fx - kay * b) * z / (1 - yak * b), (py - fy) * z / (1 - yak * b) * H / W
        return (x * np.cos(aci) + y * np.sin(aci) + .5) * W, (-x * np.sin(aci) + y * np.cos(aci)) * W + H / 2
    ek = None
    if any(e.get(n) for n in ("parilti", "toz", "ates", "yildiz", "zerre", "yagmur")): ek = np.zeros((H // 2, W // 2, 3), np.float32)
    for i, (px, py) in enumerate(e.get("parilti", [])):  # altın ışıltısı: dört kollu yıldız, sırayla yanar
        g_ = max(np.sin(PI2 * (tau / 2.3 + i * .37)), 0) ** 6
        if g_ > .02: yildiz(ek, *(v / 2 for v in yer(px, py)), 60 * z ** .5, g_)
    if e.get("yildiz"):
        for i in range(46):
            a, b, c = ((i * q + .31) % 1 for q in (.618, .755, .382)); x, y = yer(a, b * e["yildiz"])
            nokta(ek, x / 2, y / 2, 1.6 + 1.6 * c, np.array([235, 225, 200]) * max(np.sin(PI2 * (tau / (2.2 + 2 * a) + b)), 0) ** 2)
    if e.get("toz"):
        for i in range(34):  # havada süzülen ışıklı toz
            a, b, c = ((i * q) % 1 for q in (.618, .755, .382))
            x = (a + .035 * np.sin(PI2 * (tau / (7 + 4 * c) + b))) * W / 2; y = ((b - tau * (.012 + .014 * c)) % 1) * H / 2
            nokta(ek, x, y, 2.2 + 3.5 * c, np.array([120, 190, 235]) * (.35 + .3 * np.sin(PI2 * (tau / 3.3 + a))))
    if e.get("ates"):
        for i in range(14):  # yükselen kıvılcım
            a, b = (i * .618) % 1, (i * .382) % 1; q = (tau / (1.6 + a) + b) % 1
            x, y = yer(ax + (a - .5) * .12 + .012 * np.sin(PI2 * (q * 1.5 + b)), ay - .02 - q * .13); nokta(ek, x / 2, y / 2, 3, np.array([60, 170, 255]) * np.sin(np.pi * q))
    if e.get("zerre"):
        x0, y0 = yer(*e["zerre"])
        for i in range(44):  # çıkış noktasının kendisinden ölçülür: derinlik sınırında sıçramaz
            a, b, c = ((i * q + .13) % 1 for q in (.618, .755, .382)); q = (tau / (4 + 3 * a) + b) % 1
            nokta(ek, (x0 + z * W * ((c - .5) * (.12 + .5 * q) + .02 * np.sin(PI2 * (q * 1.4 + a)))) / 2, (y0 - z * H * .42 * q) / 2, 2 + 3 * a, np.array([110, 205, 255]) * np.sin(np.pi * q) * (.55 + .45 * np.sin(PI2 * (tau / 1.7 + b))))
    if e.get("yagmur"):
        for i in range(int(130 * e["yagmur"])):  # yakın damla uzun, hızlı ve parlak
            a, b, c = ((i * q + .27) % 1 for q in (.618, .755, .382)); y = ((b + tau * (.75 + .5 * c)) % 1) * 1.15 - .1; n = .018 + .03 * c
            x = (a * 1.2 - .06 * y) * W / 2; y *= H / 2; v = 34 + 46 * c
            cv2.line(ek, (int(x * 16), int(y * 16)), (int((x - n * H * .04) * 16), int((y + n * H / 2) * 16)), (v * 1.1, v * 1.05, v), 1 + (c > .8), cv2.LINE_AA, 4)
    if ek is not None: im = cv2.add(im, cv2.resize(ek, (W, H), interpolation=cv2.INTER_LINEAR).clip(0, 255).astype(np.uint8))
    for i, (px, py, hiz, boy) in enumerate(e.get("kus", [])): kus(im, *yer(px + hiz * tau, py + .006 * np.sin(PI2 * tau / 3.1 + i)), boy * z, np.sin(PI2 * (tau / .75 + i * .31)) * (.6 + .4 * np.sin(PI2 * tau / 2.9 + i)), np.sign(hiz))
    if e.get("tac"):
        for i in range(20):
            a, b, c = ((i * q + .41) % 1 for q in (.618, .755, .382)); r = 11 + 15 * c; q = (b + tau * (.05 + .05 * c)) % 1
            tac(im, (a + .05 * np.sin(PI2 * (tau / (3.5 + 2 * a) + b))) * W, (q * 1.06 - .03) * H, r, PI2 * (a + tau / (6 + 4 * b)), .45 + .4 * np.sin(PI2 * (tau / (2.4 + a) + c)))
    return im


def tac(im, x, y, r, aci, en):
    """kâğıt taç yaprak: kendi ekseninde döner (en), altında küçük gölge"""
    v = np.linspace(0, PI2, 18); p = np.stack([np.cos(v) * r, np.sin(v) * r * en * (1 - .35 * np.cos(v))], 1) @ np.float32([[np.cos(aci), np.sin(aci)], [-np.sin(aci), np.cos(aci)]])
    for ox, oy, renk in ((3, 6, None), (0, 0, (236, 244, 252))):
        k = np.round((p + [x + ox, y + oy]) * 16).astype(np.int32)
        if renk: cv2.fillPoly(im, [k], renk, cv2.LINE_AA, 4); continue
        x0, y0, x1, y1 = max(int(x - 2 * r), 0), max(int(y - 2 * r), 0), min(int(x + 2 * r) + 8, W), min(int(y + 2 * r) + 8, H)
        if x1 <= x0 or y1 <= y0: return
        g = im[y0:y1, x0:x1].copy(); cv2.fillPoly(g, [k - [x0 * 16, y0 * 16]], (30, 40, 50), cv2.LINE_AA, 4); im[y0:y1, x0:x1] = cv2.addWeighted(im[y0:y1, x0:x1], .72, g, .28, 0)


def nokta(ek, x, y, r, renk):
    q = int(r * 3) + 1; x0, y0 = int(x) - q, int(y) - q; h, w = ek.shape[:2]
    if x0 < 0 or y0 < 0 or x0 + 2 * q >= w or y0 + 2 * q >= h: return
    v = np.arange(2 * q + 1); ek[y0:y0 + 2 * q + 1, x0:x0 + 2 * q + 1] += (np.exp(-((v + y0 - y) ** 2) / r ** 2)[:, None] * np.exp(-((v + x0 - x) ** 2) / r ** 2)[None])[..., None] * renk


def yildiz(ek, x, y, r, g):
    q = int(r); x0, y0 = int(x) - q, int(y) - q; h, w = ek.shape[:2]
    if x0 < 0 or y0 < 0 or x0 + 2 * q >= w or y0 + 2 * q >= h: return
    v = np.arange(2 * q + 1); a, b = np.abs(v + y0 - y)[:, None], np.abs(v + x0 - x)[None]
    p = np.exp(-a / (r * .22) - b / 1.8) + np.exp(-b / (r * .22) - a / 1.8) + .8 * np.exp(-(a ** 2 + b ** 2) / (r * .13) ** 2)
    ek[y0:y0 + 2 * q + 1, x0:x0 + 2 * q + 1] += np.clip(p, 0, 1.3)[..., None] * np.array([170, 235, 255]) * g


def kus(im, x, y, b, k, yon):
    """kâğıt kesim martı: iki kanat + gövde, hafif gölge"""
    if not (-b < x < W + b and -b < y < H + b): return
    def cok(p, dx, dy): return np.round((np.float32(p) * [b * yon, b] + [x + dx, y + dy]) * 16).astype(np.int32)
    uc = -.42 * k - .1
    par = [([(-.05, 0), (.10, -.02), (-.22, uc * .7 - .05), (-.62, uc)], (188, 200, 208)), ([(-.10, .02), (.12, 0), (.34, uc * .7 - .05), (.60, uc)], (235, 243, 250)),
           ([(-.24, .05), (.0, -.05), (.24, -.01), (.32, .02), (.2, .06), (0, .08)], (245, 250, 253))]
    x0, y0, x1, y1 = (int(v) for v in (max(x - b, 0), max(y - b, 0), min(x + b, W), min(y + b, H)))
    if x1 - x0 < 2 or y1 - y0 < 2: return
    al = np.zeros((y1 - y0, x1 - x0), np.uint8)
    for p, _ in par: cv2.fillPoly(al, [cok(p, 5 - x0, 9 - y0)], 90, cv2.LINE_AA, 4)
    al = cv2.GaussianBlur(al, (0, 0), 4)[..., None] / 255
    im[y0:y1, x0:x1] = (im[y0:y1, x0:x1] * (1 - al)).astype(np.uint8)
    for p, r in par: cv2.fillPoly(im, [cok(p, 0, 0)], r, cv2.LINE_AA, 4)


def ses_kes(kl):
    """döngü: ses, sondan ikinci "…" ile biten kelimede biter; 100 ms boşluk + çok kısık oda sesi (colab/sabah.py ile aynı ayar)"""
    w = json.load(open(f"{kl}/ses_tam.json", encoding="utf-8"))["words"]
    if os.path.exists(f"{kl}/ses_yama.json"):  # yalnız bir cümle yeniden okunduysa ham kayda eklenir (ses_tam zamanları yamalı sese göredir)
        y = json.load(open(f"{kl}/ses_yama.json", encoding="utf-8")); (a, b), (c, d) = y["eski"], y["yeni"]
        db = lambda yol, x, z: float(re.search(r"mean_volume: (\S+)", subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(x), "-to", str(z), "-i", yol, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr)[1])
        g = db(f"{kl}/ses_ham.mp3", a, b) - db(f"{kl}/ses_yama.mp3", c, d); assert abs(g) < 8, g
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{kl}/ses_ham.mp3", "-i", f"{kl}/ses_yama.mp3", "-filter_complex",
                        f"[0:a]asplit[p][q];[p]atrim=0:{a},afade=t=out:st={a - .02}:d=0.02,aresample=44100[x];[1:a]atrim={c}:{d},asetpts=PTS-STARTPTS,volume={g:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={d - c - .02}:d=0.02,aresample=44100,aformat=channel_layouts=mono[y];[q]atrim={b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,aresample=44100[z];[x][y][z]concat=n=3:v=0:a=1", "-b:a", "192k", f"{kl}/yamali.mp3"], check=True)
        os.replace(f"{kl}/yamali.mp3", f"{kl}/ses_ham.mp3"); print("ses yaması", f"{g:+.1f} dB")
    if sum(x["text"].endswith("…") for x in w) < 2:  # başa bağlanmayan video: ses olduğu gibi
        son = w[-1]["end"] + .1  # ses_tam kısaltıldıysa ham kaydın sonu da atılır
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", f"{son:.2f}", "-i", f"{kl}/ses_ham.mp3", "-af", f"afade=t=out:st={son - .04:.3f}:d=0.04", "-ar", "44100", f"{kl}/ses.mp3"], check=True)
        return json.dump({"words": w}, open(f"{kl}/ses.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    i = [n for n, x in enumerate(w) if x["text"].endswith("…")][-2]; son = w[i]["end"] + .07
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", f"{son:.2f}", "-i", f"{kl}/ses_ham.mp3", "-f", "lavfi", "-i", "anoisesrc=c=pink:a=0.006:r=44100", "-filter_complex",
                    f"[0:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={son - .025:.3f}:d=0.025,apad=pad_dur=0.1[v];[1:a]lowpass=f=3000[n];[v][n]amix=inputs=2:duration=first:normalize=0", f"{kl}/ses.mp3"], check=True)
    json.dump({"words": w[:i + 1]}, open(f"{kl}/ses.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


def titreme(kl):
    """yakın karelerde kayma hızının ani değişimi (px, 1440'ta); kesmeler hariç. 0,5 altı gözle görülmez. İlk ve son kare farkı da yazılır (döngü)"""
    ad = os.path.basename(os.path.normpath(kl)); c = cv2.VideoCapture(f"{kl}/cikti/{ad}.mp4"); on = None; v = []; ilk = son = None
    pen = cv2.createHanningWindow((360, 360), cv2.CV_32F)
    while True:
        ok, f = c.read()
        if not ok: break
        son = f; ilk = f if ilk is None else ilk
        g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (360, 640), interpolation=cv2.INTER_AREA)[:360].astype(np.float32)
        if on is not None: v.append(cv2.phaseCorrelate(on, g, pen)[0] if np.abs(g - on).mean() < 6 else (np.nan, np.nan))
        on = g
    v = np.array(v) * 4; a = np.hypot(*np.diff(v, axis=0).T); y = a[~np.isnan(a)]
    s = f"kare {len(v) + 1}; ani değişim ortanca {np.median(y):.2f} px, %99 {np.percentile(y, 99):.2f} px, en çok {y.max():.2f} px (sn {np.nanargmax(a) / 30:.1f}); 1 px üstü: {[round(i / 30, 1) for i in np.where(a > 1)[0]][:40]}; ilk-son kare farkı {np.abs(ilk.astype(int) - son).mean():.2f}\n"
    open(f"{kl}/cikti/titreme.txt", "w").write(s); print(s)


if __name__ == "__main__": (titreme if "--titreme" in sys.argv else ses_kes)(sys.argv[1])
