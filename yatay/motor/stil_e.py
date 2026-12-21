"""Stil 31-40 (ikinci set)."""
from k import *
from stil_d import mask_of


# 31 ─ Mimari blueprint (Mescid-i Nebevi, temsilî ilk plan) ────────────────
def s31_setup():
    def plan(c):
        c.rectangle(260, 220, 620, 560)
        c.rectangle(300, 260, 540, 150)
        for i in range(6):
            for j in range(2):
                c.new_sub_path(); c.arc(330 + i * 95, 300 + j * 70, 9, 0, 2 * PI)
        c.move_to(560, 780); c.line_to(560, 740); c.move_to(600, 780); c.line_to(600, 740)
        c.rectangle(1100, 520, 520, 220)
        c.new_sub_path(); c.arc(1360, 520, 150, PI, 2 * PI)
        c.rectangle(1660, 300, 40, 440)
        c.move_to(1652, 300); c.line_to(1680, 220); c.line_to(1708, 300)
        for ax in (1180, 1360, 1540):
            c.move_to(ax - 40, 740); c.line_to(ax - 40, 640); c.arc(ax, 640, 40, PI, 2 * PI); c.line_to(ax + 40, 740)
    return {"paths": flatten(plan), "paper": paper("#1f4f8f", seed=311, var=0.08, fiber=0.08)}


def dim(c, x0, y0, x1, y1, label, a):
    if a <= 0:
        return
    c.new_path(); c.move_to(x0, y0); c.line_to(x1, y1); col(c, "#cfe6ff", a); c.set_line_width(1.5); c.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    for (x, y), s in (((x0, y0), 1), ((x1, y1), -1)):
        c.new_path(); poly(c, [(x, y), (x + s * 14 * math.cos(ang - 0.3), y + s * 14 * math.sin(ang - 0.3)), (x + s * 14 * math.cos(ang + 0.3), y + s * 14 * math.sin(ang + 0.3))]); c.fill()
    if label:
        text(c, label, (x0 + x1) / 2, (y0 + y1) / 2 - 10, 24, "#cfe6ff", family="DejaVu Sans Mono", bold=False, a=a)


def s31_draw(c, t, st):
    paint_img(c, st["paper"])
    c.set_line_width(1)
    for x in range(0, W, 40):
        c.new_path(); col(c, "#ffffff", 0.12 if x % 200 else 0.25); c.move_to(x, 0); c.line_to(x, H); c.stroke()
    for y in range(0, H, 40):
        c.new_path(); col(c, "#ffffff", 0.12 if y % 200 else 0.25); c.move_to(0, y); c.line_to(W, y); c.stroke()
    u = seg(t, 0.3, 7.0)
    c.new_path(); c.set_line_width(3); col(c, "#eaf4ff"); c.set_line_cap(1)
    draw_on(c, st["paths"], u, stagger=0.7); c.stroke()
    a = seg(t, 5.0, 6.0)
    dim(c, 260, 850, 880, 850, "avlu · temsilî", a)
    dim(c, 950, 220, 950, 780, "", a)
    dim(c, 1100, 800, 1620, 800, "cephe", a)
    text(c, "PLAN", 570, 180, 34, "#eaf4ff", family="DejaVu Sans Mono", a=seg(t, 1, 2))
    text(c, "GÖRÜNÜŞ", 1360, 180, 34, "#eaf4ff", family="DejaVu Sans Mono", a=seg(t, 3, 4))
    c.new_path(); c.rectangle(1340, 900, 520, 130); col(c, "#eaf4ff", 0.9); c.set_line_width(2); c.stroke()
    text(c, "MESCİD-İ NEBEVÎ · 622", 1600, 950, 30, "#eaf4ff", family="DejaVu Sans Mono", a=seg(t, 6, 7))
    text(c, "ilk yapı · temsilî çizim", 1600, 1000, 24, "#cfe6ff", family="DejaVu Sans Mono", bold=False, a=seg(t, 6.5, 7.5))
    if u < 1:
        ps = st["paths"]
        k_ = min(len(ps) - 1, int(u / 0.7 * len(ps) * 0.7))
        px, py = ps[k_][-1]
        c.new_path(); poly(c, [(px, py), (px + 30, py - 90), (px + 50, py - 82)]); col(c, "#f2c24a"); c.fill()


# 32 ─ Yağlı boya fırça darbeleri (impasto) ──────────────────────────────────
def s32_setup():
    s, c = new()
    lgrad(c, [(0, "#2f3f7a"), (0.45, "#e0785a"), (0.6, "#f6c070"), (1, "#c8843a")])
    c.arc(1280, 560, 120, 0, 2 * PI); col(c, "#fff0c0"); c.fill()
    hills(c, -100, W + 100, 700, 90, 3, "#b86a3a", n=6)
    hills(c, -100, W + 100, 820, 70, 6, "#8a4a2a", n=6)
    for x in (260, 420, 1620):
        palm(c, x, 900, 1.3, "#3a2014", "#2f5a30")
    c.rectangle(0, 900, W, 200); col(c, "#6a3a22"); c.fill()
    figure(c, 900, 960, 1.3, "#f6efe0", turban="#fffaf0", nur=True)
    ref = to_bgr(s)
    gray = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=5)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=5)
    r = np.random.default_rng(32)
    strokes = []
    for size, n in ((38, 2600), (22, 5200), (11, 7000)):
        for x, y in zip(r.integers(0, W, n), r.integers(0, H, n)):
            b, g, rr = ref[y, x].astype(int)
            ang = math.atan2(gy[y, x], gx[y, x]) + PI / 2 + r.normal(0, 0.25)
            j = r.normal(0, 14, 3)
            strokes.append((x, y, size * r.uniform(0.7, 1.3), ang, (cl((rr + j[0]) / 255), cl((g + j[1]) / 255), cl((b + j[2]) / 255))))
    return {"strokes": strokes, "bg": paper("#e8dcc4", seed=321, var=0.06)}


def s32_draw(c, t, st):
    paint_img(c, st["bg"])
    S = st["strokes"]
    n = int(len(S) * seg(t, 0.2, 7.5))
    c.set_line_cap(1)
    for x, y, L, a, rgb in S[:n]:
        dx, dy = math.cos(a) * L, math.sin(a) * L
        c.new_path(); c.move_to(x - dx, y - dy); c.line_to(x + dx, y + dy)
        c.set_line_width(L * 0.55); c.set_source_rgb(*rgb); c.stroke()
        c.new_path(); c.move_to(x - dx * 0.8, y - dy * 0.8 - L * 0.12); c.line_to(x + dx * 0.8, y + dy * 0.8 - L * 0.12)
        c.set_line_width(L * 0.12); c.set_source_rgba(1, 1, 1, 0.12); c.stroke()


def s32_post(img, t, st):
    return glow(img, 0.15 * seg(t, 7.5, 9), 30) if t > 7.5 else img


# 33 ─ Pastel boya çocuk kitabı ─────────────────────────────────────────────
def s33_setup():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    streak = 0.5 + 0.5 * np.sin((xx + yy * 0.6) * 0.9)
    tex = 0.78 + 0.25 * (streak * noise(331, [2, 1]) > 0.25)
    return {"tex": tex[:, :, None].astype(np.float32), "paper": paper("#fbf6ea", seed=332, var=0.05)}


def wob(c, pts, t, amp=4):
    r = random.Random(int(t * 8))
    poly(c, [(x + r.uniform(-amp, amp), y + r.uniform(-amp, amp)) for x, y in pts])


def s33_draw(c, t, st):
    paint_img(c, st["paper"])
    tq = math.floor(t * 8) / 8
    c.new_path(); c.arc(1600, 200, 110, 0, 2 * PI); col(c, "#ffd23f"); c.fill()
    for k_ in range(10):
        a = k_ * PI / 5 + tq * 0.4
        c.new_path(); c.move_to(1600 + math.cos(a) * 140, 200 + math.sin(a) * 140); c.line_to(1600 + math.cos(a) * 200, 200 + math.sin(a) * 200)
        col(c, "#ffb21f"); c.set_line_width(14); c.set_line_cap(1); c.stroke()
    for i in range(3):
        x = (300 + i * 500 + tq * 30) % (W + 300) - 150
        c.new_path()
        for k_ in range(4):
            c.new_sub_path(); c.arc(x + k_ * 55, 180 + (k_ % 2) * 20, 50, 0, 2 * PI)
        col(c, "#9fd6ff"); c.fill()
    c.new_path(); wob(c, [(0, 700), (500, 620), (1000, 680), (1500, 600), (W, 660), (W, H), (0, H)], tq, 6); col(c, "#9ed36a"); c.fill()
    c.new_path(); wob(c, [(0, 840), (700, 800), (1300, 850), (W, 810), (W, H), (0, H)], tq, 6); col(c, "#6fbf4a"); c.fill()
    c.new_path(); wob(c, [(1150, 760), (1150, 520), (1410, 520), (1410, 760)], tq, 5); col(c, "#ff8a5c"); c.fill()
    c.new_path(); wob(c, [(1120, 525), (1280, 400), (1440, 525)], tq, 5); col(c, "#e0453a"); c.fill()
    c.new_path(); wob(c, [(1250, 760), (1250, 640), (1310, 640), (1310, 760)], tq, 3); col(c, "#7a4a2a"); c.fill()
    palm(c, 300, 820, 1.4, "#a0603a", "#3fae4a", sway=math.sin(tq * 2))
    for i, (x, robe) in enumerate(((700, "#ff6fa8"), (860, "#6f8cff"), (1010, "#ffb23f"))):
        hop = abs(math.sin(tq * 4 + i)) * 18
        figure(c, x, 930 - hop, 0.85, robe, turban="#ffffff", skin="#f2c49a", outline="#3a2a2a", arm=0.8 * abs(math.sin(tq * 4 + i)), flip=True)
    figure(c, 520, 935, 1.35, "#ffffff", turban="#ffffff", nur=True, outline="#3a2a2a", arm=0.7)
    for i in range(4):
        hx_, hy = 640 + i * 120, 600 - ((tq * 60 + i * 40) % 220)
        c.new_path(); c.move_to(hx_, hy + 18); c.curve_to(hx_ - 30, hy - 5, hx_ - 15, hy - 30, hx_, hy - 12); c.curve_to(hx_ + 15, hy - 30, hx_ + 30, hy - 5, hx_, hy + 18)
        col(c, "#ff4f7a", 0.8); c.fill()


def s33_post(img, t, st):
    return np.clip(img.astype(np.float32) * st["tex"] + (1 - st["tex"]) * 250, 0, 255).astype(np.uint8)


# 34 ─ Modern infografik zaman çizelgesi ────────────────────────────────────
EVENTS = [(571, "Doğum", "Mekke"), (610, "İlk vahiy", "Hira"), (622, "Hicret", "Medine"), (630, "Fetih", "Mekke"), (632, "Vefat", "Medine")]


def icon(c, k_, x, y, s, h_):
    col(c, h_)
    if k_ == 0:
        star4(c, x, y, 30 * s, h_)
    elif k_ == 1:
        c.new_path(); poly(c, [(x - 34 * s, y - 20 * s), (x, y - 10 * s), (x + 34 * s, y - 20 * s), (x + 34 * s, y + 24 * s), (x, y + 32 * s), (x - 34 * s, y + 24 * s)]); c.fill()
        c.new_path(); c.move_to(x, y - 10 * s); c.line_to(x, y + 32 * s); col(c, "#fff8ec"); c.set_line_width(3); c.stroke()
    elif k_ == 2:
        c.new_path(); c.move_to(x - 30 * s, y + 20 * s); c.curve_to(x - 10 * s, y - 30 * s, x + 10 * s, y + 30 * s, x + 30 * s, y - 20 * s); c.set_line_width(7 * s); c.stroke()
        c.new_path(); poly(c, [(x + 30 * s, y - 34 * s), (x + 40 * s, y - 12 * s), (x + 18 * s, y - 14 * s)]); c.fill()
    elif k_ == 3:
        c.new_path(); c.move_to(x - 24 * s, y + 30 * s); c.line_to(x - 24 * s, y - 6 * s); c.arc(x, y - 6 * s, 24 * s, PI, 2 * PI); c.line_to(x + 24 * s, y + 30 * s); c.close_path(); c.fill()
    else:
        crescent(c, x, y, 30 * s, h_)


def s34_setup():
    return {}


def s34_draw(c, t, st):
    lgrad(c, [(0, "#fff8ec"), (1, "#f3ead8")])
    c.arc(1700, 150, 320, 0, 2 * PI); col(c, "#e9f4f2"); c.fill()
    c.arc(200, 1000, 260, 0, 2 * PI); col(c, "#fde3d6"); c.fill()
    text(c, "63 YIL", 220, 170, 96, "#1f6f6f", family="Archivo Black", bold=False, align="l", a=seg(t, 0.2, 0.8))
    text(c, "bir ömrün dönüm noktaları", 224, 230, 36, "#e2654a", family="Inter", align="l", a=seg(t, 0.5, 1.1))
    x0, x1, y = 220, 1700, 600
    u = seg(t, 0.8, 2.2)
    c.new_path(); c.move_to(x0, y); c.line_to(lerp(x0, x1, u), y); col(c, "#1f6f6f"); c.set_line_width(8); c.set_line_cap(1); c.stroke()
    for i, (yr, ttl, plc) in enumerate(EVENTS):
        x = x0 + (yr - 571) / (632 - 571) * (x1 - x0)
        a = seg(t, 2.0 + i * 0.9, 2.5 + i * 0.9)
        if a <= 0:
            continue
        up = i % 2 == 0
        sc = 0.4 + 0.6 * a
        hl = "#e2654a" if i == 2 else "#1f6f6f"
        c.new_path(); c.arc(x, y, 22 * sc, 0, 2 * PI); col(c, hl); c.fill()
        c.new_path(); c.arc(x, y, 10 * sc, 0, 2 * PI); col(c, "#fff8ec"); c.fill()
        cy = y - 190 if up else y + 190
        c.new_path(); c.move_to(x, y + (-26 if up else 26)); c.line_to(x, cy + (60 if up else -60)); col(c, "#1f6f6f", a); c.set_line_width(3); c.stroke()
        c.new_path(); c.arc(x, cy, 60 * sc, 0, 2 * PI); col(c, "#ffffff", a); c.fill_preserve(); col(c, "#1f6f6f", a); c.set_line_width(4); c.stroke()
        icon(c, i, x, cy, sc, hl)
        shown = int(lerp(571, yr, seg(t, 2.0 + i * 0.9, 2.8 + i * 0.9)))
        ty = cy - 160 if up else cy + 110
        text(c, str(shown), x, ty, 48, "#1f2a2a", family="Archivo Black", bold=False, a=a)
        text(c, ttl, x, ty + 42, 30, "#1f2a2a", family="Inter", a=a)
        text(c, plc, x, ty + 76, 24, "#6a7a7a", family="Inter", bold=False, a=a)


# 35 ─ Takımyıldız / usturlap ───────────────────────────────────────────────
CONST = [
    ("Deve", [(300, 520), (360, 470), (440, 480), (480, 420), (540, 470), (600, 470), (640, 400), (680, 380), (600, 470), (600, 560), (340, 560), (300, 520)]),
    ("Beyt", [(860, 700), (860, 540), (1020, 540), (1020, 700), (860, 700), (900, 660), (1060, 660), (1060, 500), (1020, 540), (1060, 500), (900, 500), (860, 540)]),
    ("Hilâl", [(1380 + 120 * math.cos(a / 10), 300 + 120 * math.sin(a / 10)) for a in range(8, 50, 5)]),
]


def s35_setup():
    return {}


def s35_draw(c, t, st):
    lgrad(c, [(0, "#05081a"), (1, "#141a3a")])
    stars(c, t, 400, 35, "#cfd8ff", ymax=1.0, rmax=1.8)
    rgrad(c, 960, 1300, 900, "#2a3a7a", a0=0.5)
    for i, (name, pts) in enumerate(CONST):
        u = seg(t, 0.5 + i * 2.2, 2.6 + i * 2.2)
        c.new_path(); c.set_line_width(2); col(c, "#9fc0ff", 0.7)
        partial_stroke(c, pts, u); c.stroke()
        for j, (x, y) in enumerate(pts):
            a = seg(t, 0.3 + i * 2.2 + j * 0.05, 0.6 + i * 2.2 + j * 0.05)
            if a > 0:
                rgrad(c, x, y, 14, "#ffffff", a0=0.8 * a)
                c.arc(x, y, 3, 0, 2 * PI); col(c, "#ffffff", a); c.fill()
        if u > 0.9:
            lx, ly = pts[0]
            text(c, name, lx, ly + 60, 30, "#cfd8ff", family="Gelasio", italic=True, bold=False, a=seg(u, 0.9, 1))
    c.save(); c.translate(1650, 830)
    for r_, sp in ((180, 0.1), (140, -0.17), (100, 0.25)):
        c.new_path(); c.arc(0, 0, r_, 0, 2 * PI); col(c, "#c9a24a", 0.8); c.set_line_width(2); c.stroke()
        c.save(); c.rotate(t * sp)
        for k_ in range(36):
            a = k_ * PI / 18
            L = 12 if k_ % 3 == 0 else 6
            c.new_path(); c.move_to(math.cos(a) * r_, math.sin(a) * r_); c.line_to(math.cos(a) * (r_ - L), math.sin(a) * (r_ - L)); c.stroke()
        c.restore()
    c.save(); c.rotate(t * 0.4); c.new_path(); poly(c, [(0, -170), (8, 0), (0, 20), (-8, 0)]); col(c, "#f2d27a"); c.fill(); c.restore()
    c.restore()
    st_t = (t % 4) / 4
    if st_t < 0.3:
        sx, sy = lerp(200, 900, st_t / 0.3), lerp(100, 300, st_t / 0.3)
        g = cairo.LinearGradient(sx - 160, sy - 46, sx, sy)
        g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(1, 1, 1, 1, 0.9)
        c.new_path(); c.move_to(sx - 160, sy - 46); c.line_to(sx, sy); c.set_source(g); c.set_line_width(3); c.stroke()


def s35_post(img, t, st):
    return glow(img, 0.4, 16)


# 36 ─ Kaligram (kelimelerden oluşan cami silueti) ──────────────────────────
WORDS = ["emanet", "sabır", "merhamet", "adalet", "tevazu", "sadakat", "şefkat", "hilm", "cömertlik", "vefa", "doğruluk", "hayâ", "kardeşlik", "ilim", "selam"]


def mosque_sil(c):
    c.rectangle(560, 560, 800, 340)
    c.new_sub_path(); c.save(); c.translate(960, 560); c.scale(1, 0.95); c.arc(0, 0, 250, PI, 2 * PI); c.restore(); c.close_path()
    for mx in (440, 1480):
        c.rectangle(mx - 40, 240, 80, 660)
        c.move_to(mx - 50, 240); c.line_to(mx, 110); c.line_to(mx + 50, 240); c.close_path()


def s36_setup():
    lines = []
    r = random.Random(36)
    y = 120
    while y < 920:
        x = 380 + r.uniform(-20, 20)
        row = []
        while x < 1560:
            w = r.choice(WORDS)
            row.append((x, w, r.random() < 0.3, r.random() < 0.5))
            x += len(w) * 15 + 26
        lines.append((y, row))
        y += 28
    return {"lines": lines}


def s36_draw(c, t, st):
    lgrad(c, [(0, "#0f2a22"), (1, "#081a14")])
    c.save(); c.new_path(); mosque_sil(c); c.clip()
    n = len(st["lines"])
    for i, (y, row) in enumerate(st["lines"]):
        a = seg(t, 0.3 + (n - i) / n * 5.5, 0.9 + (n - i) / n * 5.5)
        if a <= 0:
            continue
        for x, w, hi, bold in row:
            text(c, w, x, y, 24, "#f6e7b0" if hi else "#e8c25a", family="Gelasio", bold=bold, align="l", a=a)
    c.restore()
    a = seg(t, 6.5, 7.5)
    if a > 0:
        c.new_path(); mosque_sil(c); col(c, "#e8c25a", 0.5 * a); c.set_line_width(2); c.stroke()
    text(c, "Bir ömür, güzel ahlâkla örüldü.", 960, 1000, 46, "#f6e7b0", family="Gelasio", italic=True, bold=False, a=seg(t, 7.0, 8.0))


def s36_post(img, t, st):
    return glow(img, 0.3, 14)


# 37 ─ Keçe ve dikiş ────────────────────────────────────────────────────────
def s37_setup():
    return {"tex": (0.82 + 0.16 * noise(371, [3, 1]) + 0.06 * noise(372, [8, 2]))[:, :, None].astype(np.float32)}


def felt(c, path_fn, h_, dx=8, dy=10):
    c.save(); c.translate(dx, dy); c.new_path(); path_fn(c); col(c, "#000000", 0.25); c.fill(); c.restore()
    c.new_path(); path_fn(c); col(c, h_); c.fill()
    c.save(); c.new_path(); path_fn(c); c.clip()
    c.new_path(); path_fn(c); col(c, "#fff4e0", 0.9); c.set_line_width(14); c.set_dash([14, 12]); c.stroke(); c.set_dash([])
    c.restore()


def cloud_path(cx, y0):
    def f(c):
        for k_ in range(4):
            c.new_sub_path(); c.arc(cx + k_ * 60, y0 + (k_ % 2) * 18, 52, 0, 2 * PI)
    return f


def frond_path(x, ex, ey):
    def f(c):
        c.move_to(x, 560); c.curve_to((x + ex) / 2, min(560, ey) - 70, ex, ey - 10, ex, ey)
        c.curve_to(ex - 10, ey + 20, (x + ex) / 2, ey, x, 580); c.close_path()
    return f


def s37_draw(c, t, st):
    tq = math.floor(t * 12) / 12
    lgrad(c, [(0, "#8fc8d8"), (1, "#cfe8e0")])
    felt(c, lambda c: c.arc(1500, 230, 110, 0, 2 * PI), "#ffcf4a")
    for k_ in range(4):
        c.new_path(); c.arc(1460 + (k_ % 2) * 60, 210 + (k_ // 2) * 60, 9, 0, 2 * PI); col(c, "#c98a2a"); c.fill()
    for i in range(3):
        felt(c, cloud_path((i * 650 + tq * 35) % (W + 400) - 200, 200 + i * 40), "#ffffff")
    felt(c, lambda c: hills(c, -50, W + 50, 700, 90, 371, n=6), "#e8a85a")
    felt(c, lambda c: hills(c, -50, W + 50, 860, 70, 372, n=6), "#d98a3a")
    for x in (260, 1700):
        felt(c, lambda c, x=x: c.rectangle(x - 18, 560, 36, 320), "#8a5a34")
        for k_ in range(6):
            a = -PI / 2 + (k_ - 2.5) * 0.55 + 0.04 * math.sin(tq * 2 + k_)
            felt(c, frond_path(x, x + math.cos(a) * 170, 560 + math.sin(a) * 90 + abs(k_ - 2.5) * 30), "#4f9a4a", dx=5, dy=6)
    cxm = lerp(1500, 700, seg(tq, 0.5, 9.5))
    camel(c, cxm + 6, 968, 0.95, "#000000", flip=True, step=tq * 5, a=0.25)
    camel(c, cxm, 960, 0.95, "#c98a4a", flip=True, step=tq * 5)
    c.new_path(); c.save(); c.translate(cxm - 5, 830); c.scale(1.4, 0.5); c.arc(0, 0, 60, 0, 2 * PI); c.restore(); col(c, "#c8402e"); c.fill()
    c.new_path(); c.arc(cxm - 60, 860, 10, 0, 2 * PI); c.new_sub_path(); c.arc(cxm + 50, 860, 10, 0, 2 * PI); col(c, "#f2c24a"); c.fill()
    figure(c, cxm - 220, 1000, 1.0, "#f6efe0", turban="#fff8ec", nur=True, step=tq * 5, flip=True, outline="#e0d0b0")


def s37_post(img, t, st):
    return np.clip(img * st["tex"], 0, 255).astype(np.uint8)


# 38 ─ Parçacık formasyonu (Kâbe → hilâl → yazı) ───────────────────────────
def s38_setup():
    N = 9000
    r = np.random.default_rng(38)

    def sample(fn):
        ys, xs = np.nonzero(mask_of(fn) > 0.5)
        i = r.integers(0, len(xs), N)
        return np.stack([xs[i] + r.random(N), ys[i] + r.random(N)], 1).astype(np.float32)

    def kab(c):
        c.rectangle(760, 340, 400, 440); c.fill()
        poly(c, [(1160, 340), (1260, 300), (1260, 740), (1160, 780)]); c.fill()

    def hil(c):
        c.rectangle(0, 0, W, H); c.arc(1040, 480, 260, 0, 2 * PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
        c.new_path(); c.arc(960, 540, 300, 0, 2 * PI); c.fill()

    def yaz(c):
        c.select_font_face("Archivo Black", 0, 0); c.set_font_size(300); c.move_to(380, 660); c.text_path("SİYER"); c.fill()
    A = np.stack([r.uniform(0, W, N), r.uniform(0, H, N)], 1).astype(np.float32)
    return {"pts": [A, sample(kab), sample(hil), sample(yaz)], "ph": r.random(N).astype(np.float32) * 6.28, "dl": r.random(N).astype(np.float32) * 0.5}


def s38_post(img, t, st):
    A, B, C, D = st["pts"]
    keys = [(0.0, A), (2.0, B), (4.6, B), (5.6, C), (7.2, C), (8.2, D)]
    P = D
    for i in range(len(keys) - 1):
        t0, P0 = keys[i]
        t1, P1 = keys[i + 1]
        if t <= t1:
            u = np.clip((t - t0) / (t1 - t0 + 1e-6) * 1.5 - st["dl"], 0, 1)
            u = u * u * (3 - 2 * u)
            P = P0 + (P1 - P0) * u[:, None]
            break
    P = P + np.stack([np.sin(t * 2 + st["ph"]), np.cos(t * 1.7 + st["ph"])], 1) * 1.5
    acc = np.zeros((H, W), np.float32)
    np.add.at(acc, (np.clip(P[:, 1].astype(int), 0, H - 1), np.clip(P[:, 0].astype(int), 0, W - 1)), 1.0)
    acc = np.clip(cv2.GaussianBlur(acc, (0, 0), 1.0) * 2.2 + cv2.GaussianBlur(acc, (0, 0), 6) * 6, 0, 1)
    out = np.array([20, 10, 6], np.float32) + acc[:, :, None] * np.array([90, 190, 255], np.float32)
    return np.clip(out, 0, 255).astype(np.uint8)


# 39 ─ Yuvarlak düz vektör (bilim-anlatı tarzı, gündüz vaha) ────────────────
def blob_palm(c, x, y, s, t, i):
    c.new_path(); c.move_to(x - 10 * s, y); c.curve_to(x - 6 * s, y - 120 * s, x + 20 * s, y - 200 * s, x + 30 * s, y - 260 * s)
    c.line_to(x + 46 * s, y - 258 * s); c.curve_to(x + 34 * s, y - 200 * s, x + 12 * s, y - 120 * s, x + 12 * s, y); c.close_path()
    col(c, "#9a5a3a"); c.fill()
    for k_ in range(6):
        a = -PI / 2 + (k_ - 2.5) * 0.6 + 0.05 * math.sin(t * 1.5 + k_ + i)
        c.new_path(); c.save(); c.translate(x + 38 * s, y - 262 * s); c.rotate(a); c.scale(1, 0.32)
        c.arc(70 * s, 0, 70 * s, 0, 2 * PI); c.restore(); col(c, "#2fb07a" if k_ % 2 else "#24976a"); c.fill()


def s39_setup():
    return {}


def s39_draw(c, t, st):
    lgrad(c, [(0, "#3a8fd9"), (0.6, "#9fd8f2"), (1, "#ffe7b8")])
    rgrad(c, 1500, 280, 320, "#fff6d0", a0=0.4)
    c.arc(1500, 280, 120, 0, 2 * PI); col(c, "#fff6d0"); c.fill()
    for k_, (base, h_, sp) in enumerate(((680, "#f2b36a", 6), (760, "#e89a50", 14), (850, "#d9803a", 24))):
        hills(c, -300 - t * sp, W + 600, base, 90, 390 + k_, h_, n=6)
    c.new_path(); c.save(); c.translate(960, 900); c.scale(1, 0.22); c.arc(0, 0, 420, 0, 2 * PI); c.restore()
    g = cairo.LinearGradient(0, 810, 0, 990); g.add_color_stop_rgba(0, 0.25, 0.7, 0.85, 1); g.add_color_stop_rgba(1, 0.15, 0.5, 0.75, 1)
    c.set_source(g); c.fill()
    for k_ in range(5):
        c.new_path(); c.move_to(700 + k_ * 100 + 20 * math.sin(t * 2 + k_), 880 + k_ * 10); c.line_to(760 + k_ * 100 + 20 * math.sin(t * 2 + k_), 880 + k_ * 10)
        col(c, "#ffffff", 0.6); c.set_line_width(5); c.set_line_cap(1); c.stroke()
    for i, (x, s) in enumerate(((560, 1.3), (690, 1.0), (1260, 1.2), (1400, 1.45))):
        c.new_path(); c.save(); c.translate(x + 260 * s, 905); c.scale(1, 0.12); c.arc(0, 0, 200 * s, 0, 2 * PI); c.restore(); col(c, "#000000", 0.12); c.fill()
        blob_palm(c, x, 900, s, t, i)
    for i in range(3):
        cx = lerp(1900, 1250, seg(t, 0, 10)) + i * 200
        c.new_path(); c.save(); c.translate(cx + 80, 1012); c.scale(1, 0.1); c.arc(0, 0, 110, 0, 2 * PI); c.restore(); col(c, "#000000", 0.15); c.fill()
        camel(c, cx, 1010, 0.7, "#c9854a", flip=True, step=t * 5 + i)
    figure(c, lerp(1080, 980, seg(t, 0, 10)), 1015, 1.15, "#ffffff", turban="#ffffff", nur=True, step=t * 5, flip=True)
    for i in range(5):
        bx, by = (W + 100) - ((t * 70 + i * 90) % (W + 300)), 250 + 30 * math.sin(i)
        f = math.sin(t * 8 + i) * 9
        c.new_path(); c.move_to(bx - 14, by - f); c.line_to(bx, by); c.line_to(bx + 14, by - f); col(c, "#2a3a5a"); c.set_line_width(4); c.set_line_cap(1); c.stroke()


# 40 ─ Sepya hikâye kartı (kıssa referansından türetilmiş, siluet figürler) ─
def s40_setup():
    return {"bg": paper("#e4c690", seed=401, var=0.16, burn=0.45)}


def s40_draw(c, t, st):
    paint_img(c, st["bg"])
    rgrad(c, 1450, 700, 420, "#fff0c0", a0=0.9)
    c.set_line_width(2); col(c, "#5a3a1e", 0.8)
    c.new_path(); c.move_to(720, 160); c.line_to(900, 160); c.move_to(1020, 160); c.line_to(1200, 160); c.stroke()
    for k_ in range(3):
        c.new_path(); c.save(); c.translate(935 + k_ * 25, 160); c.rotate(0.6 * (k_ - 1)); c.scale(1, 0.5); c.arc(0, 0, 12, 0, 2 * PI); c.restore(); col(c, "#5a3a1e"); c.fill()
    words_in(c, "Uzun bir yolun sonunda…", W / 2, 270, 64, "#3a2412", t, 0.4)
    words_in(c, "Medine onu sevinçle karşıladı.", W / 2, 360, 64, "#3a2412", t, 3.6)
    hills(c, -50, W + 50, 760, 50, 401, "#c9a06a", a=0.8)
    for x in (300, 360, 1640, 1700, 1760):
        c.new_path(); c.save(); c.translate(x, 790); c.scale(1, 4.2); c.arc(0, -30, 30, 0, 2 * PI); c.restore(); col(c, "#6a4a2a", 0.85); c.fill()
    c.new_path(); c.move_to(0, 860)
    for x in range(0, W + 40, 40):
        c.line_to(x, 860 + 12 * math.sin(x / 120 + t))
    c.line_to(W, 930); c.line_to(0, 930); c.close_path()
    g = cairo.LinearGradient(0, 860, 0, 930); g.add_color_stop_rgba(0, 0.95, 0.85, 0.6, 1); g.add_color_stop_rgba(1, 0.8, 0.65, 0.4, 1)
    c.set_source(g); c.fill()
    c.rectangle(0, 925, W, 160); col(c, "#b08850"); c.fill()
    for i in range(8):
        x = 1100 + i * 85
        y = 1000 + (i % 2) * 14
        figure(c, x, y, 0.85, None, mono="#3a2412", flip=True, arm=0.6 + 0.3 * math.sin(t * 3 + i))
        c.new_path(); c.save(); c.translate(x - 2 * 0.85, y - 210 * 0.85); c.scale(1.25, 0.62); c.arc(0, 0, 27 * 0.85, 0, 2 * PI); c.restore(); col(c, "#efe2c4"); c.fill()
    fx = lerp(250, 950, seg(t, 0, 8.5))
    figure(c, fx, 1010, 1.05, None, mono="#2a1a0c", step=t * 5 if t < 8.5 else None)
    nur_head(c, fx + 2 * 1.05, 1010 - 192 * 1.05, 70)
    for i in range(4):
        bx = (t * 60 + i * 50) % (W + 300) - 150
        by = 560 - i * 15 + math.sin(t * 2 + i) * 6
        fl = math.sin(t * 9 + i) * 8
        c.new_path(); c.move_to(bx - 14, by - fl); c.line_to(bx, by); c.line_to(bx + 14, by - fl); col(c, "#3a2412", 0.7); c.set_line_width(2.5); c.stroke()


def s40_post(img, t, st):
    return grain(vignette(img, 0.3), 5, int(t * 30))


def _none(c, t, st):
    pass


STYLES = [
    ("blueprint_mimari", s31_setup, s31_draw, None),
    ("yagli_boya_impasto", s32_setup, s32_draw, s32_post),
    ("pastel_cocuk_kitabi", s33_setup, s33_draw, s33_post),
    ("infografik_zaman", s34_setup, s34_draw, None),
    ("takimyildiz_usturlap", s35_setup, s35_draw, s35_post),
    ("kaligram", s36_setup, s36_draw, s36_post),
    ("kece_dikis", s37_setup, s37_draw, s37_post),
    ("parcacik", s38_setup, _none, s38_post),
    ("yuvarlak_duz_vektor", s39_setup, s39_draw, None),
    ("sepya_hikaye_karti", s40_setup, s40_draw, s40_post),
]
