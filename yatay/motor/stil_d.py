"""Stil 21-30 (ikinci set)."""
from k import *


def mask_of(fn, w=W, h=H):
    s = cairo.ImageSurface(cairo.FORMAT_A8, w, h)
    c = cairo.Context(s)
    c.set_source_rgba(0, 0, 0, 1)
    fn(c)
    s.flush()
    return np.ndarray((h, s.get_stride()), np.uint8, s.get_data())[:, :w].astype(np.float32) / 255


# 21 ─ Kalın konturlu çizgi roman (sıcak, cel gölgeli, konuşma balonu) ─────
OUT = "#1a120c"


def toon(c, path_fn, fill, shade=None, lw=7, sx=0.0):
    """Kalın konturlu cel-shading: dolgu, sağ yarıya gölge, kontur."""
    c.new_path(); path_fn(c); col(c, fill); c.fill_preserve()
    if shade:
        c.save(); c.clip(); x1, y1, x2, y2 = c.clip_extents()
        c.new_path(); c.rectangle((x1 + x2) / 2 + sx, y1, x2, y2 - y1); col(c, shade); c.fill(); c.restore()
    c.new_path(); path_fn(c); col(c, OUT); c.set_line_width(lw); c.set_line_join(1); c.stroke()


def s21_setup():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    return {"dots": ((np.sin(xx * 0.55) * np.sin(yy * 0.55)) > 0.55).astype(np.float32)}


def s21_draw(c, t, st):
    z = 1 + 0.07 * ease(t / DUR)
    c.save(); c.translate(W / 2, H * 0.6); c.scale(z, z); c.translate(-W / 2, -H * 0.6)
    lgrad(c, [(0, "#7fd0e6"), (1, "#e9f6f0")])
    for k_ in range(14):
        a = k_ * PI / 7 + t * 0.05
        poly(c, [(1500, 260), (1500 + math.cos(a) * 1500, 260 + math.sin(a) * 1500), (1500 + math.cos(a + 0.1) * 1500, 260 + math.sin(a + 0.1) * 1500)])
        col(c, "#ffffff", 0.12); c.fill()
    toon(c, lambda c: c.arc(1500, 260, 90, 0, 2 * PI), "#ffd34d", "#f2b630", 6)
    toon(c, lambda c: hills(c, -80, W + 80, 720, 70, 2, n=6), "#e7c48a", "#d4ab6c", 6)
    for x, w_, h_, wc in ((240, 260, 230, "#f0d2a0"), (1700, 300, 260, "#e8c08a")):
        toon(c, lambda c, x=x, w_=w_, h_=h_: c.rectangle(x - w_ / 2, 760 - h_, w_, h_), wc, "#d8a86e", 6)
        toon(c, lambda c, x=x, h_=h_: c.rectangle(x - 30, 760 - h_ * 0.45, 60, h_ * 0.45), "#7a4a2a", None, 5)
    toon(c, lambda c: c.rectangle(-20, 760, W + 40, 340), "#d9b98a", "#c9a676", 6)

    def trunk(c):
        c.move_to(900, 770); c.curve_to(880, 600, 930, 520, 905, 420); c.line_to(985, 420); c.curve_to(965, 520, 1010, 600, 1000, 770); c.close_path()
    toon(c, trunk, "#8a5a36", "#6e4428", 7)
    for i, (bx, by, r) in enumerate(((760, 330, 150), (950, 230, 190), (1150, 330, 160), (860, 140, 130), (1060, 120, 140))):
        toon(c, lambda c, bx=bx, by=by, r=r, i=i: c.arc(bx + 6 * math.sin(t * 1.2 + i), by, r, 0, 2 * PI), "#6fb04a", "#4f8f36", 7, sx=-r * 0.2)
    for i, (x, robe, flip) in enumerate(((560, "#c8402e", False), (1330, "#2f6fb0", True), (1500, "#3c8a4a", True))):
        figure(c, x, 1010 + math.sin(t * 2 + i) * 3, 1.55, robe, turban="#f6efe0", skin="#e9b98c", beard="#3a2416", outline=OUT, flip=flip, sash="#f2c24a")
    figure(c, 960, 1020, 1.7, "#fbf7ee", turban="#fffdf6", nur=True, outline=OUT, arm=0.2)
    u = seg(t, 2.0, 2.5)
    if u > 0:
        sc = 0.6 + 0.4 * ease(u)
        c.save(); c.translate(1330, 360); c.scale(sc, sc)
        c.new_path(); c.save(); c.scale(1.6, 1); c.arc(0, 0, 170, 0, 2 * PI); c.restore()
        col(c, "#ffffff"); c.fill_preserve(); col(c, OUT); c.set_line_width(7); c.stroke()
        c.new_path(); poly(c, [(-80, 130), (-150, 260), (-20, 150)]); col(c, "#ffffff"); c.fill_preserve(); col(c, OUT); c.stroke()
        c.new_path(); c.rectangle(-84, 120, 76, 36); col(c, "#ffffff"); c.fill()
        text(c, "Emanetini ona bırak,", 0, -20, 40, OUT, family="Archivo Black", bold=False)
        text(c, "o el-Emin'dir!", 0, 48, 50, "#c8402e", family="Archivo Black", bold=False)
        c.restore()
    c.restore()


def s21_post(img, t, st):
    lum = img.mean(axis=2)
    m = ((lum > 60) & (lum < 150)).astype(np.float32) * st["dots"] * 0.18
    return np.clip(img * (1 - m[:, :, None]), 0, 255).astype(np.uint8)


# 22 ─ Sinematik siluet: letterbox, gün doğumu, ışık hüzmeleri, toz ─────────
def s22_setup():
    return {}


def s22_draw(c, t, st):
    lgrad(c, [(0, "#1d3a52"), (0.45, "#e08a4a"), (0.62, "#ffd08a"), (1, "#3a2418")])
    sx, sy = 1180, 640 - 40 * t / DUR
    rgrad(c, sx, sy, 520, "#fff2c8", a0=0.85)
    for k_ in range(18):
        a = k_ * PI / 9 + 0.03 * t
        g = cairo.LinearGradient(sx, sy, sx + math.cos(a) * 1500, sy + math.sin(a) * 1500)
        g.add_color_stop_rgba(0, 1, 0.92, 0.7, 0.22); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
        c.new_path(); poly(c, [(sx, sy), (sx + math.cos(a - 0.035) * 1500, sy + math.sin(a - 0.035) * 1500), (sx + math.cos(a + 0.035) * 1500, sy + math.sin(a + 0.035) * 1500)])
        c.set_source(g); c.fill()
    off = t * 12
    hills(c, -100 - off, W + 300 - off, 690, 60, 31, "#3a2216", n=7)
    hills(c, -100 - off * 2, W + 400 - off * 2, 800, 90, 32, "#140a06", n=6)
    x = 760 + t * 9
    figure(c, x, 735, 1.35, None, mono="#0c0604")
    for k_ in range(5):
        yy = 735 - 8 - k_ * 18
        w = 30 + 14 * math.sin(t * 3 + k_)
        c.new_path(); poly(c, [(x - 40, yy), (x - 40 - w, yy - 6 + 4 * math.sin(t * 5 + k_)), (x - 40, yy - 14)]); col(c, "#0c0604"); c.fill()
    nur_head(c, x + 2 * 1.35, 735 - 192 * 1.35, 60, 0.9)
    r = random.Random(22)
    for i in range(90):
        px = (r.random() * W + t * (10 + r.random() * 30)) % W
        py = (r.random() * H + math.sin(t * 0.7 + i) * 20) % H
        c.arc(px, py, r.random() * 2.5 + 0.5, 0, 2 * PI); col(c, "#ffe8b8", 0.25 + 0.3 * r.random()); c.fill()
    g = cairo.LinearGradient(0, sy, W, sy)
    g.add_color_stop_rgba(0, 1, 0.8, 0.5, 0); g.add_color_stop_rgba(sx / W, 1, 0.95, 0.8, 0.55); g.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
    c.rectangle(0, sy - 3, W, 6); c.set_source(g); c.fill()
    c.rectangle(0, 0, W, 132); c.rectangle(0, H - 132, W, 132); col(c, "#000000"); c.fill()


def s22_post(img, t, st):
    img = glow(img, 0.35, 40)
    f = img.astype(np.float32)
    f[:, :, 0] *= 1.08; f[:, :, 2] *= 1.04
    return grain(np.clip(f, 0, 255).astype(np.uint8), 6, int(t * 30))


# 23 ─ Duotone "mavi saat" ─────────────────────────────────────────────────
def s23_setup():
    lut = np.zeros((256, 1, 3), np.uint8)
    dark, mid, light = np.array([60, 20, 8]), np.array([170, 90, 30]), np.array([255, 236, 200])
    for i in range(256):
        u = i / 255
        lut[i, 0] = (dark + (mid - dark) * (u / 0.5)) if u < 0.5 else (mid + (light - mid) * ((u - 0.5) / 0.5))
    return {"lut": lut}


def s23_draw(c, t, st):
    off = t * 22
    lgrad(c, [(0, "#101010"), (1, "#4a4a4a")])
    stars(c, t, 120, 23, "#ffffff", ymax=0.6, rmax=2.4)
    c.arc(400, 230, 80, 0, 2 * PI); col(c, "#f4f4f4"); c.fill()
    rgrad(c, 400, 230, 260, "#ffffff", a0=0.25)
    hills(c, -200 - off * 0.4, W + 300, 640, 90, 4, "#2a2a2a", n=8)
    for i in range(16):
        x = -100 + i * 150 - off
        h_ = 120 + (i * 53) % 110
        house(c, x, 900, 130, h_, "#3a3a3a", dark="#1c1c1c", win=False, door=False)
        on = seg(t, 1 + (i * 0.37) % 6, 1.4 + (i * 0.37) % 6)
        for wy in (0.35, 0.65):
            c.rectangle(x - 18, 900 - h_ * (1 - wy) - 14, 36, 28); col(c, "#e8e8e8" if on > 0.5 else "#202020"); c.fill()
            if on > 0.5:
                rgrad(c, x, 900 - h_ * (1 - wy), 70, "#ffffff", a0=0.2)
    for i in range(6):
        palm(c, -50 + i * 380 - off * 1.4, 960, 1.2, "#151515", "#1c1c1c", sway=math.sin(t + i))
    c.rectangle(0, 940, W, 200); col(c, "#0e0e0e"); c.fill()
    figure(c, 300 + t * 70, 1000, 1.1, "#d0d0d0", turban="#e8e8e8", nur=True, step=t * 5)


def s23_post(img, t, st):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return grain(cv2.LUT(cv2.merge([g, g, g]), st["lut"]), 7, int(t * 30))


# 24 ─ Emevi altın mozaiği (insan figürü yok — Şam Emevi Camii geleneği) ───
def s24_setup():
    T = 14
    r = np.random.default_rng(24)
    return {"T": T, "jit": r.random((H // T + 2, W // T + 2)).astype(np.float32), "ph": r.random((H // T + 2, W // T + 2)).astype(np.float32) * 6.28}


def tree_lush(c, x, y, s, t, i):
    c.rectangle(x - 10 * s, y - 220 * s, 20 * s, 220 * s); col(c, "#6a4a2a"); c.fill()
    for k_ in range(7):
        a = k_ * 0.9 + i
        c.arc(x + math.cos(a) * 60 * s, y - 260 * s + math.sin(a * 1.3) * 60 * s + math.sin(t + k_) * 3, 70 * s, 0, 2 * PI)
        col(c, ["#2f6a3a", "#3f8a4a", "#5aa85a", "#24543a"][k_ % 4]); c.fill()


def s24_draw(c, t, st):
    off = t * 18
    lgrad(c, [(0, "#d9a83a"), (1, "#f0c860")])
    c.rectangle(0, 760, W, 320); col(c, "#3f7a8a"); c.fill()
    for k_ in range(6):
        c.new_path(); c.move_to(0, 800 + k_ * 45)
        for x in range(0, W + 60, 60):
            c.line_to(x, 800 + k_ * 45 + 10 * math.sin(x / 90 - t * 2 + k_))
        col(c, "#8ac0c8"); c.set_line_width(8); c.stroke()
    for i in range(7):
        bx = 200 + i * 360 - off
        h_ = 260 + (i % 3) * 60
        c.rectangle(bx - 90, 760 - h_, 180, h_); col(c, "#e8e0d0"); c.fill()
        poly(c, [(bx - 110, 760 - h_), (bx, 760 - h_ - 90), (bx + 110, 760 - h_)]); col(c, "#8a3a2a"); c.fill()
        for k_ in range(3):
            ax = bx - 60 + k_ * 60
            c.move_to(ax - 18, 760); c.line_to(ax - 18, 700); c.arc(ax, 700, 18, PI, 2 * PI); c.line_to(ax + 18, 760); c.close_path()
            col(c, "#2a3a5a"); c.fill()
        tree_lush(c, bx + 180, 780, 1.0 + 0.2 * (i % 2), t, i)


def s24_post(img, t, st):
    T = st["T"]
    sm = cv2.resize(img, (W // T, H // T), interpolation=cv2.INTER_AREA).astype(np.float32)
    jit, ph = st["jit"][:H // T, :W // T], st["ph"][:H // T, :W // T]
    b, g, r = sm[:, :, 0], sm[:, :, 1], sm[:, :, 2]
    gold = ((r > 180) & (g > 130) & (b < 120)).astype(np.float32)
    sh = 0.86 + 0.2 * jit + gold * 0.18 * np.sin(t * 2.2 + ph)
    sm = np.clip(sm * sh[:, :, None], 0, 255)
    big = cv2.resize(sm.astype(np.uint8), (W // T * T, H // T * T), interpolation=cv2.INTER_NEAREST)
    big[::T, :] = (big[::T, :] * 0.45).astype(np.uint8)
    big[:, ::T] = (big[:, ::T] * 0.45).astype(np.uint8)
    out = np.zeros((H, W, 3), np.uint8)
    out[:big.shape[0], :big.shape[1]] = big
    return out


# 25 ─ Piksel sanat (16-bit, 320x180) ───────────────────────────────────────
PAL = np.array([[42, 26, 20], [70, 46, 36], [110, 74, 58], [76, 120, 196], [92, 176, 232], [160, 214, 246], [228, 240, 250],
                [44, 96, 60], [72, 150, 92], [40, 70, 150], [78, 120, 210], [140, 70, 120], [200, 120, 170], [120, 200, 255], [250, 250, 250], [24, 24, 40]], np.float32)


def s25_setup():
    return {}


def s25_draw(c, t, st):
    t = math.floor(t * 12) / 12
    c.save(); c.scale(6, 6)
    lgrad(c, [(0, "#3a2a6a"), (0.55, "#e07a5a"), (1, "#f4c87a")], y1=180, rect=(0, 0, 320, 180))
    c.arc(240, 60, 22, 0, 2 * PI); col(c, "#fff0b0"); c.fill()
    for i in range(30):
        c.rectangle((i * 37 + 11) % 320, (i * 23) % 60, 1, 1); col(c, "#ffffff", 0.6 + 0.4 * math.sin(t * 3 + i)); c.fill()
    for layer_, (base, amp, colh, sp) in enumerate(((110, 25, "#8a4a6a", 4), (130, 18, "#c46a4a", 9), (150, 12, "#e8a85a", 16))):
        o = t * sp
        c.new_path(); c.move_to(0, 180)
        for x in range(0, 330, 8):
            c.line_to(x, base - amp * (0.5 + 0.5 * math.sin((x + o) / 35 + layer_)))
        c.line_to(320, 180); c.close_path(); col(c, colh); c.fill()
    for i in range(4):
        palm(c, (i * 110 - t * 20) % 380 - 30, 160, 0.2, "#4a2a1a", "#2e6a3a", sway=0)
    c.rectangle(0, 158, 320, 22); col(c, "#b8783a"); c.fill()
    for i in range(3):
        camel(c, 210 + i * 34, 164, 0.13, "#3a2010", flip=True, step=t * 10 + i)
    figure(c, 150, 166, 0.2, "#f0f0f0", turban="#ffffff", nur=True, step=t * 10, flip=True)
    c.restore()


def s25_post(img, t, st):
    sm = cv2.resize(img, (320, 180), interpolation=cv2.INTER_AREA).astype(np.float32)
    d = ((sm[:, :, None, :] - PAL[None, None]) ** 2).sum(-1)
    q = PAL[d.argmin(-1)].astype(np.uint8)
    return cv2.resize(q, (W, H), interpolation=cv2.INTER_NEAREST)


# 26 ─ Kilim dokuma (satır satır dokunarak beliren motifler) ────────────────
KC = {"r": (40, 40, 160), "R": (30, 30, 110), "b": (110, 60, 30), "y": (40, 160, 220), "w": (215, 230, 238), "g": (70, 110, 60), "k": (30, 25, 25)}


def kilim_grid(cols=96, rows=54):
    g = np.full((rows, cols), "r", dtype="<U1")
    for y in range(rows):
        for x in range(cols):
            if y < 3 or y >= rows - 3 or x < 3 or x >= cols - 3:
                g[y, x] = "k"
            elif y < 9 or y >= rows - 9 or x < 9 or x >= cols - 9:
                g[y, x] = "y" if (x + y) % 12 in (0, 6) or (x - y) % 12 in (0, 6) else "b"
    for cx, cy, ch in ((24, 27, "w"), (48, 27, "y"), (72, 27, "w")):
        for y in range(rows):
            for x in range(cols):
                dd = abs(x - cx) + abs(y - cy)
                if 11 <= dd <= 13:
                    g[y, x] = "k"
                elif dd < 11:
                    g[y, x] = ch if dd % 4 < 2 else "R"
    for y in range(22, 33):
        for x in range(43, 54):
            g[y, x] = "y" if y in (25, 26) else "k"
    for cx in (24, 72):
        for y in range(20, 35):
            w_ = 3 if y < 26 else (5 if y < 30 else 2)
            for x in range(cx - w_, cx + w_ + 1):
                if g[y, x] != "k":
                    g[y, x] = "g"
    return g


def s26_setup():
    g = kilim_grid()
    rows, cols = g.shape
    cw, ch = W / cols, H / rows
    img = np.zeros((H, W, 3), np.uint8)
    for y in range(rows):
        for x in range(cols):
            img[int(y * ch):int((y + 1) * ch) + 1, int(x * cw):int((x + 1) * cw) + 1] = KC[g[y, x]]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    weave = 0.85 + 0.15 * np.sin(xx * 2 * PI / (cw / 2)) * np.sign(np.sin(yy * 2 * PI / ch))
    tex = 0.92 + 0.12 * noise(261, [3, 1])
    return {"full": np.clip(img * (weave * tex)[:, :, None], 0, 255).astype(np.uint8), "warp": paper("#e8e0cc", seed=262, var=0.08)}


def s26_post(img, t, st):
    u = seg(t, 0.3, 8.8)
    yline = int(H - u * H)
    out = st["warp"].copy()
    xs = np.arange(0, W, 10)
    out[:, xs] = (out[:, xs] * 0.8).astype(np.uint8)
    out[yline:] = st["full"][yline:]
    if u < 1:
        cv2.line(out, (0, yline), (W, yline), (60, 90, 200), 6, cv2.LINE_AA)
        bx = int((t * 900) % (2 * W))
        bx = bx if bx < W else 2 * W - bx
        cv2.ellipse(out, (bx, max(0, yline - 6)), (70, 12), 0, 0, 360, (80, 120, 170), -1, cv2.LINE_AA)
        cv2.rectangle(out, (0, max(0, yline - 40)), (W, max(0, yline - 30)), (90, 110, 130), -1)
    return out


# 27 ─ Linol baskı (siyah + kırmızı oyma) ──────────────────────────────────
def s27_setup():
    return {"paper": paper("#efe6d2", seed=272, var=0.06), "speck": (noise(271, [2, 1]) > 0.82).astype(np.float32)}


def gouge(c, cx, cy, r0, r1, n, a0, a1):
    for k_ in range(n):
        a = lerp(a0, a1, k_ / n)
        rr0 = r0 + 6 * math.sin(k_ * 3.1)
        c.move_to(cx + math.cos(a) * rr0, cy + math.sin(a) * rr0)
        c.curve_to(cx + math.cos(a + 0.02) * (rr0 + r1) / 2, cy + math.sin(a + 0.02) * (rr0 + r1) / 2,
                   cx + math.cos(a + 0.03) * r1, cy + math.sin(a + 0.03) * r1, cx + math.cos(a + 0.035) * r1, cy + math.sin(a + 0.035) * r1)


def s27_draw(c, t, st):
    paint_img(c, st["paper"])
    INKC, RED, PAP = "#141010", "#c0392b", "#efe6d2"
    c.rectangle(80, 60, W - 160, H - 120); col(c, INKC); c.fill()
    c.arc(1350, 330, 150, 0, 2 * PI); col(c, RED); c.fill()
    c.set_line_cap(1)
    c.new_path(); gouge(c, 1350, 330, 190, 600, 48, t * 0.1, t * 0.1 + 2 * PI); col(c, PAP); c.set_line_width(5); c.stroke()
    c.save(); c.new_path(); c.rectangle(80, 60, W - 160, H - 120); c.set_operator(cairo.OPERATOR_OVER)
    r = random.Random(27)
    for i in range(60):
        x, y = r.uniform(100, W - 100), r.uniform(80, 500)
        if math.dist((x, y), (1350, 330)) < 260:
            continue
        c.new_path(); c.move_to(x - 6, y); c.line_to(x + 6, y); c.move_to(x, y - 6); c.line_to(x, y + 6)
        col(c, PAP, 0.5 + 0.5 * math.sin(t * 2 + i)); c.set_line_width(3); c.stroke()
    c.restore()
    c.new_path(); mountain_path(c, 760, 1020, 1100, 560, seed=27, jag=0.4, n=9); col(c, INKC); c.fill_preserve()
    col(c, PAP); c.set_line_width(4); c.stroke()
    c.save(); c.new_path(); mountain_path(c, 760, 1020, 1100, 560, seed=27, jag=0.4, n=9); c.clip()
    c.new_path()
    for k_ in range(26):
        y = 520 + k_ * 20
        c.move_to(200, y)
        for x in range(200, 1400, 40):
            c.line_to(x, y + 8 * math.sin(x / 60 + k_))
    col(c, PAP); c.set_line_width(2.5); c.stroke()
    c.restore()
    c.new_path(); c.save(); c.translate(820, 720); c.scale(1.4, 1); c.arc(0, 0, 50, 0, 2 * PI); c.restore(); col(c, RED); c.fill()
    lu = seg(t, 2, 5)
    if lu > 0:
        c.new_path(); poly(c, [(800, 690), (840, 690), (900 + 80 * lu, 60), (740 - 80 * lu, 60)]); col(c, RED, 0.85); c.fill()
        c.new_path(); gouge(c, 820, 720, 60, 200, 22, -PI, 0); col(c, PAP, lu); c.set_line_width(4); c.stroke()
    c.rectangle(80, 1000, W - 160, 20); col(c, INKC); c.fill()
    fx = lerp(1700, 1250, seg(t, 3, 9))
    figure(c, fx, 1000, 1.0, PAP, turban=PAP, nur=True, outline=INKC, step=t * 5 if 3 < t < 9 else None, flip=True)
    u = seg(t, 0, 1.2)
    if u < 1:
        c.rectangle(W * u, 0, W, H); col(c, "#efe6d2"); c.fill()


def s27_post(img, t, st):
    dark = (img.mean(axis=2) < 60).astype(np.float32) * st["speck"]
    return np.clip(img.astype(np.float32) + dark[:, :, None] * 180, 0, 255).astype(np.uint8)


# 28 ─ İzometrik diorama (Medine) ───────────────────────────────────────────
def iso(x, y, z, ox=960, oy=430, s=1.0):
    return ox + (x - y) * 0.866 * s, oy + (x + y) * 0.5 * s - z * s


def iso_box(c, x, y, z, w, d, h, top, left, right):
    P = iso
    c.new_path(); poly(c, [P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + d, z + h), P(x, y + d, z + h)]); col(c, top); c.fill()
    c.new_path(); poly(c, [P(x, y + d, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x, y + d, z + h)]); col(c, left); c.fill()
    c.new_path(); poly(c, [P(x + w, y, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x + w, y, z + h)]); col(c, right); c.fill()


def s28_setup():
    return {}


def s28_draw(c, t, st):
    lgrad(c, [(0, "#bfe3ea"), (1, "#f6eedc")])
    for i in range(4):
        cx = (i * 600 + t * 40) % (W + 400) - 200
        c.new_path()
        for k_ in range(4):
            c.new_sub_path(); c.arc(cx + k_ * 50, 180 + i * 50 + (k_ % 2) * 15, 45, 0, 2 * PI)
        col(c, "#ffffff", 0.8); c.fill()
    c.save(); c.translate(0, 8 * math.sin(t * 0.8))
    iso_box(c, -420, -420, -160, 840, 840, 160, "#d9c08a", "#8a6a44", "#6e5236")
    c.new_path(); poly(c, [iso(-420, -40, 0), iso(420, -40, 0), iso(420, 40, 0), iso(-420, 40, 0)]); col(c, "#c9ae78"); c.fill()
    c.new_path(); poly(c, [iso(-40, -420, 0), iso(40, -420, 0), iso(40, 420, 0), iso(-40, 420, 0)]); col(c, "#c9ae78"); c.fill()
    iso_box(c, 80, 80, 0, 260, 260, 10, "#e8d8b4", "#b8a07a", "#a08a64")
    for px in (100, 200, 300):
        for py in (100, 200, 300):
            iso_box(c, px, py, 10, 10, 10, 70, "#8a6a44", "#6e5236", "#5a4228")
    nx, ny = iso(210, 300, 10)
    figure(c, nx, ny, 0.3, "#fbf7ee", turban="#fffdf6", nur=True)
    iso_box(c, 90, 90, 80, 250, 120, 12, "#6f9a4a", "#567a38", "#4a6a30")
    for (x, y, w, d, h) in ((-360, -360, 120, 100, 90), (-200, -380, 100, 120, 70), (-380, -180, 110, 110, 110), (-360, 120, 120, 100, 80),
                            (-180, 160, 100, 90, 60), (140, -380, 120, 110, 90), (300, -340, 90, 100, 120), (140, -200, 100, 100, 70)):
        iso_box(c, x, y, 0, w, d, h, "#f2e2c0", "#c9a878", "#b08e60")
        dx, dy = iso(x + w / 2, y + d, h * 0.35)
        c.rectangle(dx - 8, dy - 10, 16, 22); col(c, "#5a3a22"); c.fill()
    for (x, y) in ((-100, -100), (-260, 300), (330, 380), (380, 0), (-100, 330)):
        bx, by = iso(x, y, 0)
        palm(c, bx, by, 0.45, "#6a4424", "#3f8a44", sway=math.sin(t * 2 + x))
    for i in range(5):
        d_ = ((t * 0.08 + i * 0.2) % 1.0) * 700
        x, y = (-380 + d_, 0) if d_ < 320 else (-60, d_ - 320)
        px, py = iso(x, y + (i % 2) * 18 - 9, 0)
        figure(c, px, py, 0.22, ["#c8402e", "#2f6fb0", "#3c8a4a", "#b8862e", "#7a3a6e"][i], turban="#f4efe2", skin="#d9a77a", step=t * 8 + i)
    cx_, cy_ = iso(lerp(380, -300, (t * 0.06) % 1), -20, 0)
    camel(c, cx_, cy_, 0.18, "#b07a44", flip=True, step=t * 6)
    c.restore()


# 29 ─ Sumi-e (mürekkep fırça, pirinç kâğıdı, kırmızı mühür) ───────────────
def brush(c, pts, w0, w1, h, a=1.0):
    n = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        x2, y2 = pts[min(n - 1, i + 1)]
        x1, y1 = pts[max(0, i - 1)]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        w = lerp(w0, w1, i / max(1, n - 1)) * (0.75 + 0.25 * math.sin(i * 1.7))
        left.append((x - dy / L * w, y + dx / L * w)); right.append((x + dy / L * w, y - dx / L * w))
    c.new_path(); poly(c, left + right[::-1]); col(c, h, a); c.fill()


def s29_setup():
    return {"paper": paper("#f1ece0", seed=291, var=0.07, fiber=0.18)}


def s29_draw(c, t, st):
    paint_img(c, st["paper"])
    for i, (base, amp, a, sd) in enumerate(((560, 230, 0.18, 1), (680, 200, 0.3, 2), (800, 160, 0.5, 3))):
        g = cairo.LinearGradient(0, base - amp, 0, base + 120)
        g.add_color_stop_rgba(0, 0.1, 0.1, 0.12, a); g.add_color_stop_rgba(1, 0.1, 0.1, 0.12, 0)
        hills(c, -100 + i * 40 - t * 6 * (i + 1), W + 300, base, amp, 290 + sd, n=6); c.set_source(g); c.fill()
    for k_ in range(3):
        y = 600 + k_ * 70
        x = (t * (30 + k_ * 10) + k_ * 500) % (W + 800) - 400
        g = cairo.LinearGradient(x, 0, x + 700, 0)
        g.add_color_stop_rgba(0, 0.95, 0.93, 0.88, 0); g.add_color_stop_rgba(0.5, 0.95, 0.93, 0.88, 0.8); g.add_color_stop_rgba(1, 0.95, 0.93, 0.88, 0)
        c.rectangle(x, y, 700, 40); c.set_source(g); c.fill()
    u = seg(t, 0.8, 4.0)
    trunk = [(1320 + 30 * math.sin(k_ * 0.3) + k_ * 4, 1000 - k_ * 22) for k_ in range(int(28 * u) + 1)]
    if len(trunk) > 1:
        brush(c, trunk, 18, 9, "#1a1a1c")
    fu = seg(t, 3.6, 6.0)
    top = (1320 + 30 * math.sin(27 * 0.3) + 27 * 4, 1000 - 27 * 22)
    for j in range(7):
        a = -PI / 2 + (j - 3) * 0.5
        n = int(16 * cl(fu * 1.4 - j * 0.06)) + 1
        pts = [(top[0] + math.cos(a) * k_ * 14, top[1] + math.sin(a) * k_ * 9 + (k_ ** 2) * 0.55) for k_ in range(n)]
        if len(pts) > 1:
            brush(c, pts, 10, 2, "#1a1a1c", 0.9)
    cu = seg(t, 5.5, 7.5)
    if cu > 0:
        arc_pts = [(520 + math.cos(PI * 0.6 + k_ * 0.1) * 90, 240 + math.sin(PI * 0.6 + k_ * 0.1) * 90) for k_ in range(int(32 * cu) + 1)]
        if len(arc_pts) > 1:
            brush(c, arc_pts, 4, 14, "#1a1a1c")
    su = seg(t, 7.8, 8.4)
    if su > 0:
        c.save(); c.translate(1720, 920); c.rotate(-0.05); sc = 1.3 - 0.3 * su; c.scale(sc, sc)
        c.rectangle(-70, -70, 140, 140); col(c, "#b8322a", 0.9 * su); c.fill()
        c.rectangle(-58, -58, 116, 116); col(c, "#f1ece0", 0.9 * su); c.set_line_width(5); c.stroke()
        text(c, "SİY", 0, -6, 44, "#f1ece0", family="Anton", bold=False, a=su)
        text(c, "ER", 0, 42, 44, "#f1ece0", family="Anton", bold=False, a=su)
        c.restore()


def s29_post(img, t, st):
    return grain(img, 4, int(t * 30))


# 30 ─ Arkadan aydınlatmalı kâğıt fener kutusu ─────────────────────────────
def s30_setup():
    r = random.Random(30)
    holes = [(r.uniform(100, W - 100), r.uniform(60, 520), r.uniform(2, 5)) for _ in range(140)]
    return {"holes": holes, "tex": (0.9 + 0.12 * noise(301, [150, 20, 3]))[:, :, None]}


def s30_draw(c, t, st):
    fl = 0.9 + 0.1 * math.sin(t * 7.3) * math.sin(t * 3.1)
    lgrad(c, [(0, "#0b1230"), (1, "#141c40")])
    for x, y, r in st["holes"]:
        rgrad(c, x, y, r * 5, "#ffe2a0", a0=0.35 * fl)
        c.arc(x, y, r, 0, 2 * PI); col(c, "#fff4d0", fl); c.fill()
    rgrad(c, 1400, 230, 220, "#ffd88a", a0=0.4 * fl)
    crescent(c, 1400, 230, 90, "#fff0c0", fl)
    for i, (base, amp, h_, sd, sp) in enumerate(((560, 120, "#1c2a5a", 5, 4), (700, 100, "#16224a", 6, 9), (820, 80, "#0f1838", 7, 15), (930, 60, "#0a1028", 8, 24))):
        c.save(); c.translate(math.sin(t * 0.4) * sp, 0)
        g = cairo.LinearGradient(0, base - amp - 20, 0, base - amp + 30)
        g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.0); g.add_color_stop_rgba(0.5, 1, 0.8, 0.45, 0.55 * fl); g.add_color_stop_rgba(1, 1, 0.8, 0.45, 0)
        c.save(); c.translate(0, -6); hills(c, -100, W + 100, base, amp, sd, n=7); c.set_source(g); c.fill(); c.restore()
        hills(c, -100, W + 100, base, amp, sd, h_, n=7)
        if i == 2:
            for k_, x in enumerate(range(200, 1800, 170)):
                if 780 < x < 1140:
                    continue
                hh = 90 + (k_ * 37) % 70
                c.rectangle(x - 60, base - 40 - hh, 120, hh + 60); col(c, h_); c.fill()
                c.rectangle(x - 15, base - 40 - hh * 0.6, 30, 34); col(c, "#ffd88a", 0.9 * fl); c.fill()
                rgrad(c, x, base - 40 - hh * 0.6 + 17, 50, "#ffcf7a", a0=0.35 * fl)
            c.rectangle(860, base - 230, 200, 200); col(c, "#05070f"); c.fill()
            c.rectangle(860, base - 170, 200, 14); col(c, "#ffd88a", 0.95 * fl); c.fill()
            rgrad(c, 960, base - 160, 260, "#ffcf7a", a0=0.25 * fl)
        c.restore()


def s30_post(img, t, st):
    return glow(np.clip(img * st["tex"], 0, 255).astype(np.uint8), 0.5, 30)


def _none(c, t, st):
    pass


STYLES = [
    ("cizgi_roman", s21_setup, s21_draw, s21_post),
    ("sinematik_siluet", s22_setup, s22_draw, s22_post),
    ("duotone_mavi_saat", s23_setup, s23_draw, s23_post),
    ("emevi_mozaigi", s24_setup, s24_draw, s24_post),
    ("piksel_sanat", s25_setup, s25_draw, s25_post),
    ("kilim_dokuma", s26_setup, _none, s26_post),
    ("linol_baski", s27_setup, s27_draw, s27_post),
    ("izometrik_diorama", s28_setup, s28_draw, None),
    ("sumi_e_murekkep", s29_setup, s29_draw, s29_post),
    ("kagit_fener_kutusu", s30_setup, s30_draw, s30_post),
]
