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


def _im(ad):
    """Görselin 2 kat boyda kaynağı (bellekte en çok 5)"""
    if ad not in _G:
        if len(_G) > 4:
            _G.pop(next(iter(_G)))
        _G[ad] = gorsel.yukle2(os.path.join(_K, "gorsel", "gemini", ad + ".jpg"))
    return _G[ad]


_D = {}


def _derin(im, ad, u, kb, px=13):
    """Derinlik haritasıyla hafif yana kayma (yakın çok, uzak az): px = 2560'lık görüntüde en çok kayma"""
    from PIL import Image
    if ad not in _D:
        _D.clear()
        d = cv2.imread(os.path.join(_K, "gorsel", "derinlik", ad + ".png"), 0)
        _D[ad] = Image.fromarray(cv2.GaussianBlur(d, (0, 0), 5))
    h, w = im.shape[:2]; z = lerp(*kb, u); s = _D[ad]; a, b = s.size[0] / z, s.size[1] / z
    x, y = (s.size[0] - a) / 2, (s.size[1] - b) / 2
    d = np.asarray(s.resize((w, h), Image.BILINEAR, box=(x, y, x + a, y + b)), np.float32) / 255 - .5
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    return cv2.remap(im, gx + d * 2 * px * (2 * u - 1), gy, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)


_S = {}


def _sis(c, t, a, y=700):
    """Yavaş kayan ince sis bandı (y: bandın ortası)"""
    if y not in _S:
        n = np.clip((noise(0, [260, 120], int(W * 1.4), H) - .42) * 2.1, 0, 1) * np.exp(-((np.arange(H) - y) / 210.0) ** 2)[:, None]
        al = (n * 255).astype(np.uint8)
        _S[y] = np.ascontiguousarray(np.dstack([(al * k_).astype(np.uint8) for k_ in (.86, .94, 1)] + [al]))
    b = _S[y]
    c.set_source_surface(cairo.ImageSurface.create_for_data(memoryview(b.reshape(-1)), cairo.FORMAT_ARGB32, b.shape[1], b.shape[0]), -60 - 16 * t, 0)
    c.paint_with_alpha(a)


def _bant(c, s, a, renk=KREM):
    """Sol altta küçük yazı (kaynak ya da not), koyu bant üstünde"""
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
    w = tx(c, s).x_advance
    box(c, 60, H - 136, w + 56, 80, "#0b0f14", .66 * a)
    text(c, s, 88, H - 80, 44, renk, family="Montserrat", a=a, align="l")


def gor(c, t, d, p):
    """p: ad, kb, toz, sis [alfa, y], isik [x, y, yarıçap, renk, alfa, "alev"|"nefes"], derin, yazi, kaynak, kaynak_an, rozet [x, y, yarıçap, metin, çıkış sn],
    alt [[metin, çıkış sn], ...] (altta alıntı)"""
    u = t / d
    im = gorsel.kb2(_im(p["ad"]), u, *p["kb"])
    if p.get("derin"):
        im = _derin(im, p["ad"], min(max(u, 0), 1), p["kb"])
    paint_img(c, im)
    z = lerp(*p["kb"], u); yer = lambda x, y: (CX + (x - CX) * z, H / 2 + (y - H / 2) * z)
    if p.get("isik"):
        x, y, r, renk, a, tur = p["isik"]
        k_ = .72 + .28 * (math.sin(t * 9.1) * .5 + math.sin(t * 14.3 + 1) * .3 + math.sin(t * 23.7 + 2) * .2) if tur == "alev" else .6 + .4 * math.sin(t * 1.5 - 1.2)
        c.save(); c.set_operator(cairo.OPERATOR_SCREEN); rgrad(c, *yer(x, y), r * z, renk, None, a * k_, 0); c.restore()
    if p.get("toz"):
        _toz(c, t)
    if p.get("sis"):
        _sis(c, t, *p["sis"])
    if p.get("yazi"):
        _bant(c, p["yazi"], ease(seg(t, .3, .8)))
    if p.get("alt"):
        b = 58; sa = 82; h = 90 + sa * len(p["alt"]) + (66 if p.get("kaynak") else 0)
        box(c, 0, H - h, W, h, "#0b0f14", .8 * ease(seg(t, p["alt"][0][1] - .2, p["alt"][0][1] + .3)))
        for i, (s, an) in enumerate(p["alt"]):
            text(c, s, CX, H - h + 92 + i * sa, b, KREM, family="Montserrat", a=ease(seg(t, an, an + .4)))
        if p.get("kaynak"):
            text(c, p["kaynak"], CX, H - 34, 42, AMBER, family="Montserrat", a=ease(seg(t, p["alt"][-1][1] + .3, p["alt"][-1][1] + .8)))
    elif p.get("kaynak"):
        _bant(c, p["kaynak"], ease(seg(t, p.get("kaynak_an", .3), p.get("kaynak_an", .3) + .5)), AMBER)
    if p.get("rozet"):
        x, y, r, s, an = p["rozet"]
        v = pop(t, an, .28)
        if v:
            c.save(); c.translate(*yer(x, y)); c.scale(v, v)
            circ(c, 4, 7, r, "#000000", .35); circ(c, 0, 0, r, "#D8362E")
            text(c, s, 0, r * .37, r * 1.05, "#ffffff", family="Montserrat"); c.restore()


def kart(c, t, d, p):
    """Kararmış görsel üstünde yazılar. p: ad, kb, koyu, satir [{m, y, b, r, an, sol, son}], arapca {m, y, an}, kaynak, kaynak_an, kapan, zemin [[görsel, çıkış sn], ...],
    koyular [[sn, koyuluk], ...]: karartma zamanla değişir (koyu yerine)
    an: çıkış sn, son: geri çekilme sn, sol: sola dayalı x, kapan: ekranın karardığı sn"""
    gor(c, t, d, {"ad": p["ad"], "kb": p["kb"]})
    for ad, an in p.get("zemin", []):  # söz ilerledikçe arkadaki görüntü değişir
        a = ease(seg(t, an - .2, an + .5))
        if a:
            c.push_group(); gor(c, t, d, {"ad": ad, "kb": p["kb"]}); c.pop_group_to_source(); c.paint_with_alpha(a)
    if p.get("koyular"):
        k = p["koyular"][0][1]
        for an, v in p["koyular"][1:]:
            k = lerp(k, v, ease(seg(t, an, an + .5)))
    else:  # zemin değişirken görüntü kısa süre aydınlanır
        k = p.get("koyu", .84) * (1 if p.get("ani") else .6 + .4 * ease(seg(t, 0, .5)))
        for _, an in p.get("zemin", []):
            k -= .17 * ease(seg(t, an - .2, an + .3)) * (1 - ease(seg(t, an + .7, an + 1.4)))
    box(c, 0, 0, W, H, ZEMIN, k)
    if p.get("arapca"):
        a = p["arapca"]
        if "_ar" not in a:
            im = arabic_rgba(a["m"], 100, (240, 196, 108)); a["_ar"] = im
            a["_s"] = min(1, 1640 / im.shape[1])
        c.save(); c.translate(CX, a["y"]); c.scale(a["_s"], a["_s"]); paste(c, a["_ar"], 0, 0, ease(seg(t, a["an"], a["an"] + .7))); c.restore()
    for s in p["satir"]:
        a = ease(seg(t, s["an"], s["an"] + .45)) * (1 - .62 * ease(seg(t, s["son"], s["son"] + .5)) if "son" in s else 1)
        if a:
            text(c, s["m"], s.get("sol", CX), s["y"], s["b"], s["r"], family="Montserrat", a=a, align="l" if "sol" in s else "c")
    if p.get("kaynak"):
        text(c, p["kaynak"], CX, H - 74, 44, AMBER, family="Montserrat", a=.92 * ease(seg(t, p["kaynak_an"], p["kaynak_an"] + .5)))
    if p.get("kapan"):
        box(c, 0, 0, W, H, "#000000", ease(seg(t, p["kapan"], p["kapan"] + .6)))


def cizelge(c, t, d, p):
    """Dünya - berzah - diriliş çizgisi. p: ad, kb, dirilis, engel, berzah (çıkış sn), kaynak"""
    kart(c, t, d, {"ad": p["ad"], "kb": p["kb"], "satir": [], "kaynak": p["kaynak"], "kaynak_an": p["engel"]})
    y, a, b = 520, 330, 1590
    line(c, [(a, y), (b, y)], KREM, 5, .28)
    u = ease(seg(t, p["engel"], p["engel"] + 1.6))
    if u:
        line(c, [(a, y), (lerp(a, b, u), y)], AMBER, 14, .95)
    for x, s, an in ((a, "DÜNYA", .1), (b, "DİRİLİŞ", p["dirilis"])):
        v = ease(seg(t, an, an + .5))
        if v:
            circ(c, x, y, 24 * v, KREM); text(c, s, x, y + 108, 58, KREM, family="Montserrat", a=v)
    v = ease(seg(t, p["berzah"], p["berzah"] + .5))
    if v:
        text(c, "BERZAH", CX, y - 66, 108, AMBER, family="Montserrat", a=v); text(c, "aradaki engel", CX, y + 108, 46, KREM, family="Montserrat", a=v)


def ikili(c, t, d, p):
    """Sabah / akşam bölünmüş ekran. p: sol, sag (görsel), aksam, yazi_an (sn), yazi, kaynak"""
    u = t / d; gw = None
    for i, ad in enumerate((p["sol"], p["sag"])):
        im = gorsel.kb2(_im(ad), u, 1.0, 1.05); gw = im.shape[1]
        yarim = im[:, gw // 4:gw // 4 + gw // 2]
        tam = np.zeros_like(im) if i == 0 else tam
        tam[:, i * gw // 2:i * gw // 2 + gw // 2] = yarim
    paint_img(c, tam)
    box(c, W / 2, 0, W / 2, H, ZEMIN, .78 * (1 - ease(seg(t, p["aksam"] - .15, p["aksam"] + .35))))
    box(c, W / 2 - 3, 0, 6, H, KREM, .9)
    for x, s, an in ((W / 4, "SABAH", .1), (3 * W / 4, "AKŞAM", p["aksam"])):
        text(c, s, x, 500, 104, KREM, family="Montserrat", a=ease(seg(t, an, an + .4)), stroke="#0b0f14", sw=12)
    a = ease(seg(t, p["yazi_an"], p["yazi_an"] + .5))
    box(c, 0, H - 236, W, 236, "#0b0f14", .8 * a)
    text(c, p["yazi"], CX, H - 136, 58, KREM, family="Montserrat", a=a); text(c, p["kaynak"], CX, H - 48, 42, AMBER, family="Montserrat", a=a)


def sorular(c, t, d, p):
    """Soru başlığı, sonra üç krem çizgi, sonra amber dördüncü. p: ad, uc (sn), dort (sn)"""
    gor(c, t, d, {"ad": p["ad"], "kb": [1.05, 1.09]})  # aynı toprak duvar, kararmış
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
