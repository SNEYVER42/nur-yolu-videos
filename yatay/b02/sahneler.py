"""B2 kod sahneleri: B1'in kart/harita/sözlük sahneleri + soy şeması + görsel üstüne alıntı."""
import importlib.util, os
from ek import *
import gorsel

_K = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("b01_sahneler", os.path.join(_K, "..", "b01", "sahneler.py"))
_b1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(_b1)
kart, harita, sozluk, CX, ALTIN = _b1.kart, _b1.harita, _b1.sozluk, _b1.CX, _b1.ALTIN
_b1.YER["Busrâ"] = (36.48, 32.52)
_G = {}


def soy(c, t, d, p):
    """p: adlar [..], anlar [sahne içi sn ..]: soy halkaları sırayla yanar"""
    _b1._zemin(c, 41)
    text(c, p["ust"], CX, 150, 40, ALTIN, family="Montserrat", a=seg(t, 0, 0.8))
    n = len(p["adlar"])
    for i, (ad, an) in enumerate(zip(p["adlar"], p["anlar"])):
        y, u = 300 + i * 170, ease(seg(t, an, an + 0.8))
        if u <= 0:
            continue
        if i:
            box(c, CX - 2, y - 122, 4, 66 * u, ALTIN, 0.85)
        text(c, ad, CX, y, 84 if i < n - 1 else 96, "#f3e2b8", family="Cardo", a=u, stroke="#1a120b", sw=6)
    text(c, p["kaynak"], CX, 1010, 36, "#d6b25a", family="Cardo", italic=True, bold=False, a=seg(t, 1.0, 1.8))


def alinti(c, t, d, p):
    """p: dosya, kb, satirlar, kaynak, an (yazının çıkış sn): görsel üstüne sabit, sade alıntı"""
    if p["dosya"] not in _G:
        _G[p["dosya"]] = gorsel.yukle(os.path.join(_K, p["dosya"]))
    import cv2
    im = gorsel.kb(_G[p["dosya"]], min(max(t / d, 0), 1), *p["kb"])
    paint_img(c, im)
    a = ease(seg(t, p["an"], p["an"] + 0.7))
    h = 110 + 74 * len(p["satirlar"])
    if p.get("ust"):  # görselin önemli kısmı alttaysa yazı üstte
        c.translate(0, -(H - h - 60))
    box(c, 0, H - h - 60, W, h + 60, "#120c07", 0.72 * a)
    for i, s in enumerate(p["satirlar"]):
        text(c, s, CX, H - h + 30 + i * 74, 58, "#f6ead0", family="Cardo", italic=True, bold=False, a=a)
    text(c, p["kaynak"], CX, H - 45, 34, "#d6b25a", family="Cardo", italic=True, bold=False, a=a)


# ---- kabartmalı eski harita (Hicaz – Şam bölgesi)
def _pj(lon, lat):
    return 960 + (lon - 39.5) * 58, 560 - (lat - 27.2) * 66


_KARA = [
    [(35.0, 29.5), (34.95, 28.1), (35.6, 27.4), (36.5, 26.0), (37.2, 24.8), (38.1, 23.9), (39.0, 22.0), (39.2, 21.2), (40.2, 20.0), (41.2, 18.6),
     (42.3, 17.0), (42.8, 15.0), (43.3, 12.6), (60, 12), (60, 22), (58.6, 23.7), (56.6, 24.4), (56.3, 26.2), (55.2, 25.4), (54, 24.2), (51.8, 24.1),
     (51.5, 25.9), (50.9, 25.6), (50.1, 26.6), (49.2, 27.6), (48.3, 28.6), (48.0, 29.9), (49.0, 30.4), (50.2, 30.1), (51.3, 27.9), (54, 26.6), (57, 27), (60, 25.5),
     (60, 40), (20, 40), (20, 36.4), (28, 36.7), (30.6, 36.8), (32.5, 36.1), (34.5, 36.8), (36.1, 36.6), (35.8, 35.4), (35.6, 34.0), (35.0, 32.8), (34.5, 31.6), (34.2, 31.3),
     (33.0, 31.1), (32.6, 29.95), (33.2, 28.6), (34.25, 27.75), (34.6, 28.6), (34.9, 29.5)],
    [(20, 31), (23, 32.6), (25, 31.6), (29, 30.9), (31, 31.5), (32.3, 31.2), (32.5, 29.9), (33.6, 27.8), (34.6, 25.6), (35.5, 23.9), (36.9, 22), (37.3, 20.8), (38.5, 18), (39.7, 15.5), (43.2, 12.4), (43, 10), (20, 10)],
    [(31.9, 31.6), (33.1, 31.25), (33.1, 30.0), (32.62, 29.95), (32.45, 29.95), (31.9, 30.0)],  # Süveyş berzahı (kanal yok)
    [(32.3, 35.1), (33.0, 35.35), (34.5, 35.65), (33.9, 34.95), (33.0, 34.6), (32.4, 34.75)]]
_YER = {"Mekke": (39.83, 21.42), "Yesrib": (39.61, 24.47), "Busrâ": (36.48, 32.52)}
_YOL = [(39.83, 21.42), (39.3, 22.8), (39.61, 24.47), (38.6, 26.3), (37.6, 27.6), (36.6, 28.9), (36.0, 30.6), (36.48, 32.52)]
_HR = {}


def _harita_zemin():
    import cv2
    gw, gh = 2560, 1440
    s = gw / W
    m = np.zeros((gh, gw), np.uint8)
    for p in _KARA:
        cv2.fillPoly(m, [np.int32([(a * s, b * s) for a, b in (_pj(*q) for q in p)])], 255, cv2.LINE_AA)
    r = np.random.default_rng(4)  # kıyı düz çizgi durmasın: hafif girinti
    dx, dy = (cv2.GaussianBlur(cv2.resize(r.normal(0, 1, (gh // 14, gw // 14)).astype(np.float32), (gw, gh), interpolation=cv2.INTER_CUBIC), (0, 0), 6) * 7 for _ in range(2))
    yy, xx = np.mgrid[0:gh, 0:gw].astype(np.float32)
    m = cv2.remap(m, xx + dx, yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    k = m.astype(np.float32)[:, :, None] / 255
    # kabartma: çok ölçekli gürültü + Hicaz dağ sırası, sol üstten ışık
    n = sum(cv2.resize(r.normal(0, 1, (gh // o + 2, gw // o + 2)).astype(np.float32), (gw, gh), interpolation=cv2.INTER_CUBIC) * a for o, a in ((160, 1.0), (60, .7), (26, .5), (11, .25)))
    dag = np.zeros((gh, gw), np.float32)
    sira = [(35.6, 33.8), (35.7, 31), (35.6, 29), (37.0, 27), (38.6, 25), (39.9, 22.6), (40.8, 20.6), (42.4, 18.4), (43.7, 15.5)]
    cv2.polylines(dag, [np.int32([(a * s, b * s) for a, b in (_pj(*q) for q in sira)])], False, 1.0, 110)
    dag = cv2.GaussianBlur(dag, (0, 0), 38)
    z = n * (0.25 + 1.0 * dag)
    isik = np.clip((cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=5) + cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=5)) * -0.035, -0.42, 0.34)[:, :, None]
    kara = cv2.resize(paper("#c9a56b", 12, var=0.22), (gw, gh), interpolation=cv2.INTER_CUBIC).astype(np.float32) * (1 + isik)
    deniz = cv2.resize(paper("#27444b", 5, var=0.18), (gw, gh), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    ic = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5)[:, :, None]
    dis = cv2.distanceTransform((m <= 127).astype(np.uint8), cv2.DIST_L2, 5)[:, :, None]
    kara *= 1 - 0.45 * np.exp(-ic / 14)
    deniz *= 1 + 0.55 * np.exp(-dis / 26) + 0.10 * (np.sin(dis / 5.5) > .55) * np.exp(-dis / 50)
    return vignette(np.clip(deniz * (1 - k) + kara * k, 0, 255).astype(np.uint8), 0.6)


def yol_haritasi(c, t, d, p):
    """Mekke → Busrâ kervan yolu; zemin ve yazı sabit, yalnız yol çizilir"""
    if "z" not in _HR:
        _HR["z"] = _harita_zemin()
    paint_img(c, _HR["z"])
    P = np.array([_pj(*q) for q in _YOL])
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])  # Catmull-Rom eğrisi
    pts = []
    for v in np.linspace(0, len(P) - 1.0001, 200):
        i, f = int(v), v % 1
        a_, b_, c_, d_ = Q[i:i + 4]
        pts.append(tuple(0.5 * (2 * b_ + (c_ - a_) * f + (2 * a_ - 5 * b_ + 4 * c_ - d_) * f ** 2 + (3 * b_ - a_ - 3 * c_ + d_) * f ** 3)))
    u = ease(seg(t, 0.4, d - 1.0))
    for renk, kal, al in (("#2a140c", 13, .45), ("#a3291c", 7, 1)):
        c.set_dash([20, 13]); partial_stroke(c, pts, u); col(c, renk, al); c.set_line_width(kal); c.stroke()
    c.set_dash([])
    j = int(u * 199)
    circ(c, *pts[j], 15, "#2a140c"); circ(c, *pts[j], 10, "#e0b24f")
    for ad, (lo, la) in _YER.items():
        x, y = _pj(lo, la)
        a = 1.0 if ad != "Busrâ" else ease(seg(t, d - 1.8, d - 1.1)) * .65 + .35
        circ(c, x, y, 14, "#1e130b"); circ(c, x, y, 8, "#f1cf7a")
        text(c, ad, x + 30, y + 16, 54, "#fff2d2", family="Cardo", align="l", a=a, stroke="#1e130b", sw=9)
        text(c, ad, x + 30, y + 16, 54, "#fff2d2", family="Cardo", align="l", a=a)
    for ad, lo, la, b in (("KIZILDENİZ", 37.72, 22.25, 22), ("AKDENİZ", 28.5, 33.6, 34), ("HİCAZ", 44.2, 23.2, 40), ("ŞAM BÖLGESİ", 41.2, 33.9, 40)):
        text(c, ad, *_pj(lo, la), b, "#e9d3a0", family="Montserrat", a=0.62)
