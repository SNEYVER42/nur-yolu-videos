"""Stil 8-14."""
from k import *


def delaunay(pts, rect=(0, 0, W, H)):
    sd = cv2.Subdiv2D(rect)
    for p in pts:
        sd.insert((float(p[0]), float(p[1])))
    out = []
    for a, b, c_, d, e, f in sd.getTriangleList():
        tri = [(a, b), (c_, d), (e, f)]
        if all(rect[0] <= x < rect[2] and rect[1] <= y < rect[3] for x, y in tri):
            out.append(tri)
    return out


def jitter_grid(step, seed, rect=(0, 0, W, H)):
    r = random.Random(seed)
    pts = []
    x0, y0, x1, y1 = rect
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            edge = x == x0 or y == y0 or x + step > x1 or y + step > y1
            jx = 0 if edge else r.uniform(-0.4, 0.4) * step
            jy = 0 if edge else r.uniform(-0.4, 0.4) * step
            pts.append((min(x1 - 0.5, x + jx), min(y1 - 0.5, y + jy)))
            x += step
        y += step
    return pts


# 8 ─ Minyatür (düz perspektif, altın gök, tezhip çerçeve) ─────────────────
def rock(c, x, y, s, h1, h2, seed):
    r = random.Random(seed)
    for k_ in range(6):
        cx, cy, rr = x + r.uniform(-60, 60) * s, y - k_ * 38 * s, (70 - k_ * 8) * s
        c.new_path()
        c.save(); c.translate(cx, cy); c.scale(1.2, 0.8); c.arc(0, 0, rr, PI, 2 * PI); c.restore(); c.close_path()
        col(c, h1 if k_ % 2 else h2); c.fill_preserve()
        col(c, "#5a3a22", 0.7); c.set_line_width(2); c.stroke()


def cintemani_cloud(c, x, y, s, h):
    c.new_path()
    c.set_line_width(5 * s); col(c, h)
    c.move_to(x - 80 * s, y)
    c.curve_to(x - 60 * s, y - 40 * s, x - 20 * s, y - 40 * s, x - 10 * s, y - 10 * s)
    c.curve_to(x, y - 50 * s, x + 50 * s, y - 50 * s, x + 50 * s, y - 15 * s)
    c.curve_to(x + 70 * s, y - 35 * s, x + 100 * s, y - 20 * s, x + 90 * s, y)
    c.stroke()
    c.move_to(x - 10 * s, y - 10 * s); c.curve_to(x - 2 * s, y + 6 * s, x + 22 * s, y + 4 * s, x + 20 * s, y - 14 * s); c.stroke()


def s8_setup():
    return {"gold": paper("#e2b85a", seed=81, var=0.25, fiber=0.12), "frame": paper("#efe4c8", seed=82, var=0.08)}


def s8_draw(c, t, st):
    paint_img(c, st["frame"])
    B = 70
    c.save()
    c.rectangle(B, B, W - 2 * B, H - 2 * B); c.clip()
    paint_img(c, st["gold"])
    for i, (x, y) in enumerate(((300, 180), (900, 130), (1500, 200))):
        cintemani_cloud(c, (x + t * 18 * (1 + i * 0.3)) % (W + 200) - 100, y, 1.1, "#f6e2a8")
    c.new_path()
    c.move_to(B, 430); c.curve_to(600, 380, 1300, 470, W - B, 410); c.line_to(W - B, H); c.line_to(B, H); c.close_path()
    col(c, "#7f9a52"); c.fill()
    r = random.Random(4)
    for _ in range(160):
        x, y = r.uniform(B, W - B), r.uniform(470, H - B)
        c.arc(x, y, 4, 0, 2 * PI); col(c, r.choice(["#f2e6c8", "#d9504a", "#f4c24a"]), 0.9); c.fill()
    rock(c, 300, 520, 1.2, "#d99a8a", "#b8705e", 1)
    rock(c, 1650, 500, 1.3, "#c7a6d8", "#9a78b0", 2)
    c.new_path()
    c.move_to(B, 980)
    for i in range(30):
        c.line_to(B + i * 62, 960 + 18 * math.sin(i * 0.8 + t * 2))
    c.line_to(W - B, 1040); c.line_to(B, 1040); c.close_path()
    col(c, "#9fb8c8"); c.fill()
    c.set_line_width(2); col(c, "#e8f0f4")
    for i in range(12):
        x = B + ((i * 150 + t * 60) % (W - 2 * B))
        c.move_to(x, 990); c.curve_to(x + 15, 980, x + 30, 1000, x + 45, 990); c.stroke()
    poly(c, [(1180, 700), (1320, 520), (1460, 700)]); col(c, "#b8332e"); c.fill()
    poly(c, [(1300, 700), (1320, 560), (1340, 700)]); col(c, "#1f3f7a"); c.fill()
    c.rectangle(842, 420, 18, 260); col(c, "#5a3a22"); c.fill()
    for k_ in range(9):
        c.arc(850 + 70 * math.cos(k_), 400 + 45 * math.sin(k_ * 1.7), 62, 0, 2 * PI); col(c, "#3e6b3a"); c.fill()
    r = random.Random(8)
    for i in range(26):
        x0, y0 = 760 + r.random() * 180, 340 + r.random() * 120
        falling = i % 3 == 0
        y = y0 + ((t * 25 + i * 13) % 300) if falling else y0
        c.arc(x0 + (math.sin(t + i) * 6 if falling else 0), y, 6, 0, 2 * PI); col(c, "#f4b8c8"); c.fill()
    figure(c, 880, 790, 1.3, "#f6f1e4", turban="#fbf8f0", nur=True, arm=0.25 + 0.15 * math.sin(t * 1.2), outline="#5a3a22")
    for i, (x, rob, tur) in enumerate(((560, "#2f6b8a", "#f1ead8"), (660, "#b8332e", "#efe0b8"), (1080, "#3c6e3c", "#f1ead8"),
                                       (1180, "#7a3a6e", "#efe0b8"), (470, "#c08a2e", "#f1ead8"))):
        figure(c, 880 + (x - 880) * 1.35, 840 + (i % 2) * 40 + math.sin(t * 1.5 + i) * 2, 1.05, rob, turban=tur, skin="#e0b48a", beard="#3a2a1e",
               flip=x > 880, outline="#3a2414", sash="#e2b85a")
    for i in range(2):
        bx = (t * 110 + i * 500) % (W + 200) - 100
        by = 260 + i * 60
        fl = math.sin(t * 10 + i) * 10
        c.move_to(bx - 16, by - fl); c.line_to(bx, by); c.line_to(bx + 16, by - fl); col(c, "#3a2414"); c.set_line_width(3); c.stroke()
    c.restore()
    c.new_path()
    c.rectangle(B - 26, B - 26, W - 2 * B + 52, H - 2 * B + 52); c.set_line_width(30); col(c, "#1f3f7a"); c.stroke()
    c.rectangle(B - 4, B - 4, W - 2 * B + 8, H - 2 * B + 8); c.set_line_width(6); col(c, "#c9962e"); c.stroke()
    c.rectangle(B - 48, B - 48, W - 2 * B + 96, H - 2 * B + 96); c.set_line_width(3); col(c, "#c9962e"); c.stroke()
    for i in range(0, W, 48):
        for y in (B - 26, H - B + 26):
            c.arc(i + 24, y, 7, 0, 2 * PI); col(c, "#e8c060"); c.fill()
    for i in range(0, H, 48):
        for x in (B - 26, W - B + 26):
            c.arc(x, i + 24, 7, 0, 2 * PI); col(c, "#e8c060"); c.fill()


# 9 ─ Karagöz perdesi (gölge oyunu) ─────────────────────────────────────────
def puppet_person(c, x, y, s, robe, hat, t, ph, flip=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    c.rotate(0.06 * math.sin(t * 3 + ph))
    c.set_line_width(3)
    c.new_path()
    c.move_to(-35, 0); c.line_to(-28, -150); c.line_to(28, -150); c.line_to(42, 0); c.close_path()
    col(c, robe, 0.82); c.fill_preserve(); col(c, "#2a1608"); c.stroke()
    for k_ in range(6):
        c.arc(-20 + k_ * 9, -110 + (k_ % 2) * 30, 3, 0, 2 * PI); col(c, "#2a1608", 0.6); c.fill()
    c.save(); c.translate(26, -130); c.rotate(-0.5 + 0.45 * math.sin(t * 4 + ph))
    c.rectangle(0, -8, 70, 16); col(c, robe, 0.82); c.fill_preserve(); col(c, "#2a1608"); c.stroke(); c.restore()
    c.arc(4, -178, 26, 0, 2 * PI); col(c, "#e8b888", 0.85); c.fill_preserve(); col(c, "#2a1608"); c.stroke()
    c.arc(14, -184, 5, 0, 2 * PI); col(c, "#2a1608"); c.fill()
    c.move_to(-12, -165); c.curve_to(0, -140, 26, -150, 28, -168); c.close_path(); col(c, "#2a1608", 0.9); c.fill()
    c.save(); c.translate(2, -205); c.scale(1.3, 0.8); c.arc(0, 0, 26, 0, 2 * PI); c.restore()
    col(c, hat, 0.85); c.fill_preserve(); col(c, "#2a1608"); c.stroke()
    c.restore()
    c.move_to(x - 5 * s, y - 60 * s); c.line_to(x + 30 * s + 15 * math.sin(t + ph), H + 20)
    col(c, "#3a2410", 0.55); c.set_line_width(5); c.stroke()


def s9_setup():
    return {"n": noise(91, [60, 15])}


def s9_draw(c, t, st):
    fl = 0.95 + 0.05 * math.sin(t * 11) * math.sin(t * 4.3)
    lgrad(c, [(0, "#2a160a"), (1, "#2a160a")])
    rgrad(c, 960, 560, 1050, "#fff3cf", "#b57a3a", a0=fl, a1=1.0)
    c.rectangle(0, 0, W, 70); col(c, "#4a2a14"); c.fill()
    for i in range(0, W, 80):
        c.arc(i + 40, 70, 40, 0, PI); col(c, "#4a2a14"); c.fill()
        c.arc(i + 40, 92, 10, 0, 2 * PI); col(c, "#c9962e"); c.fill()
    c.rectangle(0, H - 50, W, 50); col(c, "#4a2a14"); c.fill()
    c.save(); c.translate(0, 8 * math.sin(t * 0.7))
    house(c, 1560, 960, 300, 260, "#d98a3a", dark="#5a2a10", trim="#7a3a14", a=0.85)
    c.restore()
    palm(c, 300, 980, 1.6, "#6b3a1a", "#3e8a4a", sway=math.sin(t * 1.4), a=0.8)
    cx = lerp(-200, W + 200, t / DUR)
    hop = abs(math.sin(t * 3.2)) * 25
    camel(c, cx, 1000 - hop, 0.9, "#b8742e", step=t * 6, a=0.85)
    c.move_to(cx, 1000 - hop - 120); c.line_to(cx - 40, H + 20); col(c, "#3a2410", 0.55); c.set_line_width(5); c.stroke()
    ga = seg(t, 0, 4.5)
    still_ = 1 - seg(t, 4.3, 4.6)
    puppet_person(c, lerp(420, 790, ga), 1000 - abs(math.sin(t * 6)) * 12 * still_, 1.5, "#2f6fb0", "#c8402e", t, 0)
    puppet_person(c, lerp(1500, 1130, ga), 1000 - abs(math.sin(t * 6 + 1)) * 12 * still_, 1.5, "#3c8a3c", "#e8c060", t, 2, flip=True)


def s9_post(img, t, st):
    out = img.astype(np.float32) * (0.92 + 0.12 * st["n"][:, :, None])
    return vignette(np.clip(out, 0, 255).astype(np.uint8), 0.5)


# 10 ─ Kinetik hat tipografisi + girih ──────────────────────────────────────
def girih_cell(c, x, y, r):
    for rot in (0, PI / 4):
        poly(c, [(x + r * math.cos(rot + k_ * PI / 2), y + r * math.sin(rot + k_ * PI / 2)) for k_ in range(4)])


def s10_setup():
    cells = []
    for gy in range(-1, 7):
        for gx in range(-1, 12):
            x, y = gx * 180 + (90 if gy % 2 else 0), gy * 180 + 60
            cells.append((math.dist((x, y), (960, 540)), x, y))
    cells.sort()
    return {"cells": cells}


def s10_draw(c, t, st):
    lgrad(c, [(0, "#0a1430"), (1, "#16264f")])
    rgrad(c, 960, 520, 700, "#2a3f7a", a0=0.6)
    maxd = st["cells"][-1][0]
    c.set_line_width(2)
    for d, x, y in st["cells"]:
        a = seg(t, d / maxd * 3.0, d / maxd * 3.0 + 0.8)
        if a > 0:
            c.new_path(); girih_cell(c, x, y, 78 * a)
            col(c, "#c9a24a", 0.28 * a); c.stroke()
    u = seg(t, 1.2, 2.6)
    sc = 0.8 + 0.2 * ease(u) + 0.02 * t / DUR
    c.save(); c.translate(960, 600); c.scale(sc, sc)
    c.select_font_face("Cardo", 0, 1); c.set_font_size(330)
    e = tx(c, "OKU")
    c.new_path(); c.move_to(-e.width / 2 - e.x_bearing, 0); c.text_path("OKU")
    g = cairo.LinearGradient(0, -260, 0, 40)
    g.add_color_stop_rgba(0, 1, 0.92, 0.6, u); g.add_color_stop_rgba(0.55, 0.85, 0.62, 0.22, u); g.add_color_stop_rgba(1, 0.55, 0.36, 0.1, u)
    c.set_source(g); c.fill_preserve()
    c.save(); c.clip()
    sx = lerp(-700, 700, seg(t, 3.0, 4.6))
    g2 = cairo.LinearGradient(sx - 120, 0, sx + 120, 0)
    g2.add_color_stop_rgba(0, 1, 1, 1, 0); g2.add_color_stop_rgba(0.5, 1, 1, 0.9, 0.85); g2.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g2); c.paint()
    c.restore(); c.restore()
    a = seg(t, 4.6, 5.6)
    text(c, "İLK EMİR", 960, 760, 44, "#e8d4a0", family="Cardo", a=a)
    c.rectangle(960 - 250 * a, 790, 500 * a, 2); col(c, "#c9a24a", a); c.fill()
    text(c, "Hira · 610", 960, 850, 40, "#e8d4a0", family="Cardo", bold=False, italic=True, a=seg(t, 5.4, 6.4))
    r = random.Random(5)
    for i in range(70):
        x0, y0, sp = r.random() * W, r.random() * H, 10 + r.random() * 30
        rr = r.random() * 2.5 + 0.5
        c.arc(x0 + math.sin(t + i) * 10, (y0 - t * sp) % H, rr, 0, 2 * PI); col(c, "#f4d68a", 0.6); c.fill()


def s10_post(img, t, st):
    return glow(img, 0.55, 30)


# 11 ─ Gravür gazete ────────────────────────────────────────────────────────
def hatch(c, path_fn, ang, sp, lw, h, a=1.0, bbox=(0, 0, W, H)):
    c.save(); c.new_path(); path_fn(c); c.clip(); c.new_path()
    c.set_line_width(lw); col(c, h, a)
    x0, y0, x1, y1 = bbox
    L = math.hypot(x1 - x0, y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = math.cos(ang), math.sin(ang)
    k_ = -L
    while k_ < L:
        px, py = cx - dy * k_, cy + dx * k_
        c.move_to(px - dx * L, py - dy * L); c.line_to(px + dx * L, py + dy * L)
        k_ += sp
    c.stroke(); c.restore()


def s11_setup():
    return {"bg": paper("#e8dcc0", seed=111, var=0.14, fiber=0.08)}


def s11_draw(c, t, st):
    INKC, PAP = "#2a1e12", "#e8dcc0"
    paint_img(c, st["bg"])
    text(c, "SİYER GAZETESİ", 960, 120, 92, INKC, family="Gelasio")
    c.rectangle(160, 140, 1600, 4); col(c, INKC); c.fill()
    c.rectangle(160, 150, 1600, 1.5); c.fill()
    text(c, "Sayı 1  ·  Mekke  ·  Hicret'in arifesi", 960, 185, 30, INKC, family="Gelasio", bold=False, italic=True)
    c.rectangle(160, 200, 1600, 1.5); col(c, INKC); c.fill()
    z = 1 + 0.05 * t / DUR
    c.save(); c.rectangle(160, 215, 1600, 820); c.clip()
    c.translate(960, 640); c.scale(z, z); c.translate(-960, -640)
    hatch(c, lambda c: c.rectangle(160, 215, 1600, 330), 0, 16, 1.2, INKC, 0.45)
    c.new_path(); c.arc(1450, 330, 60, 0, 2 * PI); col(c, PAP); c.fill()
    hatch(c, lambda c: hills(c, 100, 1900, 560, 90, 3, n=8), 0.5, 9, 1.4, INKC, 0.8)
    hatch(c, lambda c: c.rectangle(160, 640, 1600, 400), -0.3, 11, 1.2, INKC, 0.5)

    def arch(c, ax, r=70, top=640, inner=False):
        c.move_to(ax - r, 760); c.line_to(ax - r, top); c.arc(ax, top, r, PI, 2 * PI); c.line_to(ax + r, 760); c.close_path()
    for i in range(9):
        ax = 300 + i * 165
        c.new_path(); arch(c, ax); col(c, PAP); c.fill()
        hatch(c, lambda c, ax=ax: arch(c, ax, 50, 650), 1.2, 7, 1.3, INKC, 0.9)
        c.new_path(); arch(c, ax); col(c, INKC); c.set_line_width(2.5); c.stroke()
    kb = lambda c: c.rectangle(860, 560, 220, 260)
    side = lambda c: poly(c, [(1080, 560), (1150, 535), (1150, 795), (1080, 820)])
    c.new_path(); kb(c); col(c, PAP); c.fill()
    c.new_path(); side(c); col(c, PAP); c.fill()
    hatch(c, kb, 0.78, 5, 1.6, INKC); hatch(c, kb, -0.78, 5, 1.6, INKC)
    hatch(c, side, 0.78, 7, 1.6, INKC); hatch(c, side, -0.78, 9, 1.4, INKC)
    c.new_path(); c.rectangle(860, 640, 220, 18); col(c, PAP); c.fill()
    c.new_path(); kb(c); col(c, INKC); c.set_line_width(3); c.stroke()
    r = random.Random(11)
    for i in range(260):
        ang = r.random() * 2 * PI + t * 0.15 * (1 if i % 2 else 0.8)
        rr = 170 + r.random() * 330
        x, y = 970 + math.cos(ang) * rr, 850 + math.sin(ang) * rr * 0.22
        c.new_path(); c.move_to(x, y); c.line_to(x, y - 16); col(c, INKC); c.set_line_width(3); c.stroke()
        c.arc(x, y - 20, 4, 0, 2 * PI); c.fill()
    c.restore()
    c.new_path(); c.rectangle(160, 215, 1600, 820); col(c, INKC); c.set_line_width(3); c.stroke()


def s11_post(img, t, st):
    r = random.Random(int(t * 12))
    out = img.astype(np.int16) + int(6 * math.sin(t * 23))
    for _ in range(r.randint(0, 3)):
        x = r.randint(0, W - 3)
        out[:, x:x + 2] -= 40
    return grain(np.clip(out, 0, 255).astype(np.uint8), 7, int(t * 30))


# 12 ─ Sulu boya ────────────────────────────────────────────────────────────
def _mask(fn):
    s = cairo.ImageSurface(cairo.FORMAT_A8, W, H)
    c = cairo.Context(s)
    c.set_source_rgba(0, 0, 0, 1)
    fn(c)
    c.fill()
    s.flush()
    stride = s.get_stride()
    return np.ndarray((H, stride), np.uint8, s.get_data())[:, :W].astype(np.float32) / 255


def s12_setup():
    base = paper("#f7f1e3", seed=121, var=0.07, fiber=0.1).astype(np.float32) / 255
    defs = [
        (lambda c: c.rectangle(0, 0, W, 700), "#f2b8a0", 0.0, 2.0, 0.55),
        (lambda c: c.arc(1350, 380, 120, 0, 2 * PI), "#f6c35a", 0.6, 2.6, 0.85),
        (lambda c: hills(c, -50, W + 50, 690, 110, 4, n=7), "#c9a3c8", 1.2, 3.6, 0.55),
        (lambda c: hills(c, -50, W + 50, 820, 80, 9, n=7), "#d9a86a", 2.0, 4.6, 0.65),
        (lambda c: dome_mosque(c, 820, 830, 1.5, "#000000", mina=True), "#7aa0b8", 3.4, 6.2, 0.8),
        (lambda c: [palm(c, x, 900, s_, "#000000", "#000000") for x, s_ in ((330, 1.3), (480, 1.0), (1500, 1.2), (1650, 1.5))], "#5f8f5a", 4.6, 7.4, 0.8),
        (lambda c: c.rectangle(0, 880, W, 200), "#c9a070", 5.4, 8.0, 0.3),
    ]
    layers = []
    for i, (fn, h, t0, t1, dens) in enumerate(defs):
        m = cv2.GaussianBlur(_mask(fn), (0, 0), 3)
        edge = np.clip(m - cv2.GaussianBlur(m, (0, 0), 9), 0, 1) * 1.6
        var = 0.75 + 0.5 * noise(130 + i, [80, 20, 5])
        r_, g_, b_, _ = hx(h)
        layers.append(dict(m=(m * var * dens + edge * dens).astype(np.float32), rgb=np.array([b_, g_, r_], np.float32),
                           nf=noise(140 + i, [120, 30]), t0=t0, t1=t1))
    return {"base": base, "layers": layers}


def s12_draw(c, t, st):
    pass


def s12_post(img, t, st):
    out = st["base"].copy()
    for L in st["layers"]:
        p = (t - L["t0"]) / (L["t1"] - L["t0"])
        if p <= 0:
            continue
        rev = np.clip((p * 1.3 - L["nf"]) / 0.25, 0, 1) if p < 1.2 else 1.0
        a = np.clip(L["m"] * rev, 0, 1)[:, :, None]
        out *= 1 - a * (1 - L["rgb"])
    img = (np.clip(out, 0, 1) * 255).astype(np.uint8)
    for i in range(3):
        bx = int((t * 80 + i * 60) % (W + 200)) - 100
        by = 300 + i * 25
        f = int(math.sin(t * 8 + i) * 9)
        cv2.polylines(img, [np.array([[bx - 16, by - f], [bx, by], [bx + 16, by - f]], np.int32)], False, (70, 60, 80), 3, cv2.LINE_AA)
    return img


# 13 ─ Low-poly ─────────────────────────────────────────────────────────────
def s13_setup():
    tris = delaunay(jitter_grid(70, 13, (0, 0, W + 400, H + 70)), (0, 0, W + 401, H + 71))
    r = random.Random(1)
    return {"tris": [(tri, r.random()) for tri in tris]}


def lp_color(x, y, sunx):
    hz = 640 + 60 * math.sin(x / 300) + 40 * math.sin(x / 130 + 1)
    if y < hz:
        u = y / hz
        base = np.array([0.35, 0.22, 0.48]) * (1 - u) + np.array([0.98, 0.62, 0.38]) * u
        return base + max(0, 1 - math.hypot(x - sunx, y - 420) / 260) * np.array([0.4, 0.35, 0.2])
    u = (y - hz) / (H - hz + 1)
    dune = 0.5 + 0.5 * math.sin(x / 170 + y / 90)
    return np.array([0.92, 0.6, 0.32]) * (1 - u * 0.6) * (0.85 + 0.15 * dune)


def s13_draw(c, t, st):
    off = t * 30
    sunx = 1250 + off
    c.set_line_width(1)
    for tri, rv in st["tris"]:
        cx = sum(p[0] for p in tri) / 3
        cy = sum(p[1] for p in tri) / 3
        if cx - off < -80 or cx - off > W + 80:
            continue
        rgb = lp_color(cx, cy, sunx) * (0.92 + 0.12 * rv + 0.03 * math.sin(t * 2 + rv * 9))
        c.new_path(); poly(c, [(p[0] - off, p[1]) for p in tri])
        c.set_source_rgb(*np.clip(rgb, 0, 1)); c.fill_preserve(); c.stroke()
    tone = [(0.36, 0.2, 0.14), (0.45, 0.27, 0.18), (0.3, 0.17, 0.12)]
    for i in range(3):
        x = lerp(1400, 600, t / DUR) + i * 230
        y = 840 + 10 * i
        s_ = 0.7
        bob = abs(math.sin(t * 4 + i)) * 4
        def P(*q):
            return [(x - px * s_, y - py * s_ - bob) for px, py in q]
        parts = [P((-60, 110), (70, 110), (60, 150), (-40, 150)), P((-30, 150), (35, 150), (5, 198)),
                 P((60, 150), (45, 118), (108, 205), (122, 192)), P((108, 205), (122, 192), (160, 200), (152, 214)),
                 P((-60, 125), (-75, 75), (-68, 74), (-52, 120))]
        for j, pp in enumerate(parts):
            c.new_path(); poly(c, pp); c.set_source_rgb(*tone[j % 3]); c.fill()
        for k_, lx in enumerate((-55, -35, 35, 55)):
            sw = math.sin(t * 4 + i + (k_ % 2) * PI) * 10
            c.new_path(); poly(c, [(x - lx * s_, y - 112 * s_ - bob), (x - (lx + 10) * s_, y - 112 * s_ - bob), (x - (lx + sw) * s_ - 5, y), (x - (lx + sw) * s_ + 5, y)])
            c.set_source_rgb(*tone[1]); c.fill()


# 14 ─ Vitray ───────────────────────────────────────────────────────────────
def arch_path(c, x, y, w, h):
    c.move_to(x - w / 2, y + h); c.line_to(x - w / 2, y + w * 0.55)
    c.curve_to(x - w / 2, y + w * 0.1, x - w * 0.1, y + 20, x, y)
    c.curve_to(x + w * 0.1, y + 20, x + w / 2, y + w * 0.1, x + w / 2, y + w * 0.55)
    c.line_to(x + w / 2, y + h); c.close_path()


def s14_setup():
    r = random.Random(14)
    pts = [(r.uniform(560, 1360), r.uniform(80, 1000)) for _ in range(70)] + [(552, 72), (1368, 72), (552, 1008), (1368, 1008)]
    tris = delaunay(pts, (550, 70, 1371, 1011))
    blues = ["#1d3f8f", "#2a5bb5", "#16306e", "#3a6fd0", "#24489c"]
    return {"tris": [(tri, r.choice(blues)) for tri in tris]}


def s14_draw(c, t, st):
    lgrad(c, [(0, "#1a1410"), (1, "#0c0a08")])
    for i in range(3):
        a = 0.06 + 0.03 * math.sin(t * 0.8 + i)
        poly(c, [(820 + i * 80, 1000), (1100 + i * 80, 1000), (1500 + i * 120, H), (500 + i * 120, H)]); col(c, "#ffcf7a", a); c.fill()
    c.save(); c.new_path(); arch_path(c, 960, 80, 800, 920); c.clip()

    def lead():
        col(c, "#0a0806"); c.set_line_width(9); c.stroke()
    for tri, h_ in st["tris"]:
        c.new_path(); poly(c, tri); col(c, h_); c.fill_preserve(); col(c, "#0a0806"); c.set_line_width(7); c.stroke()
    c.new_path(); c.arc(1180, 300, 95, 0, 2 * PI); col(c, "#f2c230"); c.fill_preserve(); lead()
    for k_ in range(12):
        a = k_ * PI / 6 + t * 0.2
        c.new_path(); poly(c, [(1180 + math.cos(a) * 105, 300 + math.sin(a) * 105), (1180 + math.cos(a + 0.18) * 175, 300 + math.sin(a + 0.18) * 175),
                               (1180 + math.cos(a - 0.18) * 175, 300 + math.sin(a - 0.18) * 175)])
        col(c, "#f6a02a"); c.fill_preserve(); lead()
    hills(c, 500, 1420, 780, 60, 5, n=6); col(c, "#c8772a"); c.fill_preserve(); lead()
    c.new_path(); dome_mosque(c, 900, 830, 1.15, "#1f8a7a", dome="#2fb39a", mina=True)
    c.new_path(); c.rectangle(900 - 150, 830 - 138, 300, 138); lead()
    c.new_path(); c.arc(900, 692, 109, PI, 2 * PI); lead()
    for x in (650, 1260):
        palm(c, x, 1000, 1.2, "#6a3a1a", "#3aa04a", sway=0)
    c.new_path(); c.rectangle(500, 830, 1000, 200); col(c, "#9a3a2a"); c.fill_preserve(); lead()
    for i in range(0, 1000, 90):
        c.new_path(); c.move_to(500 + i, 830); c.line_to(560 + i, 1010); lead()
    sx = lerp(300, 1700, t / DUR)
    g = cairo.LinearGradient(sx - 200, 0, sx + 200, 0)
    g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(0.5, 1, 0.97, 0.85, 0.35); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.paint()
    c.restore()
    c.new_path(); arch_path(c, 960, 80, 800, 920); c.set_line_width(26); col(c, "#3a2a1c"); c.stroke()
    c.new_path(); arch_path(c, 960, 80, 800, 920); c.set_line_width(8); col(c, "#8a6a3a"); c.stroke()


def s14_post(img, t, st):
    return glow(img, 0.6, 40)


STYLES = [
    ("minyatur_2d", s8_setup, s8_draw, None),
    ("karagoz_perde", s9_setup, s9_draw, s9_post),
    ("hat_kinetik_tipografi", s10_setup, s10_draw, s10_post),
    ("gravur_gazete", s11_setup, s11_draw, s11_post),
    ("sulu_boya", s12_setup, s12_draw, s12_post),
    ("low_poly", s13_setup, s13_draw, None),
    ("vitray", s14_setup, s14_draw, s14_post),
]
