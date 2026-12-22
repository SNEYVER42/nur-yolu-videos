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
