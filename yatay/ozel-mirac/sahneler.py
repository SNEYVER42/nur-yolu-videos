"""Miraç özel kod sahneleri: B2'nin kart/sözlük/alıntı sahneleri + gece haritası, ayet, gök kapısı soruları, yedi gök, kandil sayacı, beş vakit, bölümler."""
import importlib.util, os
import cv2
from ek import *
from k import partial_stroke, lgrad
import gorsel

_K = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("b02_sahneler", os.path.join(_K, "..", "b02", "sahneler.py"))
_b2 = importlib.util.module_from_spec(_s); _s.loader.exec_module(_b2)
sozluk, CX, ALTIN, _zemin = _b2.sozluk, _b2.CX, _b2.ALTIN, _b2._b1._zemin
KREM, SARI = "#f3e2b8", "#ffd45a"
_ON = {}
import param
_text0, _yazi0 = text, param.yazi


def text(c, s, x, y, size, h, italic=False, bold=True, **kw):
    """İnce eğik krem yazı okunmuyordu: küçük/eğik yazılar kalın, dik, sarı ve bir boy büyük"""
    if italic:
        size, h, kw = size * 1.14, SARI, {"stroke": "#120c07", "sw": 8, **kw}
    return _text0(c, s, x, y, size, h, bold=bold or italic, **kw)


_b2.text = _b2._b1.text = param.text = text
param.yazi = lambda c, s, x, y, size, h, **kw: _yazi0(c, s, x, y, size * 1.2, SARI, **{**kw, "italic": False, "bold": True})


def ayet_kart(c, t, d, p):
    param.ayet(c, t, d, p)


def kart(c, t, d, p):
    """B1 kartı + isteğe bağlı ikinci olay (alt2, an2): uzun kartta ortada yeni satır açılır"""
    _b2.kart(c, t, d, p)
    if p.get("alt2"):
        text(c, p["alt2"], CX, 810, 54, ALTIN, family="Cardo", a=ease(seg(t, p["an2"], p["an2"] + 0.8)))


def _foto(c, dosya, u, z0=1.0, z1=1.0, koyu=0.0):
    if dosya not in _ON:
        _ON[dosya] = gorsel.yukle2(os.path.join(_K, dosya))
    paint_img(c, gorsel.kb2(_ON[dosya], u, z0, z1))
    if koyu:
        box(c, 0, 0, W, H, "#070b18", koyu)


def alinti(c, t, d, p):
    """B2 alıntısının büyük yazılı hâli; kaynak yoksa yazı bantta ortalanır"""
    _foto(c, p["dosya"], t / d, *p["kb"][:2])
    a = ease(seg(t, p["an"], p["an"] + 0.5)); n = len(p["satirlar"]); h = 88 * n + (150 if p["kaynak"] else 96)
    box(c, 0, H - h, W, h, "#0c0805", 0.82 * a); box(c, 0, H - h, W, 5, ALTIN, a)
    for i, s in enumerate(p["satirlar"]):
        text(c, s, CX, H - h + 92 + i * 88, 64, SARI, family="Montserrat", a=a, stroke="#000000", sw=9)
    if p["kaynak"]:
        text(c, p["kaynak"], CX, H - 38, 38, "#ffffff", family="Montserrat", a=a, stroke="#000000", sw=6)


def ayet_gece(c, t, d, p):
    """p: dosya, arapca [satır], meal [[metin, an]], kaynak. Yazı sabit, meal okundukça açılır"""
    _foto(c, p["dosya"], t / d, 1.0, 1.04, 0.38)
    if "_ar" not in p:
        im = [arabic_rgba(s, 84, (240, 208, 126)) for s in p["arapca"]]
        p["_ar"] = [i if i.shape[1] <= 1680 else cv2.resize(i, (1680, int(i.shape[0] * 1680 / i.shape[1])), interpolation=cv2.INTER_AREA) for i in im]
    y = 70
    for i, im in enumerate(p["_ar"]):
        paste(c, im, CX, y + im.shape[0] / 2, seg(t, 0.2 + i * 0.8, 1.2 + i * 0.8)); y += im.shape[0] + 14
    y0 = max(y + 90, 480)
    for i, (s, an) in enumerate(p["meal"]):
        text(c, s, CX, y0 + i * 82, 58, "#fff6df", family="Cardo", italic=True, bold=False, a=ease(seg(t, an, an + 0.7)), stroke="#0a0f1e", sw=7)
    text(c, p["kaynak"], CX, 1015, 38, ALTIN, family="Cardo", italic=True, a=seg(t, 1.0, 1.8), stroke="#0a0f1e", sw=6)


_KUDUS, _MEKKE = (35.235, 31.778), (39.83, 21.42)


def gece_haritasi(c, t, d, p):
    """Gece renkli kabartmalı harita: Mekke'den Kudüs'e tek ışık yayı"""
    if "h" not in _ON:
        z = _b2._harita_zemin().astype(np.float32) * np.float32([0.78, 0.56, 0.42])  # BGR: gece mavisi
        _ON["h"] = np.clip(z, 0, 255).astype(np.uint8)
    paint_img(c, _ON["h"])
    (x0, y0), (x1, y1) = _b2._pj(*_MEKKE), _b2._pj(*_KUDUS)
    mx, my = (x0 + x1) / 2 + 150, (y0 + y1) / 2 - 60
    pts = [((1 - v) ** 2 * x0 + 2 * v * (1 - v) * mx + v * v * x1, (1 - v) ** 2 * y0 + 2 * v * (1 - v) * my + v * v * y1) for v in np.linspace(0, 1, 160)]
    u = ease(seg(t, 0.7, p.get("varis", d - 1.4)))
    for w_, a_, h_ in ((34, 0.10, "#ffd98a"), (18, 0.22, "#ffdf9c"), (7, 1.0, "#fff1cf")):
        partial_stroke(c, pts, u); col(c, h_, a_); c.set_line_width(w_); c.stroke()
    hx_, hy_ = pts[int(u * 159)]
    rgrad(c, hx_, hy_, 70, "#fff3d2", None, 0.85, 0)
    for ad, (x, y), a, dx, al in (("Mekke", (x0, y0), 1.0, 34, "l"), ("Kudüs", (x1, y1), 0.4 + 0.6 * ease(seg(u, 0.9, 1.0)), -34, "r")):
        circ(c, x, y, 15, "#10131f"); circ(c, x, y, 9, "#ffd98a")
        text(c, ad, x + dx, y + 20, 76, "#fff2d2", family="Cardo", align=al, a=a, stroke="#10131f", sw=10)
    a = ease(seg(t, p.get("yazi", 2.0), p.get("yazi", 2.0) + 0.8))
    text(c, "1.200 km'den fazla", 1480, 520, 76, KREM, family="Cardo", a=a, stroke="#10131f", sw=9)
    text(c, "bugünkü ölçüyle, kuş uçuşu", 1480, 590, 42, ALTIN, family="Cardo", italic=True, bold=False, a=a, stroke="#10131f", sw=7)


def kapi_soru(c, t, d, p):
    """Kapalı gök kapısı önünde soru-cevap. p: satir [[soru, an, cevap, an]]"""
    paint_img(c, _ON.setdefault("kapi", cv2.imread(os.path.join(_K, "gorsel/k07-ilk.png"))))
    for i, (s, a, y_, b) in enumerate(p["satir"]):
        y = 420 + i * 150
        for m, an, x, h_ in ((s, a, 390, KREM), (y_, b, 1530, "#ffd98a")):
            text(c, m, x, y, 50 if h_ == KREM else 60, h_, family="Cardo", italic=h_ == KREM, a=ease(seg(t, an, an + 0.5)), stroke="#0a1020", sw=10)


def yedi_gok(c, t, d, p):
    """Yedi kat gök: yükselen ışık sütununun önünde okunan kat yanar. p: kat [[ad, an, ad_an]]"""
    _foto(c, "gorsel/gok-zemin.png", 0.0, koyu=0.42)
    n, adim = len(p["kat"]), 132
    for i, (ad, an, ad_an) in enumerate(p["kat"]):
        y = 1010 - i * adim
        u = ease(seg(t, an - 0.1, an + 0.6))
        simdi = u * (1 - ease(seg(t, p["kat"][i + 1][1] - 0.1, p["kat"][i + 1][1] + 0.6))) if i + 1 < n else u
        yay = [(960 + 900 * math.sin(v), y + 172 - 120 * math.cos(v)) for v in np.linspace(-1.2, 1.2, 60)]
        for w_, a_ in ((22, 0.10), (9, 0.22), (3, 0.9)):
            line(c, yay, "#ffd98a" if u > 0 else "#8f9fd6", w_, a_ * (0.30 + 0.35 * u + 0.35 * simdi))
        if u > 0:
            rgrad(c, 960, y, 60 + 90 * simdi, "#fff3d2", None, 0.35 * u + 0.55 * simdi, 0)
        text(c, str(i + 1), 960, y + 21, 62, "#fff6df" if u > 0.5 else "#a9b5de", family="Cardo", stroke="#0a1020", sw=9)
        a = ease(seg(t, ad_an, ad_an + 0.4))
        text(c, ad, 1060, y + 23, 66, "#fff6df" if simdi > 0.5 else "#d9bd7c", family="Cardo", align="l", a=a, stroke="#0a1020", sw=10)


def isimli(c, t, d, p):
    """Görsel üstünde ad: p: dosya, arapca, baslik, alt, an (alt satır)"""
    _foto(c, p["dosya"], t / d, 1.0, 1.05)
    for i in range(40):
        box(c, 0, 640 + i * 9, W, 440 - i * 9, "#060a18", 0.045)
    if "_ar" not in p:
        p["_ar"] = arabic_rgba(p["arapca"], 96, (240, 208, 126))
    paste(c, p["_ar"], CX, 760, seg(t, 0.1, 0.9))
    text(c, p["baslik"], CX, 920, 108, KREM, family="Cardo", a=ease(seg(t, 0.2, 1.0)), stroke="#0a1020", sw=9)
    text(c, p["alt"], CX, 1005, 50, ALTIN, family="Cardo", italic=True, bold=False, a=ease(seg(t, p["an"], p["an"] + 0.7)), stroke="#0a1020", sw=6)


def _kandil(c, x, y, s, yan, t, k):
    if yan > 0:
        rgrad(c, x, y - 20 * s, 62 * s, "#ffb84d", None, 0.42 * yan, 0)
    ell(c, x, y + 8 * s, 30 * s, 13 * s, "#8a4a26" if yan > 0.5 else "#4a2f22"); ell(c, x, y + 3 * s, 25 * s, 7 * s, "#3a2015")
    if yan > 0:
        h_ = (30 + 2.5 * math.sin(t * 7 + k * 1.7)) * s
        ell(c, x, y - h_ / 2, 7.5 * s, h_ / 2, "#ffc95e", yan); ell(c, x, y - h_ * 0.36, 4 * s, h_ * 0.3, "#fff6d8", yan)


def kandil_sayac(c, t, d, p):
    """50 kandil → 5. p: adim [[an, kalan]]"""
    _zemin(c, 53, "#17131a")
    n = 50
    for an, k in p["adim"]:
        if t >= an:
            n = k
    text(c, str(n), CX, 330, 270, KREM, family="Cardo", stroke="#120d0a", sw=8)
    text(c, "vakit namaz", CX, 420, 54, ALTIN, family="Cardo", italic=True, bold=False)
    for i in range(50):
        r, q = divmod(i, 10)
        yan = 1.0
        for an, k in p["adim"]:
            if i >= k:
                yan = 1 - ease(seg(t, an, an + 0.6)); break
        _kandil(c, 420 + q * 120, 540 + r * 98, 1.0, yan, t, i)
    text(c, "Buhârî, Menâkıbü'l-ensâr 42", CX, 1050, 34, "#d6b25a", family="Cardo", italic=True, bold=False, a=seg(t, 0.8, 1.6))


_GUN = [(0.0, "#2c3566", "#e8955a"), (0.32, "#4f8fc4", "#d8e4e2"), (0.55, "#5b86ad", "#ecd3a0"), (0.78, "#3a2c5c", "#e2693a"), (1.0, "#060a20", "#1d2750")]


def _renk(u, k):
    for (a, *r0), (b, *r1) in zip(_GUN, _GUN[1:]):
        if u <= b:
            f = (u - a) / (b - a)
            return "#" + "".join("%02x" % round(lerp(int(r0[k][i:i + 2], 16), int(r1[k][i:i + 2], 16), f)) for i in (1, 3, 5))
    return _GUN[-1][k + 1]


def vakitler(c, t, d, p):
    """Bir günün beş vakti: gökyüzü sabahtan geceye döner, vakitler sırayla yanar"""
    u = seg(t, 0.15, d - 0.8)
    lgrad(c, [(0, _renk(u, 0)), (0.85, _renk(u, 1)), (1, _renk(u, 1))])
    if "bulut" not in _ON:
        _ON["bulut"] = cv2.GaussianBlur(cv2.imread(os.path.join(_K, "gorsel/gemini/m43.png")), (0, 0), 1.2)
    gece = ease(seg(u, 0.82, 1.0))
    paint_img(c, _ON["bulut"], 0.42 * (1 - 0.75 * gece))
    if gece > 0:
        c.save(); c.push_group(); stars(c, 0, 160, 9, ymax=0.7, rmax=2.4); c.pop_group_to_source(); c.paint_with_alpha(gece); c.restore()
    v = u / 0.8  # güneş yayı: sabah ufukta, öğle tepede, akşam batar
    x, y = 230 + 1095 * v, 840 - 620 * math.sin(math.pi * min(v, 1.12))
    rgrad(c, x, y, 420, "#ffe0a0", None, 0.65 * (1 - gece), 0); circ(c, x, y, 52, "#fff4d8", 1 - gece)
    circ(c, 1690, 300, 46, "#f3efe0", gece); rgrad(c, 1690, 300, 200, "#dfe6ff", None, 0.35 * gece, 0)
    hills(c, -40, W + 40, 760, 90, 21, "#2a1f24", n=7); hills(c, -40, W + 40, 860, 60, 33, "#140e10", n=9)
    for i, (a_, v_) in enumerate((("Sabah", 0.0), ("Öğle", 0.34), ("İkindi", 0.58), ("Akşam", 0.78), ("Yatsı", 0.95))):
        on = ease(seg(u, v_ - 0.02, v_ + 0.06)) if i else 1.0
        text(c, a_, 230 + 365 * i, 1000, 76, "#ffe9b8" if on > 0.5 else "#8d7f72", family="Cardo", stroke="#0c0809", sw=9)


def bolumler(c, t, d, p):
    """1. ve 2. bölümün kapakları yan yana"""
    _zemin(c, 17)
    for i, (f, ad) in enumerate((("gorsel/kapak-b1.jpg", "1. Bölüm · Fil Yılı"), ("gorsel/kapak-b2.jpg", "2. Bölüm · Doğum Gecesi"))):
        if f not in _ON:
            _ON[f] = cv2.imread(os.path.join(_K, f))
        a = ease(seg(t, 0.2 + i * 1.2, 0.9 + i * 1.2)); x = 110 + i * 870
        box(c, x - 6, 274, 842, 482, ALTIN, 0.9 * a)
        c.save(); c.translate(x, 280); c.scale(830 / W, 470 / H); paint_img(c, _ON[f], a); c.restore()
        text(c, ad, x + 415, 850, 58, KREM, family="Cardo", a=a)
    text(c, "PEYGAMBER EFENDİMİZ'İN HAYATI", CX, 180, 44, ALTIN, family="Montserrat", a=seg(t, 0, 0.7))
