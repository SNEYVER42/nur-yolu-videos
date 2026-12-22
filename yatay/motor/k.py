"""Ortak 2D çizim yardımcıları (cairo). Tasarım alanı 1920x1080, 30 fps; film.py çıktıyı 2560x1440'a büyütür."""
import math, random
import numpy as np, cv2
import cairocffi as cairo

W, H, FPS, DUR = 1920, 1080, 30, 10.0
OLCEK = 1.0  # plan.json "olcek": 4/3 → tasarım 1920x1080 kalır, çizim doğrudan 2560x1440 yapılır
PI = math.pi


def hx(h, a=1.0):
    h = h.lstrip("#")
    return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)


def col(c, h, a=1.0):
    c.set_source_rgba(*hx(h, a))


def cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = cl(x)
    return x * x * (3 - 2 * x)


def seg(t, a, b):
    """t'nin [a,b] aralığındaki 0..1 ilerlemesi (yumuşak)."""
    return ease((t - a) / (b - a)) if b > a else float(t >= a)


def lerp(a, b, u):
    return a + (b - a) * u


def new():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, round(W * OLCEK), round(H * OLCEK))
    c = cairo.Context(s)
    c.scale(OLCEK, OLCEK)
    return s, c


def to_bgr(s):
    s.flush()
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data())
    return a[:, :, :3].copy()


def surf_from_bgr(img):
    """BGR uint8 -> opak cairo yüzeyi (arka plan dokuları için)."""
    a = np.zeros((img.shape[0], img.shape[1], 4), np.uint8)
    a[:, :, :3] = img
    a[:, :, 3] = 255
    s = cairo.ImageSurface.create_for_data(memoryview(a.reshape(-1)), cairo.FORMAT_ARGB32, img.shape[1], img.shape[0])
    s._keep = a
    return s


def paint_img(c, img, alpha=1.0):
    s = surf_from_bgr(img)
    c.save()
    c.scale(W / img.shape[1], H / img.shape[0])  # doku hangi boyda olursa olsun kareyi doldurur
    c.set_source_surface(s, 0, 0)
    c.paint_with_alpha(alpha)
    c.restore()


def noise(seed, scale, w=W, h=H):
    """0..1 yumuşak gürültü (çok ölçekli)."""
    r = np.random.default_rng(0)  # sabit doku: her karede değişen grain titreme yapıyordu (B1 geri bildirimi)
    out = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    for sc in scale:
        n = r.random((max(2, h // sc), max(2, w // sc))).astype(np.float32)
        out += cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC) * amp
        tot += amp
        amp *= 0.55
    out /= tot
    return (out - out.min()) / (out.max() - out.min() + 1e-6)


def paper(base, seed=1, var=0.10, burn=0.0, fiber=0.05):
    """Kâğıt/parşömen dokusu (BGR). burn>0 ise kenarlar yanık."""
    n = noise(seed, [400, 120, 30, 6])
    f = noise(seed + 7, [3, 1])
    r, g, b, _ = hx(base)
    img = np.zeros((H, W, 3), np.float32)
    shade = 1 - var / 2 + var * n - fiber * (f - 0.5)
    for i, ch in enumerate((b, g, r)):
        img[:, :, i] = ch * 255 * shade
    if burn > 0:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.minimum(np.minimum(xx, W - xx) / W, np.minimum(yy, H - yy) / H)
        d = d + (noise(seed + 3, [60, 15]) - 0.5) * 0.06
        k = np.clip(1 - (d - 0.005) / 0.06, 0, 1) ** 1.6 * burn
        img *= (1 - 0.85 * k)[:, :, None]
    return np.clip(img, 0, 255).astype(np.uint8)


def grain(img, amt=10, seed=0):
    r = np.random.default_rng(seed)
    h, w = img.shape[:2]
    g = r.integers(-amt, amt + 1, (h // 2, w // 2), dtype=np.int16)
    g = cv2.resize(g, (w, h), interpolation=cv2.INTER_NEAREST)
    return np.clip(img.astype(np.int16) + g[:, :, None], 0, 255).astype(np.uint8)


def glow(img, k=0.8, r=25):
    """Parlak yerlere ışıma (çeyrek boyutta bulanıklaştırıp ekler)."""
    sm = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), r / 4)
    sm = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR)
    return cv2.addWeighted(img, 1.0, sm, k, 0)


_VIG = {}


def vignette(img, k=0.35):
    h, w = img.shape[:2]
    if (k, w) not in _VIG:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2
        _VIG[k, w] = (1 - k * np.clip(d, 0, 1.5) / 1.5)[:, :, None]
    return (img * _VIG[k, w]).astype(np.uint8)


# ---------------- şekiller ----------------
from collections import namedtuple
_TE = namedtuple("TE", "x_bearing y_bearing width height x_advance y_advance")


def tx(c, s):
    return _TE(*c.text_extents(s))


def text(c, s, x, y, size, h, family="Crimson Text", bold=True, a=1.0, align="c", italic=False, stroke=None, sw=0):
    c.select_font_face(family, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = tx(c, s)
    dx = {"c": -e.width / 2 - e.x_bearing, "l": -e.x_bearing, "r": -e.width - e.x_bearing}[align]
    c.new_path()
    c.move_to(x + dx, y)
    c.text_path(s)
    if stroke:
        col(c, stroke, a)
        c.set_line_width(sw)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke_preserve()
    col(c, h, a)
    c.fill()
    return e.x_advance


def words_in(c, line, x, y, size, h, t, t0, per=0.22, family="Crimson Text", **kw):
    """Kelime kelime belirerek yazı (ortalı)."""
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    total = tx(c, line).x_advance
    sp = tx(c, "a a").x_advance - tx(c, "aa").x_advance
    cx = x - total / 2
    for i, w in enumerate(line.split(" ")):
        a = seg(t, t0 + i * per, t0 + i * per + 0.45)
        c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(size)
        adv = tx(c, w).x_advance
        if a > 0:
            text(c, w, cx, y + (1 - a) * 12, size, h, family=family, a=a, align="l", **kw)
        cx += adv + sp


def poly(c, pts, close=True):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    if close:
        c.close_path()


def smooth_path_cont(c, pts):
    P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = P[i], P[i + 1], P[i + 2], P[i + 3]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        c.curve_to(*c1, *c2, *p2)


def ridge(x0, x1, base, amp, seed, n=8):
    r = random.Random(seed)
    return [(lerp(x0, x1, i / n), base - amp * (0.35 + 0.65 * r.random())) for i in range(n + 1)]


def hills(c, x0, x1, base, amp, seed, h=None, n=8, bottom=H + 10, a=1.0):
    pts = ridge(x0, x1, base, amp, seed, n)
    c.new_path()
    c.move_to(x0, bottom)
    c.line_to(*pts[0])
    smooth_path_cont(c, pts)
    c.line_to(x1, bottom)
    c.close_path()
    if h:
        col(c, h, a)
        c.fill()


def mountain_path(c, x, base, w, h, seed=0, jag=0.12, n=7):
    r = random.Random(seed)
    pts = [(x - w / 2, base)]
    for i in range(1, n):
        u = i / n
        peak = 1 - abs(u - 0.5) * 2
        pts.append((x - w / 2 + w * u, base - h * (peak * (1 - jag) + jag * r.random() * peak)))
    pts.append((x + w / 2, base))
    poly(c, pts)


def house(c, x, y, w, h, wall, dark="#5a3a22", door=True, win=True, trim=None, a=1.0):
    """Düz damlı kerpiç ev (ön görünüş). (x: orta, y: zemin)"""
    c.rectangle(x - w / 2, y - h, w, h)
    col(c, wall, a)
    c.fill()
    if trim:
        c.rectangle(x - w / 2 - 4, y - h - 8, w + 8, 10)
        col(c, trim, a)
        c.fill()
    if door:
        dw = w * 0.22
        c.rectangle(x - dw / 2, y - h * 0.45, dw, h * 0.45)
        col(c, dark, a)
        c.fill()
    if win:
        c.rectangle(x - w * 0.36, y - h * 0.78, w * 0.14, h * 0.16)
        c.rectangle(x + w * 0.22, y - h * 0.78, w * 0.14, h * 0.16)
        col(c, dark, a)
        c.fill()


def kaaba(c, x, y, s, body="#1e1b19", gold="#d6a536", side=None):
    """Kâbe (hafif açılı küp). (x: orta, y: zemin)"""
    w, h, d = 150 * s, 160 * s, 60 * s
    poly(c, [(x - w / 2, y), (x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y)])
    col(c, body)
    c.fill()
    poly(c, [(x + w / 2, y), (x + w / 2, y - h), (x + w / 2 + d, y - h - d * 0.35), (x + w / 2 + d, y - d * 0.35)])
    col(c, side or body)
    c.fill()
    poly(c, [(x - w / 2, y - h * 0.68), (x + w / 2, y - h * 0.68), (x + w / 2 + d, y - h * 0.68 - d * 0.35),
             (x + w / 2 + d, y - h * 0.6 - d * 0.35), (x + w / 2, y - h * 0.6), (x - w / 2, y - h * 0.6)])
    col(c, gold)
    c.fill()
    c.rectangle(x + w * 0.12, y - h * 0.5, w * 0.2, h * 0.36)
    col(c, gold)
    c.fill()


def palm(c, x, y, s, trunk, leaf, sway=0.0, lean=0.15, a=1.0):
    top = (x + lean * 200 * s + sway * 10 * s, y - 230 * s)
    c.new_path()
    c.move_to(x - 9 * s, y)
    c.curve_to(x, y - 90 * s, top[0] - 20 * s, top[1] + 60 * s, top[0] - 5 * s, top[1])
    c.line_to(top[0] + 5 * s, top[1])
    c.curve_to(top[0] - 8 * s, top[1] + 60 * s, x + 14 * s, y - 90 * s, x + 9 * s, y)
    c.close_path()
    col(c, trunk, a)
    c.fill()
    for i in range(8):
        ang = -PI / 2 + (i - 3.5) * 0.42 + sway * 0.06 * math.sin(i)
        L = (95 + 15 * (i % 2)) * s
        ex, ey = top[0] + math.cos(ang) * L, top[1] + math.sin(ang) * L * 0.6 + abs(i - 3.5) * 12 * s
        mx, my = top[0] + math.cos(ang) * L * 0.5, top[1] + math.sin(ang) * L * 0.5 - 22 * s
        c.move_to(*top)
        c.curve_to(mx, my - 8 * s, ex, ey - 10 * s, ex, ey)
        c.curve_to(ex, ey + 6 * s, mx, my + 16 * s, top[0], top[1] + 4 * s)
        col(c, leaf, a)
        c.fill()


def dome_mosque(c, x, y, s, wall, dome=None, mina=True, arch="#000000", a=1.0):
    dome = dome or wall
    w, h = 260 * s, 120 * s
    c.rectangle(x - w / 2, y - h, w, h)
    col(c, wall, a)
    c.fill()
    c.save()
    c.translate(x, y - h)
    c.scale(1, 0.95)
    c.arc(0, 0, 95 * s, PI, 2 * PI)
    c.restore()
    c.close_path()
    col(c, dome, a)
    c.fill()
    c.rectangle(x - 3 * s, y - h - 112 * s, 6 * s, 22 * s)
    col(c, dome, a)
    c.fill()
    if mina:
        mx = x + w / 2 + 40 * s
        c.rectangle(mx - 14 * s, y - 330 * s, 28 * s, 330 * s)
        col(c, wall, a)
        c.fill()
        poly(c, [(mx - 18 * s, y - 330 * s), (mx + 18 * s, y - 330 * s), (mx, y - 400 * s)])
        col(c, dome, a)
        c.fill()
        c.rectangle(mx - 22 * s, y - 250 * s, 44 * s, 10 * s)
        col(c, dome, a)
        c.fill()
    for i in range(3):
        ax = x - w / 2 + w * (0.22 + 0.28 * i)
        c.move_to(ax - 16 * s, y)
        c.line_to(ax - 16 * s, y - 50 * s)
        c.arc(ax, y - 50 * s, 16 * s, PI, 2 * PI)
        c.line_to(ax + 16 * s, y)
        c.close_path()
        col(c, arch, 0.28 * a)
        c.fill()


def camel(c, x, y, s, body, flip=False, step=0.0, a=1.0):
    """Deve silueti (yandan, başı sağda). (x: orta, y: zemin)"""
    c.save()
    c.translate(x, y)
    if flip:
        c.scale(-1, 1)
    c.scale(s, s)
    c.push_group()
    col(c, body)
    for i, lx in enumerate((-55, -35, 35, 55)):
        sw = math.sin(step + (0 if i in (0, 2) else PI)) * 10
        poly(c, [(lx - 6, -105), (lx + sw - 5, 0), (lx + sw + 5, 0), (lx + 6, -105)])
        c.fill()
    c.save()
    c.translate(0, -125)
    c.scale(1, 0.5)
    c.arc(0, 0, 80, 0, 2 * PI)
    c.restore()
    c.fill()
    c.save()
    c.translate(-5, -160)
    c.scale(1, 0.75)
    c.arc(0, 0, 42, PI, 2 * PI)
    c.restore()
    c.close_path()
    c.fill()
    c.move_to(60, -140)
    c.curve_to(95, -150, 95, -200, 108, -225)
    c.line_to(128, -222)
    c.curve_to(112, -190, 110, -140, 75, -110)
    c.close_path()
    c.fill()
    c.save()
    c.translate(122, -228)
    c.scale(1.4, 0.8)
    c.arc(0, 0, 16, 0, 2 * PI)
    c.restore()
    c.fill()
    c.move_to(-78, -128)
    c.curve_to(-95, -110, -92, -80, -98, -70)
    c.set_line_width(6)
    c.stroke()
    c.pop_group_to_source()
    c.paint_with_alpha(a)
    c.restore()


def nur_head(c, x, y, r, a=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 0.97, a)
    g.add_color_stop_rgba(0.34, 1, 0.97, 0.82, a)
    g.add_color_stop_rgba(0.45, 1, 0.9, 0.6, 0.75 * a)
    g.add_color_stop_rgba(1, 1, 0.82, 0.4, 0)
    c.set_source(g)
    c.arc(x, y, r, 0, 2 * PI)
    c.fill()


def figure(c, x, y, s, robe, turban="#f4efe2", skin="#d9a77a", nur=False, step=None, beard=None,
           arm=0.0, outline=None, flip=False, sash=None, alpha=1.0, mono=None):
    """Cübbeli, sarıklı figür (profil, sağa bakar). Yüz detayı yok.
    nur=True: yüzün yerine parlayan ışık. mono: tek renk siluet."""
    if mono:
        robe = turban = skin = mono
        beard = sash = None
    c.save()
    c.translate(x, y)
    if flip:
        c.scale(-1, 1)
    c.scale(s, s)
    c.push_group()
    if step is not None:
        for i, ph in enumerate((step, step + PI)):
            c.save()
            c.translate(math.sin(ph) * 14 - 4 + i * 8, -6)
            c.scale(1.6, 0.6)
            c.arc(0, 0, 9, 0, 2 * PI)
            c.restore()
            col(c, mono or "#2b1d14")
            c.fill()
    sw = math.sin(step) * 4 if step is not None else 0
    c.new_path()
    c.move_to(-24, -165)
    c.curve_to(-34, -110, -40 - sw, -40, -42 - sw, -6)
    c.line_to(42 + sw, -6)
    c.curve_to(40 + sw, -40, 34, -110, 24, -165)
    c.curve_to(12, -175, -12, -175, -24, -165)
    col(c, robe)
    c.fill_preserve()
    if outline:
        col(c, outline)
        c.set_line_width(3)
        c.stroke()
    c.new_path()
    if sash:
        c.rectangle(-31, -95, 62, 10)
        col(c, sash)
        c.fill()
    ax, ay = 14 + arm * 30, -140
    c.move_to(10, -158)
    c.curve_to(26, -140, ax + 6, ay + 40 - arm * 60, ax + 20, ay + 70 - arm * 90)
    c.set_line_width(13)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    col(c, robe)
    c.stroke_preserve()
    if not mono:
        col(c, "#000000", 0.12)
    c.stroke()
    hx_, hy = 2, -192
    if nur:
        nur_head(c, hx_, hy, 72)
    else:
        c.arc(hx_, hy, 25, 0, 2 * PI)
        col(c, skin)
        c.fill_preserve()
        if outline:
            col(c, outline)
            c.set_line_width(3)
            c.stroke()
        c.new_path()
        poly(c, [(24, -196), (33, -189), (24, -184)])
        col(c, skin)
        c.fill()
        if beard:
            c.move_to(-4, -186)
            c.curve_to(-2, -160, 22, -160, 26, -182)
            c.close_path()
            col(c, beard)
            c.fill()
    c.save()
    c.translate(hx_, hy - 18)
    c.scale(1.25, 0.62)
    c.arc(0, 0, 27, 0, 2 * PI)
    c.restore()
    col(c, turban)
    c.fill_preserve()
    if outline:
        col(c, outline)
        c.set_line_width(3)
        c.stroke()
    c.new_path()
    c.save()
    c.translate(hx_, hy - 28)
    c.scale(1, 0.8)
    c.arc(0, 0, 16, PI, 2 * PI)
    c.restore()
    col(c, turban)
    c.fill()
    c.pop_group_to_source()
    c.paint_with_alpha(alpha)
    c.restore()


def crescent(c, x, y, r, h, a=1.0, off=0.35):
    c.save()
    c.new_path()
    c.rectangle(0, 0, W, H)
    c.arc(x + r * off, y - r * off * 0.4, r * 0.86, 0, 2 * PI)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.clip()
    c.new_path()
    c.arc(x, y, r, 0, 2 * PI)
    col(c, h, a)
    c.fill()
    c.restore()


def star4(c, x, y, r, h, a=1.0):
    poly(c, [(x, y - r), (x + r * 0.25, y - r * 0.25), (x + r, y), (x + r * 0.25, y + r * 0.25),
             (x, y + r), (x - r * 0.25, y + r * 0.25), (x - r, y), (x - r * 0.25, y - r * 0.25)])
    col(c, h, a)
    c.fill()


def stars(c, t, n, seed, h="#ffffff", ymax=0.55, rmax=3.0):
    r = random.Random(seed)
    for i in range(n):
        x, y, rr, sp = r.random() * W, r.random() * H * ymax, r.random() * rmax + 0.6, 1 + r.random() * 2
        c.arc(x, y, rr, 0, 2 * PI)
        col(c, h, 0.55 + 0.45 * math.sin(t * sp + i))
        c.fill()


def rgrad(c, x, y, r, inner, outer=None, a0=1.0, a1=0.0):
    outer = outer or inner
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *hx(inner)[:3], a0)
    g.add_color_stop_rgba(1, *hx(outer)[:3], a1)
    c.set_source(g)
    c.arc(x, y, r, 0, 2 * PI)
    c.fill()


def lgrad(c, stops, x0=0, y0=0, x1=0, y1=H, rect=(0, 0, W, H)):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, h in stops:
        g.add_color_stop_rgba(o, *hx(h))
    c.set_source(g)
    c.rectangle(*rect)
    c.fill()


def partial_stroke(c, pts, u):
    """Nokta listesini u (0..1) oranında çiz (çizim efekti)."""
    if u <= 0 or len(pts) < 2:
        return
    L = [0.0]
    for i in range(1, len(pts)):
        L.append(L[-1] + math.dist(pts[i - 1], pts[i]))
    tgt = L[-1] * cl(u)
    c.move_to(*pts[0])
    for i in range(1, len(pts)):
        if L[i] <= tgt:
            c.line_to(*pts[i])
        else:
            f = (tgt - L[i - 1]) / max(1e-6, L[i] - L[i - 1])
            c.line_to(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f))
            break


def flatten(fn):
    """Bir cairo yol fonksiyonunu nokta listelerine çevirir (çizim efekti için)."""
    s = cairo.ImageSurface(cairo.FORMAT_A8, 4, 4)
    c = cairo.Context(s)
    fn(c)
    out, cur = [], []
    for kind, pts in c.copy_path_flat():
        if kind == cairo.PATH_MOVE_TO:
            if len(cur) > 1:
                out.append(cur)
            cur = [tuple(pts)]
        elif kind == cairo.PATH_LINE_TO:
            cur.append(tuple(pts))
        elif kind == cairo.PATH_CLOSE_PATH and cur:
            cur.append(cur[0])
            out.append(cur)
            cur = []
    if len(cur) > 1:
        out.append(cur)
    return out


def draw_on(c, paths, u, stagger=0.6):
    """Birden çok yolu sırayla çiz. u: 0..1 toplam ilerleme."""
    n = len(paths)
    for i, p in enumerate(paths):
        a = i / n * stagger
        partial_stroke(c, p, (u - a) / (1 - stagger + 1e-6) if u > a else 0)
