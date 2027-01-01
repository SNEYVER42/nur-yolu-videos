"""Kabirde İlk Gece kod sahneleri: görsel + uçuşan toz / küçük yazı / bildirim rozeti, dört soru çizgisi."""
import math, os, random
from ek import *
import gorsel

_K = os.path.dirname(os.path.abspath(__file__))
_G = {}
CX = W / 2
KREM, AMBER, ZEMIN = "#F2EAD3", "#F0A93A", "#0F1720"


def _toz(c, t, n=70):
    r = random.Random(4)
    for _ in range(n):
        x0, y0, vx, vy, b, f = r.uniform(0, W), r.uniform(0, H), r.uniform(6, 26), r.uniform(-14, -3), r.uniform(1.2, 3.6), r.uniform(0, 6.28)
        circ(c, (x0 + vx * t) % W, (y0 + vy * t + 6 * math.sin(t * .7 + f)) % H, b, "#F3D9A8", .10 + .16 * (1 + math.sin(t * .9 + f)) / 2)


def gor(c, t, d, p):
    """p: dosya, kb, toz (bool), yazi, rozet [x, y, yarıçap, metin, çıkış sn]"""
    if p["dosya"] not in _G:
        if len(_G) > 2:
            _G.pop(next(iter(_G)))
        _G[p["dosya"]] = gorsel.yukle2(os.path.join(_K, p["dosya"]))
    paint_img(c, gorsel.kb2(_G[p["dosya"]], t / d, *p["kb"]))
    if p.get("toz"):
        _toz(c, t)
    if p.get("yazi"):
        a = ease(seg(t, .3, .8))
        box(c, 60, H - 122, p.get("en", 400), 66, "#0b0f14", .62 * a)
        text(c, p["yazi"], 60 + p.get("en", 400) / 2, H - 77, 36, KREM, family="Montserrat", a=a)
    if p.get("rozet"):
        x, y, r, s, an = p["rozet"]
        z, u = lerp(*p["kb"], t / d), pop(t, an, .28)
        if u:
            c.save(); c.translate(CX + (x - CX) * z, H / 2 + (y - H / 2) * z); c.scale(u, u)
            circ(c, 4, 7, r, "#000000", .35); circ(c, 0, 0, r, "#D8362E")
            text(c, s, 0, r * .37, r * 1.05, "#ffffff", family="Montserrat"); c.restore()


def sorular(c, t, d, p):
    """Soru başlığı, sonra üç krem çizgi, sonra amber dördüncü. p: dosya, uc (sn), dort (sn)"""
    gor(c, t, d, {"dosya": p["dosya"], "kb": [1.05, 1.09]})  # aynı toprak duvar, kararmış
    box(c, 0, 0, W, H, ZEMIN, .84 * ease(seg(t, 0, .5)))
    text(c, "Kabirde ilk gece ne olur?", CX, 300, 96, KREM, family="Montserrat", a=ease(seg(t, .1, .6)))
    s = 1 - .45 * ease(seg(t, p["dort"] - .1, p["dort"] + .4))  # dördüncü gelince ilk üçü geri çekilir
    for i in range(3):
        u = ease(seg(t, p["uc"] + i * .38, p["uc"] + i * .38 + .5)); y = 470 + i * 110
        if u:
            text(c, str(i + 1), 560, y + 20, 60, KREM, family="Montserrat", a=u * s)
            line(c, [(640, y), (640 + 720 * u, y)], KREM, 7, .8 * s)
    u = ease(seg(t, p["dort"], p["dort"] + .5))
    if u:
        text(c, "4", 560, 832, 76, AMBER, family="Montserrat", a=u)
        text(c, "BİR SORU DAHA", 640, 832, 84, AMBER, family="Montserrat", a=u, align="l")
