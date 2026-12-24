"""B1 kod sahneleri: başlık kartı, sayı, deve sayacı, harita, sözlük. 1920x1080 tasarım alanı."""
from ek import *

CX = W // 2
ALTIN = "#d9b45f"
_BG = {}


def _zemin(c, seed=7, base="#231a12"):
    if seed not in _BG:
        _BG[seed] = paper(base, seed, var=0.08, burn=0.35)
    paint_img(c, _BG[seed])
    rgrad(c, CX, 470, 950, "#6b5232", None, 0.45, 0)


def _cizgi(c, y, u, w=520):
    box(c, CX - w * u / 2, y, w * u, 3, ALTIN, 0.85)


def kart(c, t, d, p):
    """p: baslik, alt, arapca, ust"""
    _zemin(c, p.get("seed", 7))
    u = ease(seg(t, 0.1, 1.1))
    c.save()  # yazı sabit: ölçek/kaydırma yok, yalnız fade (harf aralığı oynuyordu)
    if p.get("ust"):
        text(c, p["ust"], CX, 330, 40, ALTIN, family="Montserrat", a=seg(t, 0.0, 0.8))
    if p.get("arapca"):
        if "_ar" not in p:
            p["_ar"] = arabic_rgba(p["arapca"], 120, (232, 196, 108))
        # Amiri harekeli metin yüksek: alt kenarı başlığın üstünde kalsın
        alt_kenar = 590 - p.get("boyut", 150) * 0.78 - 25
        paste(c, p["_ar"], CX, alt_kenar - p["_ar"].shape[0] / 2, seg(t, 0.3, 1.2))
    text(c, p["baslik"], CX, 590, p.get("boyut", 150), "#f3e2b8", family="Cardo", a=u,
         stroke="#1a120b", sw=6)
    _cizgi(c, 640, ease(seg(t, 0.6, 1.4)))
    if p.get("alt"):
        text(c, p["alt"], CX, 720 + (p.get("alt_boyut", 46) - 46) // 2, p.get("alt_boyut", 46), "#e9d7ae", family="Cardo", italic=True, bold=False, a=seg(t, 0.9, 1.7))
    c.restore()


def sayi(c, t, d, p):
    """p: a, b, etiket — sayı a'dan b'ye sayar"""
    _zemin(c, 11)
    u = ease(seg(t, 0.2, 1.8))
    n = int(round(lerp(p.get("a", 0), p["b"], u)))
    text(c, str(n), CX, 640, 330, "#f3e2b8", family="Cardo", stroke="#1a120b", sw=8)
    _cizgi(c, 700, ease(seg(t, 1.0, 1.8)), 640)
    text(c, p.get("etiket", ""), CX, 790, 56, ALTIN, family="Montserrat", a=seg(t, 1.2, 2.0))


def sayac(c, t, d, p):
    """Deve sayacı. p: a, b (onlar), adim (sn), deve: True ise 100'lük ızgara"""
    _zemin(c, 23, "#2a1d12")
    a, b, adim = p.get("a", 10), p.get("b", 10), p.get("adim", 0.9)
    birim = 10 if b - a >= 10 else 1  # 1-10 arası tek tek, üstü onar onar
    k = int(cl(t / adim, 0, (b - a) / birim)) if b > a else 0
    n = a + birim * k
    # 10x10 deve ızgarası
    for i in range(100):
        r, q = divmod(i, 20)
        x, y = 250 + q * 75, 430 + r * 105
        on = i < n
        camel(c, x, y, 0.34, "#e2b878" if on else "#4a3a2a", a=1.0 if on else 0.55)
    pp = pop(t, k * adim, 0.25) if k else 1.0
    c.save(); c.translate(CX, 170); s = 1 + 0.15 * (1 - pp); c.scale(s, s)
    text(c, f"{n} DEVE", 0, 40, 110, "#f3e2b8", family="Cardo", stroke="#1a120b", sw=6)
    c.restore()
    if p.get("not"):
        text(c, p["not"], CX, 1000, 44, ALTIN, family="Montserrat", a=seg(t, 0.4, 1.0))


# ---- harita: Arap Yarımadası (boylam, enlem) -> piksel
def _pj(lon, lat):
    return 220 + (lon - 32) * 55, 70 + (34.5 - lat) * 42


_ARABIA = [(34.9, 29.5), (35.6, 28), (36.6, 26), (37.6, 24.6), (38.6, 23.4), (39.2, 21.5), (40.4, 19.6), (41.5, 17.2),
           (42.6, 15.2), (43.4, 12.7), (45, 12.9), (48, 14), (51, 15.2), (52.2, 16.5), (55, 17.5), (57, 18.9),
           (58.6, 20.5), (59.8, 22.5), (58.5, 23.7), (56.4, 24.8), (56.2, 26.2), (55, 25.4), (53, 24.2), (51.6, 24.3),
           (51.2, 26), (50.2, 26.2), (49.5, 27.5), (48.5, 28.6), (47.9, 29.9), (48.6, 30.6), (48.8, 36), (34, 36),
           (34.9, 31.6), (34.3, 31.2)]
_AFRIKA = [(26, 31.5), (32.3, 31.3), (32.6, 29.9), (33.6, 27.6), (35, 24.2), (37.2, 21.1), (38.5, 18.2),
           (39.8, 15.7), (41.6, 13.5), (43.3, 12.4), (44, 10), (26, 10)]
YER = {"Mekke": (39.83, 21.42), "Medine": (39.61, 24.47), "Şam": (36.29, 33.51), "San'a": (44.2, 15.35),
       "Taif": (40.41, 21.27)}


def harita(c, t, d, p):
    """p: rota [yer adları], noktalar [yer adları], odak (yer), etiket"""
    z = 1.0 + 0.06 * t / max(d, 1)
    ox, oy = _pj(*YER[p.get("odak", "Mekke")])
    c.set_source_rgb(*[v / 255 for v in (46, 66, 74)]); c.paint()
    c.save(); c.translate(CX, 540); c.scale(z, z); c.translate(-ox * 0.25 - CX * 0.75, -oy * 0.25 - 540 * 0.75)
    for shp, h in ((_AFRIKA, "#b89a6a"), (_ARABIA, "#d4b483")):
        poly(c, [_pj(*q) for q in shp]); col(c, h); c.fill_preserve()
        col(c, "#3d2b1a", 0.6); c.set_line_width(3); c.stroke()
    rota = p.get("rota", [])
    if len(rota) > 1:
        pts = []
        for a_, b_ in zip(rota, rota[1:]):
            (x0, y0), (x1, y1) = _pj(*YER[a_]), _pj(*YER[b_])
            for i in range(31):
                v = i / 30
                pts.append((lerp(x0, x1, v) + math.sin(v * PI) * 25, lerp(y0, y1, v)))
        u = ease(seg(t, 0.5, max(d - 0.8, 1.2)))
        c.set_dash([18, 12]); partial_stroke(c, pts, u); col(c, "#8c2b1f"); c.set_line_width(7); c.stroke()
        c.set_dash([])
        j = min(int(u * (len(pts) - 1)), len(pts) - 1)
        circ(c, pts[j][0], pts[j][1], 13, "#8c2b1f")
    for ad in p.get("noktalar", list(YER)):
        x, y = _pj(*YER[ad])
        circ(c, x, y, 11, "#1e1b19"); circ(c, x, y, 5, ALTIN)
        text(c, ad, x + 22, y + 12, 40, "#1e1b19", family="Cardo", align="l")
    c.restore()
    text(c, "KIZILDENİZ", *_pj(37.5, 21.3), 26, "#9fb6bd", family="Montserrat")
    if p.get("etiket"):
        box(c, 0, 960, W, 120, "#000000", 0.35)
        text(c, p["etiket"], CX, 1035, 50, "#f3e2b8", family="Cardo", a=seg(t, 0.3, 1.0))


def sozluk(c, t, d, p):
    """p: arapca, kelime, anlam"""
    _zemin(c, 31)
    if "_ar" not in p:
        p["_ar"] = arabic_rgba(p["arapca"], 170, (232, 196, 108))
    paste(c, p["_ar"], CX, 330, seg(t, 0.1, 0.9))
    text(c, p["kelime"], CX, 580, 110, "#f3e2b8", family="Cardo", a=seg(t, 0.5, 1.2))
    _cizgi(c, 630, ease(seg(t, 0.9, 1.6)))
    text(c, p["anlam"], CX, 730, 58, ALTIN, family="Cardo", italic=True, bold=False, a=seg(t, 1.2, 2.0))
