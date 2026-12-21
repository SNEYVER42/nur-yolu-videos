"""Stil 15-20."""
from k import *


# 15 ─ Neon / kandil ışığı çizgi sanatı ─────────────────────────────────────
def s15_setup():
    def scene(c):
        c.move_to(200, 820); c.line_to(1720, 820)
        c.rectangle(700, 640, 520, 180)
        c.new_sub_path(); c.arc(960, 640, 170, PI, 2 * PI)
        c.move_to(960, 470); c.line_to(960, 420)
        for mx in (560, 1360):
            c.rectangle(mx - 22, 360, 44, 460)
            c.move_to(mx - 28, 360); c.line_to(mx, 270); c.line_to(mx + 28, 360)
            c.rectangle(mx - 32, 520, 64, 14)
        for ax in (790, 960, 1130):
            c.move_to(ax - 40, 820); c.line_to(ax - 40, 720); c.arc(ax, 720, 40, PI, 2 * PI); c.line_to(ax + 40, 820)
    return {"paths": flatten(scene)}


def s15_draw(c, t, st):
    lgrad(c, [(0, "#05060d"), (1, "#0b0d1c")])
    stars(c, t, 50, 15, "#8aa0ff", ymax=0.45, rmax=2)
    on = seg(t, 0.2, 5.0)
    flick = 0.3 if 5.0 < t < 6.2 and int(t * 14) % 3 == 0 else 1.0
    c.set_line_cap(1); c.set_line_join(1)
    for w_, a in ((12, 0.25), (4, 1.0)):
        c.new_path(); c.set_line_width(w_); col(c, "#ffc861", a * flick)
        draw_on(c, st["paths"], on, stagger=0.6); c.stroke()
    a = seg(t, 2.5, 4.0)
    if a > 0:
        crescent(c, 960, 380, 34 * a, "#7ef0e0", a)
    for i, x in enumerate((380, 960, 1540)):
        ang = 0.12 * math.sin(t * 1.4 + i)
        lx, ly = x + math.sin(ang) * 170, 60 + math.cos(ang) * 170
        c.new_path(); c.move_to(x, 0); c.line_to(lx, ly); col(c, "#c99a4a", 0.8); c.set_line_width(2); c.stroke()
        la = seg(t, 1 + i * 0.4, 2 + i * 0.4) * (0.85 + 0.15 * math.sin(t * 9 + i))
        poly(c, [(lx - 28, ly), (lx + 28, ly), (lx + 18, ly + 60), (lx, ly + 78), (lx - 18, ly + 60)]); col(c, "#ffb347", la); c.fill()
        if la > 0:
            rgrad(c, lx, ly + 35, 150, "#ffb347", a0=0.35 * la)
    fa = seg(t, 6.5, 8.0)
    if fa > 0:
        figure(c, 960, 820, 0.9, "#05060d", turban="#05060d", outline="#7ef0e0", nur=True, alpha=fa)


def s15_post(img, t, st):
    img = glow(img, 1.1, 22)
    ref = cv2.GaussianBlur(img[820 - 260:820][::-1], (0, 0), 4)
    img[820:820 + 260] = np.clip(img[820:820 + 260] * 0.6 + ref * 0.35, 0, 255).astype(np.uint8)
    return img


# 16 ─ Riso baskı (iki mürekkep, yarım ton, kayık baskı) ────────────────────
def a8():
    s = cairo.ImageSurface(cairo.FORMAT_A8, W, H)
    c = cairo.Context(s)
    c.set_source_rgba(0, 0, 0, 1)
    return s, c


def a8_arr(s):
    s.flush()
    return np.ndarray((H, s.get_stride()), np.uint8, s.get_data())[:, :W].astype(np.float32) / 255


def s16_setup():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    u, v = (xx + yy) / 1.4142, (xx - yy) / 1.4142
    ht = ((np.sin(u * 2 * PI / 13) * np.sin(v * 2 * PI / 13)) > 0.15).astype(np.float32)
    return {"paper": paper("#f4ecdc", seed=161, var=0.06, fiber=0.1).astype(np.float32) / 255, "ht": ht, "n": noise(162, [2, 1])}


def s16_post(img, t, st):
    bt = int(t * 8)
    r = random.Random(bt)
    jp = (r.uniform(-2, 2), r.uniform(-2, 2))
    sp, cp = a8()    # pembe
    sb, cb = a8()    # mavi
    sh, ch = a8()    # pembe yarım ton
    sbh, cbh = a8()  # mavi yarım ton
    ch.arc(1420, 300, 210, 0, 2 * PI); ch.fill()
    cbh.rectangle(0, 800, W, 280); cbh.fill()
    cp.save(); cp.translate(*jp)
    u = seg(t, 0.3, 1.6)
    text(cp, "EL-EMİN", 960, 470 + (1 - u) * 60, 300, "#000000", family="Anton", a=u)
    cp.restore()
    for x in range(120, W, 440):
        cp.new_path(); poly(cp, [(x, 540), (x + 320, 540), (x + 290, 600), (x + 30, 600)]); cp.set_source_rgba(0, 0, 0, 1); cp.fill()
        for k_ in range(4):
            cp.arc(x + 60 + k_ * 66, 600, 18, 0, PI); cp.fill()
        cb.rectangle(x + 40, 600, 8, 60); cb.rectangle(x + 272, 600, 8, 60); cb.rectangle(x + 30, 660, 260, 60); cb.fill()
        for k_ in range(5):
            cp.arc(x + 60 + k_ * 50, 650, 16, 0, 2 * PI); cp.fill()
    fx = lerp(-100, 960, seg(t, 1.0, 5.0))
    cp.new_path(); cp.arc(fx + 2 * 1.6, 1000 - 1.6 * 192, 78, 0, 2 * PI); cp.set_line_width(46); cp.set_source_rgba(0, 0, 0, 0.9); cp.stroke()
    for k_ in range(12):
        a_ = k_ * PI / 6 + t * 0.3
        hx0, hy0 = fx + 2 * 1.6, 1000 - 1.6 * 192
        cp.move_to(hx0 + math.cos(a_) * 110, hy0 + math.sin(a_) * 110); cp.line_to(hx0 + math.cos(a_) * 150, hy0 + math.sin(a_) * 150)
    cp.set_line_width(10); cp.stroke()
    for i in range(7):
        x = 300 + i * 230 + (40 if i > 3 else -40)
        if abs(x - 960) < 160:
            continue
        figure(cb, x, 1010 + (i % 2) * 20, 1.25, None, mono="#000000", flip=x > 960)
    figure(cb, fx, 1000, 1.6, None, mono="#000000", step=t * 5 if t < 5 else None)
    cb.save(); cb.set_operator(cairo.OPERATOR_CLEAR); cb.new_path(); cb.arc(fx + 2 * 1.6, 1000 - 1.6 * 192 - 14, 58, 0, 2 * PI); cb.fill(); cb.restore()
    P, B = a8_arr(sp), a8_arr(sb)
    PH, BH = a8_arr(sh) * st["ht"], a8_arr(sbh) * st["ht"]
    pa = np.clip(np.roll(P, (5, 7), (0, 1)) + PH * 0.9, 0, 1) * (0.85 + 0.15 * st["n"])
    ba = np.clip(B + BH * 0.8, 0, 1) * (0.88 + 0.12 * st["n"])
    pink = np.array([0.6, 0.3, 1.0], np.float32)   # BGR
    blue = np.array([0.85, 0.37, 0.17], np.float32)
    out = st["paper"] * (1 - pa[:, :, None] * (1 - pink)) * (1 - ba[:, :, None] * (1 - blue))
    return grain((np.clip(out, 0, 1) * 255).astype(np.uint8), 6, bt)


# 17 ─ Harita / rota (Hicret yolu) ─────────────────────────────────────────
ROUTE = [(560, 940), (500, 860), (430, 760), (400, 640), (460, 520), (560, 430), (700, 360), (860, 300), (1020, 250), (1180, 200), (1300, 170)]


def route_pt(u):
    L = [0.0]
    for i in range(1, len(ROUTE)):
        L.append(L[-1] + math.dist(ROUTE[i - 1], ROUTE[i]))
    tg = L[-1] * cl(u)
    for i in range(1, len(ROUTE)):
        if L[i] >= tg:
            f = (tg - L[i - 1]) / (L[i] - L[i - 1])
            return lerp(ROUTE[i - 1][0], ROUTE[i][0], f), lerp(ROUTE[i - 1][1], ROUTE[i][1], f)
    return ROUTE[-1]


def s17_setup():
    return {"bg": paper("#e8d4a4", seed=171, var=0.2, burn=0.7)}


def s17_draw(c, t, st):
    INKC = "#4a2e16"
    u = seg(t, 1.2, 8.6)
    cx, cy = route_pt(u)
    c.save()
    c.translate(W / 2, H / 2); c.scale(1.05 + 0.04 * t / DUR, 1.05 + 0.04 * t / DUR); c.translate(-W / 2 - 40, -H / 2 + 20)
    paint_img(c, st["bg"])
    c.new_path(); c.move_to(-300, -300)
    for i in range(14):
        c.line_to(250 + 40 * math.sin(i * 1.3) - i * 8, i * 100 - 100)
    c.line_to(-300, H + 300); c.close_path()
    col(c, "#8fb0a8", 0.7); c.fill()
    c.set_line_width(1.5); col(c, "#5f8a84", 0.6)
    for k_ in range(6):
        c.new_path(); c.move_to(240 - k_ * 30, -100)
        for i in range(14):
            c.line_to(230 + 40 * math.sin(i * 1.3) - i * 8 - k_ * 30 + 6 * math.sin(t + i), i * 100 - 100)
        c.stroke()
    text(c, "Kızıldeniz", 175, 520, 40, "#3f6660", family="Gelasio", bold=False, italic=True)
    r = random.Random(17)
    for _ in range(34):
        mx, my = r.uniform(650, 1850), r.uniform(150, 1000)
        s_ = r.uniform(0.6, 1.1)
        if any(math.dist((mx, my), p) < 70 for p in ROUTE):
            continue
        c.new_path(); poly(c, [(mx - 30 * s_, my), (mx, my - 40 * s_), (mx + 30 * s_, my)]); col(c, "#d9bd86"); c.fill_preserve()
        col(c, INKC, 0.8); c.set_line_width(2); c.stroke()
        c.move_to(mx, my - 40 * s_); c.line_to(mx + 12 * s_, my); c.stroke()
    for (x, y, name) in ((560, 940, "Mekke"), (1300, 170, "Medine")):
        c.new_path(); c.arc(x, y, 16, 0, 2 * PI); col(c, "#8a1f1a"); c.fill()
        c.arc(x, y, 26, 0, 2 * PI); col(c, INKC); c.set_line_width(2.5); c.stroke()
        text(c, name, x + 40, y + 12, 48, INKC, family="Gelasio", align="l")
    text(c, "Sevr", 640, 1000, 30, INKC, family="Gelasio", bold=False, italic=True, a=seg(t, 0.5, 1.2))
    c.new_path(); c.set_line_width(5); c.set_dash([16, 12]); col(c, "#8a1f1a")
    partial_stroke(c, ROUTE, u); c.stroke(); c.set_dash([])
    camel(c, cx, cy + 6, 0.28, INKC, step=t * 8)
    c.restore()
    c.save(); c.translate(1700, 190); c.rotate(t * 0.15)
    for k_ in range(8):
        L = 110 if k_ % 2 == 0 else 60
        a = k_ * PI / 4
        c.new_path(); poly(c, [(0, 0), (math.cos(a - 0.18) * 22, math.sin(a - 0.18) * 22), (math.cos(a) * L, math.sin(a) * L), (math.cos(a + 0.18) * 22, math.sin(a + 0.18) * 22)])
        col(c, "#8a1f1a" if k_ == 6 else INKC); c.fill()
    c.new_path(); c.arc(0, 0, 70, 0, 2 * PI); col(c, INKC); c.set_line_width(2); c.stroke()
    c.restore()
    c.new_path(); poly(c, [(1240, 930), (1740, 930), (1780, 975), (1740, 1020), (1240, 1020), (1200, 975)])
    col(c, "#f1e2bd"); c.fill_preserve(); col(c, INKC); c.set_line_width(3); c.stroke()
    text(c, "622 · HİCRET YOLU", 1490, 992, 44, INKC, family="Gelasio")


def s17_post(img, t, st):
    return grain(img, 5, int(t * 30))


# 18 ─ Origami ──────────────────────────────────────────────────────────────
def fold_piece(c, faces, base_y, u, shadow=True):
    """faces: [(pts, renk)] ; u: 0..1 açılma (tabandan dikilir)."""
    if u <= 0:
        return
    k_ = math.sin(u * PI / 2)
    c.save(); c.translate(0, base_y); c.scale(1, k_); c.translate(0, -base_y)
    if shadow:
        c.save(); c.translate(12, 10)
        for pts, _ in faces:
            c.new_path(); poly(c, pts); col(c, "#000000", 0.12); c.fill()
        c.restore()
    for pts, h_ in faces:
        c.new_path(); poly(c, pts); col(c, h_); c.fill_preserve(); col(c, "#ffffff", 0.25); c.set_line_width(1.5); c.stroke()
    c.restore()


def s18_setup():
    return {"bg": paper("#e6ece4", seed=181, var=0.08, fiber=0.12)}


def s18_draw(c, t, st):
    paint_img(c, st["bg"])
    c.rectangle(0, 820, W, 260); col(c, "#d8c7a4"); c.fill()
    for i in range(0, W, 160):
        poly(c, [(i, 820), (i + 80, 820), (i + 160, 1080), (i + 80, 1080)]); col(c, "#cbb894"); c.fill()
    for i, (x, w_, h_, a, b) in enumerate(((300, 520, 360, "#9fb7c9", "#7f9ab0"), (820, 640, 420, "#b4c7b0", "#8fa88a"), (1450, 600, 380, "#c9b3d6", "#a38ab5"))):
        fold_piece(c, [([(x - w_ / 2, 820), (x, 820 - h_), (x, 820)], a), ([(x, 820), (x, 820 - h_), (x + w_ / 2, 820)], b)], 820, seg(t, 0.2 + i * 0.4, 1.4 + i * 0.4))
    kx = 960
    fold_piece(c, [([(kx - 120, 840), (kx - 120, 640), (kx + 40, 610), (kx + 40, 810)], "#2a2624"),
                   ([(kx + 40, 810), (kx + 40, 610), (kx + 140, 640), (kx + 140, 840)], "#3e3936"),
                   ([(kx - 120, 700), (kx + 40, 670), (kx + 40, 690), (kx - 120, 720)], "#e0b43c"),
                   ([(kx + 40, 670), (kx + 140, 700), (kx + 140, 720), (kx + 40, 690)], "#c79a28")], 840, seg(t, 1.6, 2.8))
    for i, x in enumerate((180, 1720, 600, 1300)):
        u = seg(t, 2.4 + i * 0.35, 3.4 + i * 0.35)
        faces = [([(x - 10, 900), (x - 4, 640), (x + 4, 640), (x + 10, 900)], "#8a6a44")]
        for k_ in range(5):
            a = -PI / 2 + (k_ - 2) * 0.55 + 0.05 * math.sin(t * 1.5 + k_ + i)
            ex, ey = x + math.cos(a) * 140, 640 + math.sin(a) * 90 + abs(k_ - 2) * 25
            mx, my = x + math.cos(a) * 70, 640 + math.sin(a) * 45 - 18
            faces.append(([(x, 640), (mx, my - 14), (ex, ey), (mx, my + 6)], "#5c9a5a" if k_ % 2 else "#4a8248"))
        fold_piece(c, faces, 900, u)
    cx = lerp(1700, 1150, seg(t, 3.5, 9.5))
    bob = abs(math.sin(t * 4)) * 5

    def P(*q):
        return [(cx - px, 960 - py - bob) for px, py in q]
    fold_piece(c, [(P((-60, 110), (40, 160), (70, 110)), "#c9894a"), (P((-60, 110), (0, 170), (40, 160)), "#e0a464"),
                   (P((70, 110), (95, 220), (110, 210), (88, 110)), "#b57a3e"), (P((95, 220), (140, 215), (110, 205)), "#c9894a"),
                   (P((-50, 110), (-45, 0), (-35, 110)), "#a86e36"), (P((50, 110), (55, 0), (65, 110)), "#a86e36")], 960, seg(t, 3.0, 4.0))
    bx, by = lerp(-150, W + 150, seg(t, 4.0, 10.0)), 330 + 40 * math.sin(t)
    fl = math.sin(t * 7) * 50
    for pts, h_ in (([(bx - 60, by), (bx + 70, by - 10), (bx + 20, by + 20)], "#f2f2f2"), ([(bx - 10, by), (bx + 30, by), (bx, by - fl)], "#dcdcdc"),
                     ([(bx + 60, by - 8), (bx + 95, by - 40), (bx + 80, by - 5)], "#f2f2f2")):
        c.new_path(); poly(c, pts); col(c, h_); c.fill_preserve(); col(c, "#9aa0a0", 0.6); c.set_line_width(1.5); c.stroke()


# 19 ─ Ebru (gerçek mürekkep damlası dönüşümü) ─────────────────────────────
EBRU = np.array([[0.36, 0.2, 0.12], [0.25, 0.55, 0.78], [0.2, 0.3, 0.62], [0.82, 0.88, 0.93], [0.3, 0.5, 0.25]], np.float32)  # BGR


def s19_setup():
    s, c = a8()
    c.rectangle(860, 600, 200, 220)
    for mx in (620, 1300):
        c.rectangle(mx - 16, 380, 32, 440)
        poly(c, [(mx - 20, 380), (mx, 310), (mx + 20, 380)])
    c.rectangle(560, 815, 800, 12)
    c.fill()
    m = a8_arr(s)
    drops = [(0.30, 0.35, 0.4, 0, 0.11), (0.68, 0.6, 1.2, 4, 0.09), (0.5, 0.48, 2.0, 1, 0.13), (0.2, 0.7, 2.8, 2, 0.08),
             (0.82, 0.28, 3.5, 3, 0.1), (0.5, 0.48, 4.3, 4, 0.06)]
    w, h = 480, 270
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    return {"m": cv2.GaussianBlur(m, (0, 0), 1.5), "drops": drops, "uv": (xx / w, yy / w)}


def s19_post(img, t, st):
    u, v = st["uv"]
    u, v = u.copy(), v.copy()
    asp = 270 / 480
    inside = np.full(u.shape, -1, np.int32)
    for cx, cy, t0, ci, rmax in reversed(st["drops"]):
        if t < t0:
            continue
        r = rmax * ease((t - t0) / 1.2)
        cy *= asp
        dx, dy = u - cx, v - cy
        d2 = dx * dx + dy * dy
        hit = (d2 < r * r) & (inside < 0)
        inside[hit] = ci
        f = np.sqrt(np.clip(1 - r * r / np.maximum(d2, 1e-9), 0, 1))
        u, v = np.where(hit, u, cx + dx * f), np.where(hit, v, cy + dy * f)
    s = u * 9 + 0.9 * np.sin(v * 14 + t * 0.4) + 0.35 * np.sin(v * 37 - t * 0.2) + 0.25 * np.sin(u * 20 + v * 9)
    pal = EBRU[[0, 1, 3, 2]]
    i0 = np.floor(s).astype(np.int32) % 4
    fr = s - np.floor(s)
    k = np.clip((fr - 0.9) / 0.1, 0, 1)[:, :, None]
    out = pal[i0] * (1 - k) + pal[(i0 + 1) % 4] * k
    ink = inside >= 0
    out[ink] = EBRU[inside[ink]]
    edge = np.abs(cv2.Laplacian(inside.astype(np.float32), cv2.CV_32F)) > 0
    out[edge] = out[edge] * 0.6 + 0.4 * np.array([0.9, 0.95, 0.97], np.float32)
    big = cv2.resize(out, (W, H), interpolation=cv2.INTER_CUBIC)
    a = seg(t, 5.5, 8.0)
    if a > 0:
        big = big * (1 - st["m"][:, :, None] * 0.88 * a) + st["m"][:, :, None] * 0.05 * a
    return grain((np.clip(big, 0, 1) * 255).astype(np.uint8), 4, int(t * 30))


# 20 ─ Pop-up kitap ─────────────────────────────────────────────────────────
def s20_setup():
    return {"wood": paper("#4a2e1c", seed=201, var=0.35, fiber=0.3), "pg": paper("#f4ead2", seed=202, var=0.05)}


def popup(c, faces, base_y, ang):
    k_ = math.sin(ang)
    if k_ <= 0.01:
        return
    xs = [p[0] for p in faces[0][0]]
    c.new_path(); poly(c, [(min(xs), base_y), (max(xs), base_y), (max(xs) + 30 * k_, base_y + 18 * k_), (min(xs) + 30 * k_, base_y + 18 * k_)])
    col(c, "#000000", 0.14 * k_); c.fill()
    c.save(); c.translate(0, base_y); c.scale(1, k_); c.translate(0, -base_y)
    for pts, h_ in faces:
        c.new_path(); poly(c, pts); col(c, h_); c.fill_preserve(); col(c, "#3a2614", 0.8); c.set_line_width(2.5); c.stroke()
    c.restore()


def s20_draw(c, t, st):
    paint_img(c, st["wood"])
    z = 1.0 + 0.05 * ease(t / DUR)
    c.save(); c.translate(W / 2, H * 0.62); c.scale(z, z); c.translate(-W / 2, -H * 0.62)
    for sd in (-1, 1):
        pts = [(960, 300), (960 + sd * 780, 330), (960 + sd * 820, 1040), (960, 1010)]
        c.new_path(); c.save(); c.translate(10, 14); poly(c, pts); col(c, "#000000", 0.35); c.fill(); c.restore()
        c.save(); c.new_path(); poly(c, pts); c.clip(); paint_img(c, st["pg"]); c.restore()
        g = cairo.LinearGradient(960, 0, 960 + sd * 220, 0)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.new_path(); poly(c, pts); c.set_source(g); c.fill()
    text(c, "Bölüm I", 520, 420, 54, "#5a3a22", family="Gelasio", italic=True, bold=False)
    text(c, "Mekke", 520, 500, 72, "#3a2614", family="Gelasio")
    for i in range(7):
        c.rectangle(330, 560 + i * 40, 360 - (i % 3) * 40, 10); col(c, "#b8a888"); c.fill()
    by = 800
    popup(c, [([(1000, by), (1080, by - 230), (1160, by - 160), (1260, by - 300), (1360, by - 180), (1480, by - 260), (1600, by)], "#c99a6a")], by, seg(t, 0.4, 1.6) * PI / 2)
    for i, (x, w_, h_) in enumerate(((1060, 130, 150), (1480, 150, 170), (1600, 110, 130))):
        popup(c, [([(x - w_ / 2, by + 60), (x - w_ / 2, by + 60 - h_), (x + w_ / 2, by + 60 - h_), (x + w_ / 2, by + 60)], "#e7c99a"),
                  ([(x - 15, by + 60), (x - 15, by + 20), (x + 15, by + 20), (x + 15, by + 60)], "#7a4a2a")], by + 60, seg(t, 1.2 + i * 0.3, 2.2 + i * 0.3) * PI / 2)
    kx = 1290
    popup(c, [([(kx - 100, by + 120), (kx - 100, by - 90), (kx + 100, by - 90), (kx + 100, by + 120)], "#26221f"),
              ([(kx - 100, by - 20), (kx + 100, by - 20), (kx + 100, by + 5), (kx - 100, by + 5)], "#d6a536"),
              ([(kx + 20, by + 30), (kx + 55, by + 30), (kx + 55, by + 120), (kx + 20, by + 120)], "#d6a536")], by + 120, seg(t, 2.2, 3.4) * PI / 2)
    ang = seg(t, 3.4, 4.6) * PI / 2
    if ang > 0:
        c.save(); c.translate(0, by + 190); c.scale(1, math.sin(ang)); c.translate(0, -(by + 190))
        palm(c, 1120, by + 190, 1.1, "#6a4424", "#4f8a44", sway=math.sin(t * 2))
        palm(c, 1520, by + 190, 1.0, "#6a4424", "#5d9a50", sway=math.sin(t * 2 + 1))
        c.restore()
    fa = seg(t, 5.0, 6.0)
    if fa > 0:
        fx = lerp(1380, 1250, seg(t, 5.5, 9.0))
        figure(c, fx, by + 240, 0.95, "#f6f1e4", turban="#fbf8f0", nur=True, outline="#3a2614", alpha=fa,
               step=t * 5 if 5.5 < t < 9 else None, flip=True)
    m = seg(t, 6.5, 7.5)
    c.new_path(); c.move_to(1580, 330); c.line_to(1580, 330 + 120 * m); col(c, "#3a2614"); c.set_line_width(2); c.stroke()
    if m > 0:
        crescent(c, 1580, 330 + 160 * m, 36, "#e8c060", m)
    c.restore()


def s20_post(img, t, st):
    return vignette(img, 0.4)


def _none(c, t, st):
    pass


STYLES = [
    ("neon_kandil", s15_setup, s15_draw, s15_post),
    ("riso_baski", s16_setup, _none, s16_post),
    ("harita_rota", s17_setup, s17_draw, s17_post),
    ("origami", s18_setup, s18_draw, None),
    ("ebru", s19_setup, _none, s19_post),
    ("popup_kitap", s20_setup, s20_draw, s20_post),
]
