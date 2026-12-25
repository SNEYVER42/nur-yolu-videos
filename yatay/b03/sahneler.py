"""B3 kod sahneleri: B1'in kartı + görsel üstüne alıntı (B2'den, görseller b03 klasöründen)."""
import importlib.util, os
from ek import *
import gorsel

_K = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("b01_sahneler", os.path.join(_K, "..", "b01", "sahneler.py"))
_b1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(_b1)
CX = _b1.CX


def kart(c, t, d, p):
    """B1 kartı; p["gec"]: yazı gecikmesi (önceki sahnenin yazısıyla geçişte üst üste binmesin)"""
    _b1.kart(c, max(t - p.get("gec", 0), 0), d, p)
_G = {}


def alinti(c, t, d, p):
    """p: dosya, kb, satirlar, kaynak, an (yazının çıkış sn): görsel üstüne sabit, sade alıntı"""
    if p["dosya"] not in _G:
        _G[p["dosya"]] = gorsel.yukle2(os.path.join(_K, p["dosya"]))
    im = gorsel.kb2(_G[p["dosya"]], t / d, *p["kb"][:2])
    paint_img(c, im)
    a = ease(seg(t, p["an"], p["an"] + 0.5))
    b = p.get("boyut", 58); sa = int(b * 1.28)  # yazı boyu (kullanıcı: okunmuyordu)
    h = 110 + sa * len(p["satirlar"])
    if p.get("ust"):
        c.translate(0, -(H - h - 60))
    box(c, 0, H - h - 60, W, h + 60, "#120c07", 0.8 * a)
    for i, s in enumerate(p["satirlar"]):
        text(c, s, CX, H - h + 30 + i * sa, b, "#f6ead0", family="Cardo", italic=False, bold=False, a=a, stroke="#120c07", sw=4)
    if p.get("kaynak"):
        text(c, p["kaynak"], CX, H - 45, 44, "#d6b25a", family="Cardo", italic=True, bold=False, a=a)
