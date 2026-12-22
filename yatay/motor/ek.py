"""Dikey stil örnekleri için ek yardımcılar (k.py üstüne)."""
import math, random
import numpy as np, cv2
import cairocffi as cairo
import k as _mk
from k import *


def rr(c, x, y, w, h, r):
    c.new_path()
    c.arc(x + w - r, y + r, r, -PI / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, PI / 2)
    c.arc(x + r, y + h - r, r, PI / 2, PI)
    c.arc(x + r, y + r, r, PI, 1.5 * PI)
    c.close_path()


def circ(c, x, y, r, h=None, a=1.0):
    c.new_path()
    c.arc(x, y, max(r, 0.1), 0, 2 * PI)
    if h:
        col(c, h, a)
        c.fill()


def ell(c, x, y, rx, ry, h=None, a=1.0, rot=0.0):
    c.new_path()
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(max(rx, 0.1), max(ry, 0.1))
    c.arc(0, 0, 1, 0, 2 * PI)
    c.restore()
    if h:
        col(c, h, a)
        c.fill()


def box(c, x, y, w, h, hcol, a=1.0):
    c.new_path()
    c.rectangle(x, y, w, h)
    col(c, hcol, a)
    c.fill()


def line(c, pts, h, w, a=1.0):
    c.new_path()
    poly(c, pts, close=False)
    col(c, h, a)
    c.set_line_width(w)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke()


def pop(t, t0, d=0.25):
    """Belirme ölçeği: 0 -> küçük taşma -> 1."""
    u = (t - t0) / d
    if u <= 0:
        return 0.0
    if u >= 1:
        return 1.0
    return u + 0.25 * math.sin(u * PI)


CAP_ACIK = True  # film.py hazır sahnelerde demo altyazısını kapatır


def cap(c, t, items, y, size, fill="#ffffff", family="Montserrat", stroke="#000000", sw=10, hl=None, hlw=()):
    """items: [(t0, t1, 'metin')]; aktif olanı zıplatarak çizer, hlw kelimeleri hl rengiyle."""
    if not CAP_ACIK:
        return
    for t0, t1, s in items:
        if t0 <= t < t1:
            k = max(pop(t, t0, 0.18), 0.02)
            a = cl((t1 - t) / 0.12)
            c.save()
            c.translate(W / 2, y)
            c.scale(k, k)
            c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            c.set_font_size(size)
            sp = tx(c, "a a").x_advance - tx(c, "aa").x_advance
            ws = s.split(" ")
            tot = sum(tx(c, w).x_advance for w in ws) + sp * (len(ws) - 1)
            x = -tot / 2
            for w in ws:
                hc = hl if (hl and w.strip(".,!?:\"'“”").lower() in hlw) else fill
                x += text(c, w, x, 0, size, hc, family=family, a=a, align="l", stroke=stroke, sw=sw) + sp
            c.restore()


def beats(words, t0=0.4, per=0.55):
    """Kelime/öbek listesinden ardışık altyazı öğeleri üretir."""
    return [(t0 + i * per, t0 + (i + 1) * per, w) for i, w in enumerate(words)]


def scanlines(img, k=0.18, step=4):
    out = img.copy()
    out[::step] = (out[::step] * (1 - k)).astype(np.uint8)
    return out


def chroma(img, d=3):
    b, g, r = cv2.split(img)
    M = np.float32([[1, 0, d], [0, 1, 0]])
    r = cv2.warpAffine(r, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    M[0, 2] = -d
    b = cv2.warpAffine(b, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    return cv2.merge([b, g, r])


def tex(seed, lo=0.85, hi=1.05, sc=(6, 2)):
    """Çarpan dokusu (HxWx1 float32)."""
    return (lo + (hi - lo) * noise(seed, list(sc)))[:, :, None].astype(np.float32)


def mult(img, tx_):
    return np.clip(img.astype(np.float32) * tx_, 0, 255).astype(np.uint8)


def lut_map(img, stops):
    """Gri ton -> renk paleti (stops: [(0..1, '#hex')])."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    xs = np.linspace(0, 1, 256)
    lut = np.zeros((256, 1, 3), np.uint8)
    ps = [p for p, _ in stops]
    for ch, idx in ((0, 2), (1, 1), (2, 0)):
        vs = [hx(h)[idx] * 255 for _, h in stops]
        lut[:, 0, ch] = np.interp(xs, ps, vs)
    return cv2.LUT(cv2.merge([g, g, g]), lut)


def halftone(img, cell=10, ink=(30, 30, 30), paperc=(235, 240, 245)):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    sm = cv2.resize(g, (W // cell, H // cell), interpolation=cv2.INTER_AREA)
    out = np.empty((H, W, 3), np.uint8)
    out[:] = paperc
    for j in range(sm.shape[0]):
        for i in range(sm.shape[1]):
            r = (1 - sm[j, i] / 255) * cell * 0.72
            if r > 0.6:
                cv2.circle(out, (i * cell + cell // 2, j * cell + cell // 2), int(r + 0.5), ink, -1, cv2.LINE_AA)
    return out


# Arapça: Amiri (Kur'an/hat için doğru harf ve hareke biçimleri); yoksa FreeSerif
_AR = __import__("os").path.join(__import__("os").path.dirname(__file__), "..", "fontlar", "Amiri-Regular.ttf")
if not __import__("os").path.exists(_AR):
    _AR = "/usr/share/fonts/truetype/freefont/FreeSerif.ttf"


_IRI = {}  # id(görüntü) -> (görüntü, aynı yazının büyük çizimi): OLCEK > 1 iken harfler bulanıklaşmasın


def arabic_rgba(s, size, color=(214, 178, 90), font=_AR):
    """Arapça metni raqm ile bağlı harflerle RGBA döndürür."""
    im = _arabic(s, size, color, font)
    if _mk.OLCEK > 1:
        _IRI[id(im)] = (im, _arabic(s, size * 2, color, font))
    return im


def _arabic(s, size, color, font):
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(font, size, layout_engine=ImageFont.Layout.RAQM)
    bb = f.getbbox(s, direction="rtl")
    im = Image.new("RGBA", (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - bb[0], 10 - bb[1]), s, font=f, fill=tuple(color) + (255,), direction="rtl")
    a = np.array(im).astype(np.float32)
    al = a[:, :, 3:4] / 255
    bgra = np.dstack([a[:, :, 2:3] * al, a[:, :, 1:2] * al, a[:, :, 0:1] * al, a[:, :, 3:4]]).astype(np.uint8)
    return np.ascontiguousarray(bgra)


def paste(c, bgra, x, y, a=1.0):
    h, w = bgra.shape[:2]
    if id(bgra) in _IRI:
        b2 = _IRI[id(bgra)][1]
        bh, bw = b2.shape[:2]
        c.save(); c.translate(x, y); c.scale(0.5, 0.5)
        c.set_source_surface(cairo.ImageSurface.create_for_data(memoryview(b2.reshape(-1)), cairo.FORMAT_ARGB32, bw, bh), -bw / 2, -bh / 2)
        c.paint_with_alpha(a); c.restore()
        return
    s = cairo.ImageSurface.create_for_data(memoryview(bgra.reshape(-1)), cairo.FORMAT_ARGB32, w, h)
    c.set_source_surface(s, x - w / 2, y - h / 2)
    c.paint_with_alpha(a)


def head(c, x, y, r, skin="#f2d3b0", ink="#2a2220", eye=0.0, look=0.0, mouth=0, brow=0.0, lw=5):
    """Yuvarlak çizgi film kafası. mouth: 0 düz, 1 gülümse, 2 açık, -1 üzgün."""
    circ(c, x, y, r, skin)
    circ(c, x, y, r)
    col(c, ink)
    c.set_line_width(lw)
    c.stroke()
    for s in (-1, 1):
        ex, ey = x + s * r * 0.34 + look * r * 0.12, y - r * 0.08
        if eye > 0.85:
            line(c, [(ex - r * 0.1, ey), (ex + r * 0.1, ey)], ink, lw)
        else:
            ell(c, ex, ey, r * 0.075, r * 0.11 * (1 - eye), ink)
        line(c, [(ex - r * 0.13, ey - r * 0.24 - s * brow * r * 0.08), (ex + r * 0.13, ey - r * 0.24 + s * brow * r * 0.08)], ink, lw * 0.8)
    my = y + r * 0.38
    if mouth == 1:
        c.new_path()
        c.arc(x, my - r * 0.12, r * 0.22, 0.2 * PI, 0.8 * PI)
        col(c, ink)
        c.set_line_width(lw)
        c.stroke()
    elif mouth == 2:
        ell(c, x, my, r * 0.13, r * 0.11, ink)
    elif mouth == -1:
        c.new_path()
        c.arc(x, my + r * 0.12, r * 0.2, 1.2 * PI, 1.8 * PI)
        col(c, ink)
        c.set_line_width(lw)
        c.stroke()
    else:
        line(c, [(x - r * 0.14, my), (x + r * 0.14, my)], ink, lw)


def blink(t, seed=0):
    p = (t + seed * 1.37) % 3.1
    return 1.0 if p < 0.12 else 0.0
