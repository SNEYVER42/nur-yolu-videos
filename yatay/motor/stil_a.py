"""Stil 1-7."""
from k import *

INK = "#3a2614"


# 1 ─ Parşömen kıssa (referans: kalbiminhikayesi) ─────────────────────────
def s1_setup():
    return {"bg": paper("#ead4a6", seed=11, var=0.18, burn=0.55)}


def s1_draw(c, t, st):
    z = 1 + 0.03 * t / DUR
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-W / 2, -H / 2)
    paint_img(c, st["bg"])
    rgrad(c, 1480, 640, 260, "#fff4d0", a0=0.75)
    # süs çizgisi
    c.set_line_width(2.5)
    col(c, "#6b4a28", 0.8)
    c.move_to(760, 250); c.line_to(925, 250); c.stroke()
    c.move_to(995, 250); c.line_to(1160, 250); c.stroke()
    c.move_to(925, 250); c.curve_to(940, 230, 955, 232, 960, 250); c.curve_to(965, 268, 982, 268, 995, 250); c.stroke()
    words_in(c, "Bir gece, Hira Dağı'nda…", W / 2, 375, 74, INK, t, 0.5)
    words_in(c, "tek bir kelime yankılandı: “Oku!”", W / 2, 470, 66, INK, t, 4.0)
    hills(c, -50, W + 50, 780, 60, 3, "#cdb07c", a=0.6)
    c.new_path()
    mountain_path(c, 1480, 900, 820, 330, seed=5, jag=0.45, n=11)
    col(c, "#8d6b45"); c.fill()
    poly(c, [(1480, 600), (1890, 900), (1560, 900)]); col(c, "#6f5233", 0.55); c.fill()
    c.save(); c.translate(1500, 795); c.scale(1.5, 1); c.arc(0, 0, 34, 0, 2 * PI); c.restore()
    col(c, "#2a1a0e"); c.fill()
    u = seg(t, 6.0, 8.5)
    if u > 0:
        c.rectangle(1488 - 30 * u, 0, 60 * u, 795)
        col(c, "#fffbe8", 0.35 * u); c.fill()
        rgrad(c, 1500, 795, 180, "#fff8e0", a0=0.8 * u)
    hills(c, -50, W + 50, 930, 50, 8, "#b8945f")
    for x in (180, 330, 1830):
        palm(c, x, 945, 0.9, "#5a3e24", "#6e7d3c", sway=math.sin(t * 1.3 + x))
    c.new_path()
    c.rectangle(0, 990, W, 100)
    col(c, "#a7824f"); c.fill()
    fx = lerp(420, 1180, ease(t / 8.5))
    figure(c, fx, 1010, 1.15, "#f3ece0", turban="#fbf8f0", nur=True, step=t * 5.5 if t < 8.5 else None, outline=INK)
    for i in range(3):
        bx = (t * 70 + i * 45) % (W + 300) - 150
        by = 600 - i * 18 + math.sin(t * 2 + i) * 6
        fl = math.sin(t * 9 + i) * 8
        c.move_to(bx - 14, by - fl); c.line_to(bx, by); c.line_to(bx + 14, by - fl)
        col(c, INK, 0.7); c.set_line_width(2.5); c.stroke()
    c.restore()


def s1_post(img, t, st):
    return grain(vignette(img, 0.25), 5, int(t * 30))


# 2 ─ Lotte Reiniger siluet (Prens Ahmed'in Maceraları, 1926) ─────────────
def curl(c, x, y, r, d=1):
    c.move_to(x, y)
    for a in range(12):
        c.line_to(x + d * r * (1 - a / 12) * math.cos(a * 0.55), y - r * (1 - a / 12) * math.sin(a * 0.55))


def s2_setup():
    return {}


def s2_draw(c, t, st):
    lgrad(c, [(0, "#0d3346"), (0.5, "#2f6f6c"), (0.75, "#d9893a"), (1, "#f3c46c")])
    rgrad(c, 1420, 330, 330, "#fff3c8", a0=0.35)
    c.arc(1420, 330, 115, 0, 2 * PI); col(c, "#fff1cc"); c.fill()
    stars(c, t, 60, 4, "#fdf4d8", ymax=0.4)
    off = -t * 14
    hills(c, -200 + off, W + 400 + off, 760, 90, 21, "#000000", a=0.35, n=10)
    for i in range(4):
        x = lerp(1700, 380, t / DUR) + i * 300
        stp = t * 4.2 + i
        camel(c, x, 812, 0.85, "#0b0806", flip=True, step=stp)
        bob = math.sin(stp * 2) * 3
        figure(c, x + 8, 812 - 128 + bob, 0.56, None, mono="#0b0806", flip=True)
        if i == 0:
            nur_head(c, x + 8 - 2 * 0.56, 812 - 128 + bob - 192 * 0.56, 42)
    c.new_path()
    c.rectangle(0, 810, W, 300); col(c, "#0b0806"); c.fill()
    off = -t * 30
    c.set_line_width(5); col(c, "#0b0806")
    for i in range(16):
        curl(c, -150 + off + i * 160, 812, 30, 1 if i % 2 else -1); c.stroke()
    hills(c, -200 - t * 60, W + 800 - t * 60, 980, 90, 7, "#050403", n=10)
    for x, s, fl in ((90, 1.7, False), (1840, 1.9, True)):
        palm(c, x, 1090, s, "#050403", "#050403", sway=math.sin(t * 1.1 + x) * 0.6, lean=-0.1 if fl else 0.1)
    col(c, "#050403")
    for i in range(0, W + 60, 60):
        c.arc(i, 0, 46, 0, PI); c.fill()
        c.arc(i + 30, 40, 9, 0, 2 * PI); c.fill()
    c.rectangle(0, 0, W, 18); c.fill()


def s2_post(img, t, st):
    return grain(img, 4, int(t * 30))


# 3 ─ Gece düz vektör (referans: animasyonhikayee) ─────────────────────────
def s3_setup():
    return {}


def s3_draw(c, t, st):
    z = 1 + 0.06 * ease(t / DUR)
    c.save(); c.translate(W * 0.55, H * 0.7); c.scale(z, z); c.translate(-W * 0.55, -H * 0.7)
    lgrad(c, [(0, "#1d2257"), (0.7, "#5b5c9e"), (1, "#8a83c4")])
    stars(c, t, 80, 9, "#e9e6ff", ymax=0.5)
    crescent(c, 300, 170, 55, "#fff3c4")
    c.new_path()
    c.rectangle(0, 860, W, 220); col(c, "#5d5a86"); c.fill()
    for i in range(0, W, 120):
        c.rectangle(i + (60 if (i // 120) % 2 else 0), 900, 110, 4); col(c, "#4c4975"); c.fill()
    c.save(); c.translate(150, 860); c.scale(1, 2.6); c.arc(0, -120, 120, 0, 2 * PI); c.restore()
    col(c, "#2f6f73"); c.fill()
    c.rectangle(520, 170, 1500, 690); col(c, "#a8a2dc"); c.fill()
    poly(c, [(470, 175), (2040, 175), (2000, 110), (520, 110)]); col(c, "#8a2f3c"); c.fill()
    c.rectangle(470, 175, 1570, 14); col(c, "#5a1f2a"); c.fill()
    c.rectangle(520, 520, 1500, 340); col(c, "#d8d2ec"); c.fill()
    c.set_line_width(2); col(c, "#b9b1d6")
    for y in range(560, 860, 50):
        c.move_to(520, y); c.line_to(2020, y); c.stroke()
    c.rectangle(520, 505, 1500, 22); col(c, "#6a4a3a"); c.fill()
    for wx in (640, 1040, 1500):
        c.rectangle(wx, 250, 210, 210); col(c, "#2d2f6e"); c.fill()
        if wx == 1040:
            c.rectangle(wx + 5, 255, 200, 200); col(c, "#ffd98a", 0.25 + 0.1 * math.sin(t * 3)); c.fill()
        c.rectangle(wx, 250, 210, 210); col(c, "#5a3a32"); c.set_line_width(10); c.stroke()
        c.move_to(wx + 105, 250); c.line_to(wx + 105, 460); c.move_to(wx, 355); c.line_to(wx + 210, 355); c.set_line_width(5); c.stroke()
    dx, dw = 1180, 190
    op = seg(t, 6.2, 7.6)
    c.move_to(dx, 860); c.line_to(dx, 640); c.arc(dx + dw / 2, 640, dw / 2, PI, 2 * PI); c.line_to(dx + dw, 860); c.close_path()
    col(c, "#f0d8a0" if op > 0 else "#7a2f3c"); c.fill()
    if op > 0:
        rgrad(c, dx + dw / 2, 760, 320, "#ffe3a0", a0=0.5 * op)
        poly(c, [(dx, 860), (dx + dw, 860), (dx + dw + 140 * op, 1080), (dx - 140 * op, 1080)]); col(c, "#ffe6a8", 0.35 * op); c.fill()
        c.rectangle(dx, 640, dw * (1 - 0.85 * op), 220); col(c, "#7a2f3c"); c.fill()
    else:
        for yy in (690, 800):
            c.rectangle(dx + 15, yy, dw - 30, 8); col(c, "#3a1a20"); c.fill()
        c.arc(dx + 40, 760, 10, 0, 2 * PI); col(c, "#d9a536"); c.set_line_width(4); c.stroke()
    fl = 0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 7)
    rgrad(c, 1110, 600, 170, "#ffd77a", a0=0.55 * fl)
    c.rectangle(1092, 570, 36, 56); col(c, "#ffe08a"); c.fill()
    c.rectangle(1092, 570, 36, 56); col(c, "#2b2340"); c.set_line_width(4); c.stroke()
    c.move_to(1110, 520); c.line_to(1110, 570); c.stroke()
    c.rectangle(1500, 800, 70, 60); col(c, "#a8513a"); c.fill()
    for i in range(5):
        c.arc(1505 + i * 15, 790 - 10 * math.sin(i), 26, 0, 2 * PI); col(c, "#3f7a4a"); c.fill()
    fx = lerp(330, 1060, ease(t / 6.0))
    figure(c, fx, 880, 1.45, "#f4efe4", turban="#fbf8f0", nur=True, step=t * 5 if t < 6 else None, outline="#2b2340",
           arm=0.6 * seg(t, 5.8, 6.4))
    c.restore()


# 4 ─ Kum animasyonu (ışıklı masa) ──────────────────────────────────────────
def s4_setup():
    def scene(c):
        c.move_to(120, 820); c.curve_to(600, 800, 1300, 800, 1800, 820)
        c.rectangle(820, 520, 280, 300)
        c.move_to(820, 610); c.line_to(1100, 610)
        c.move_to(1100, 520); c.line_to(1180, 490); c.line_to(1180, 790); c.line_to(1100, 820)
        c.move_to(820, 520); c.line_to(900, 490); c.line_to(1180, 490)
        for k_ in range(5):
            r = 330 + k_ * 70
            c.new_sub_path(); c.save(); c.translate(960, 830); c.scale(1, 0.22); c.arc(0, 0, r, 0, 2 * PI); c.restore()
        for mx in (300, 1620):
            c.rectangle(mx - 18, 380, 36, 440)
            c.move_to(mx - 24, 380); c.line_to(mx, 300); c.line_to(mx + 24, 380)
        c.new_sub_path(); c.arc(1560, 180, 70, PI * 0.3, PI * 1.6)
        c.curve_to(1530, 150, 1540, 230, 1600, 250)
    return {"paths": flatten(scene), "n": noise(41, [2, 1]), "n2": noise(42, [40, 9])}


def s4_draw(c, t, st):
    lgrad(c, [(0, "#120b06"), (1, "#120b06")])
    rgrad(c, 960, 560, 1100, "#4a3018", a0=1.0, a1=0.0)
    u = seg(t, 0.2, 7.8)
    c.set_line_cap(1); c.set_line_join(1)
    for w_, a in ((26, 0.18), (14, 0.55), (6, 0.9)):
        c.new_path()
        c.set_line_width(w_)
        col(c, "#f6cf86", a)
        draw_on(c, st["paths"], u, stagger=0.75)
        c.stroke()
    r = random.Random(int(t * 10))
    for _ in range(int(60 * (1 - u)) + 20):
        c.arc(r.random() * W, r.random() * H, r.random() * 2.2, 0, 2 * PI); col(c, "#f6cf86", 0.5); c.fill()
    if t > 8:
        rgrad(c, 960, 640, 700, "#ffe6b0", a0=0.18 * seg(t, 8, 9.2))


def s4_post(img, t, st):
    lum = img[:, :, 2].astype(np.float32) / 255
    m = np.clip((lum - 0.3) / 0.5, 0, 1)
    g = 0.55 + 0.9 * st["n"] * (0.7 + 0.3 * st["n2"])
    out = img.astype(np.float32) * (1 - m[:, :, None] * (1 - g[:, :, None]))
    return grain(np.clip(out, 0, 255).astype(np.uint8), 8, int(t * 30))


# 5 ─ Tebeşir / kara tahta ─────────────────────────────────────────────────
def s5_setup():
    bg = paper("#2a4434", seed=5, var=0.22)
    n = noise(55, [90, 30])
    bg = np.clip(bg.astype(np.float32) + (n[:, :, None] - 0.5) * 30, 0, 255).astype(np.uint8)

    def scene(c):
        c.move_to(150, 860); c.line_to(1770, 860)
        c.rectangle(640, 640, 520, 220)
        c.new_sub_path(); c.arc(900, 640, 190, PI, 2 * PI)
        c.move_to(900, 450); c.line_to(900, 400)
        c.rectangle(1240, 330, 56, 530)
        c.move_to(1230, 330); c.line_to(1268, 230); c.line_to(1306, 330)
        c.rectangle(1225, 470, 86, 16)
        for ax in (720, 900, 1080):
            c.move_to(ax - 34, 860); c.line_to(ax - 34, 760); c.arc(ax, 760, 34, PI, 2 * PI); c.line_to(ax + 34, 860)
        c.move_to(330, 860); c.curve_to(330, 760, 360, 640, 400, 560)
        for k_ in range(6):
            a = -PI / 2 + (k_ - 2.5) * 0.5
            c.move_to(400, 560)
            dx = math.cos(a) * 1.6
            c.curve_to(400 + dx * 40, 520, 400 + dx * 95, 535, 400 + dx * 120, 600 + abs(k_ - 2.5) * 12)
    return {"bg": bg, "paths": flatten(scene), "n": noise(56, [2, 1])}


def s5_draw(c, t, st):
    paint_img(c, st["bg"])
    c.set_line_cap(1); c.set_line_join(1)
    u = seg(t, 0.2, 8.4)
    for w_, a, dx in ((9, 0.25, 2.0), (4.5, 0.85, 0.0)):
        c.save(); c.translate(dx, dx * 0.6)
        c.new_path(); c.set_line_width(w_); col(c, "#f3f1e6", a)
        draw_on(c, st["paths"], u, stagger=0.7); c.stroke()
        c.restore()
    w_ = seg(t, 6.0, 8.6)
    if w_ > 0:
        c.save(); c.rectangle(0, 900, 560 + 820 * w_, 180); c.clip()
        text(c, "Medine · 622", 960, 1010, 104, "#f3f1e6", family="Comic Relief", a=0.85)
        c.restore()
    r = random.Random(3)
    for i in range(40):
        x = r.random() * W
        y = (r.random() * H + t * 30 * (0.5 + r.random())) % H
        c.arc(x, y, 1.6, 0, 2 * PI); col(c, "#ffffff", 0.25); c.fill()


def s5_post(img, t, st):
    lum = img.mean(axis=2) / 255
    m = np.clip((lum - 0.35) / 0.4, 0, 1)
    g = 0.45 + 0.8 * st["n"]
    out = img.astype(np.float32) * (1 - m[:, :, None] * (1 - g[:, :, None]))
    return vignette(np.clip(out, 0, 255).astype(np.uint8), 0.3)


# 6 ─ İznik çinisi ─────────────────────────────────────────────────────────
COB, TUR, COR, GRN = "#1f4e9c", "#2aa3a3", "#c8402e", "#3c8a5a"


def rosette(c, x, y, r, rot):
    for k_ in range(8):
        a = rot + k_ * PI / 4
        c.save(); c.translate(x + math.cos(a) * r * 0.55, y + math.sin(a) * r * 0.55); c.rotate(a)
        c.scale(1, 0.45); c.arc(0, 0, r * 0.45, 0, 2 * PI); c.restore()
        col(c, TUR if k_ % 2 else COB); c.fill()
    c.arc(x, y, r * 0.3, 0, 2 * PI); col(c, COR); c.fill()
    c.arc(x, y, r * 0.12, 0, 2 * PI); col(c, "#f4f1e8"); c.fill()


def tulip(c, x, y, s, u, lean, hcol):
    if u <= 0:
        return
    top = (x + lean * 60 * s, y - 420 * s * u)
    c.move_to(x, y); c.curve_to(x, y - 150 * s * u, top[0] - lean * 40 * s, top[1] + 120 * s * u, *top)
    c.set_line_width(7 * s); col(c, GRN); c.stroke()
    for sd in (-1, 1):
        c.move_to(x, y - 40 * s * u)
        c.curve_to(x + sd * 120 * s * u, y - 120 * s * u, x + sd * 150 * s * u, y - 260 * s * u, x + sd * 90 * s * u, y - 330 * s * u)
        c.curve_to(x + sd * 80 * s * u, y - 220 * s * u, x + sd * 40 * s * u, y - 120 * s * u, x, y - 60 * s * u)
        col(c, GRN); c.fill()
    b = seg(u, 0.75, 1.0)
    if b > 0:
        c.save(); c.translate(*top); c.scale(b, b)
        for k_, (dx, hh) in enumerate(((-34, 90), (0, 120), (34, 90))):
            c.move_to(dx * s - 22 * s, 0); c.curve_to(dx * s - 30 * s, -hh * 0.6 * s, dx * s - 6 * s, -hh * s, dx * s, -hh * s - 10 * s)
            c.curve_to(dx * s + 6 * s, -hh * s, dx * s + 30 * s, -hh * 0.6 * s, dx * s + 22 * s, 0); c.close_path()
            col(c, hcol if k_ != 1 else COB); c.fill()
        c.restore()


def s6_setup():
    return {"bg": paper("#f3efe4", seed=61, var=0.05)}


def s6_draw(c, t, st):
    paint_img(c, st["bg"])
    c.set_line_width(2); col(c, "#d9d2c0")
    for x in range(0, W, 180):
        c.move_to(x, 0); c.line_to(x, H); c.stroke()
    for y in range(0, H, 180):
        c.move_to(0, y); c.line_to(W, y); c.stroke()
    for y0 in (0, H - 150):
        c.rectangle(0, y0, W, 150); col(c, COB); c.fill()
        c.rectangle(0, y0 + (138 if y0 == 0 else 0), W, 12); col(c, COR); c.fill()
        sh = (t * 25) % 180 * (1 if y0 else -1)
        for i in range(-1, 13):
            rosette(c, i * 180 + 90 + sh, y0 + 70, 62, t * 0.3 + i)
    dome_mosque(c, 960, 820, 1.25, COB, dome=TUR, arch="#ffffff")
    c.rectangle(0, 820, W, 110); col(c, COB, 0.08); c.fill()
    for i, (x, lean, hc, d) in enumerate(((360, -0.4, COR, 0.0), (560, 0.3, TUR, 0.6), (1360, -0.3, TUR, 0.3), (1560, 0.4, COR, 0.9))):
        tulip(c, x, 930, 0.95, seg(t, 0.4 + d, 5.5 + d), lean + 0.05 * math.sin(t * 1.5 + i), hc)
    for x in (130, 1790):
        rosette(c, x, 560, 80 * seg(t, 5, 7), t * 0.5)


def s6_post(img, t, st):
    sh = int((t / DUR) * (W + 800)) - 400
    out = img.astype(np.int16)
    x0, x1 = max(0, sh - 120), min(W, sh + 120)
    if x1 > x0:
        out[:, x0:x1] += 22
    return np.clip(out, 0, 255).astype(np.uint8)


# 7 ─ Kâğıt kesim katmanlar (Büyük Yeşil Duvar tarzı) ──────────────────────
def s7_setup():
    return {"tex": (0.9 + 0.12 * noise(71, [200, 30, 4]))[:, :, None]}


def layer(c, x0, base, amp, seed, h, n=9):
    for dx, dy, a in ((10, 12, 0.18), (5, 6, 0.14)):
        c.save(); c.translate(dx, dy); hills(c, x0, x0 + W + 1200, base, amp, seed, "#000000", n=n, a=a); c.restore()
    hills(c, x0, x0 + W + 1200, base, amp, seed, h, n=n)


def s7_draw(c, t, st):
    lgrad(c, [(0, "#f9e2b0"), (1, "#f4b46a")])
    c.arc(1308 - t * 6, 340, 140, 0, 2 * PI); col(c, "#000000", 0.18); c.fill()
    c.arc(1300 - t * 6, 330, 140, 0, 2 * PI); col(c, "#fde9b8"); c.fill()
    for b, amp, sd, h_, sp in ((620, 120, 1, "#efa860", 8), (700, 110, 2, "#e48a46", 16), (790, 90, 3, "#c96f3a", 26)):
        layer(c, -200 - t * sp, b, amp, sd, h_)
    x3 = -200 - t * 40
    for i in range(6):
        palm(c, x3 + 120 + i * 330, 880, 0.95 + 0.1 * (i % 2), "#6b4a2a", "#5d8f45", sway=math.sin(t + i))
    for i in range(3):
        cx = 1500 - t * 55 + i * 190
        c.save(); c.translate(7, 8); camel(c, cx, 905, 0.55, "#000000", flip=True, step=t * 5 + i, a=0.2); c.restore()
        camel(c, cx, 905, 0.55, "#7a4a28", flip=True, step=t * 5 + i)
    layer(c, -200 - t * 60, 905, 50, 5, "#7aa55a")
    layer(c, -200 - t * 90, 1000, 60, 6, "#3f7a46")
    for i in range(4):
        bx, by = (W + 100) - ((t * 90 + i * 70) % (W + 300)), 260 + i * 20
        f = math.sin(t * 8 + i) * 10
        poly(c, [(bx - 18, by - f), (bx, by), (bx + 18, by - f), (bx, by + 5)]); col(c, "#7a4a28"); c.fill()


def s7_post(img, t, st):
    return np.clip(img * st["tex"], 0, 255).astype(np.uint8)


STYLES = [
    ("parsomen_kissa", s1_setup, s1_draw, s1_post),
    ("reiniger_siluet", s2_setup, s2_draw, s2_post),
    ("gece_duz_vektor", s3_setup, s3_draw, None),
    ("kum_animasyonu", s4_setup, s4_draw, s4_post),
    ("tebesir_tahta", s5_setup, s5_draw, s5_post),
    ("iznik_cini", s6_setup, s6_draw, s6_post),
    ("kagit_katman", s7_setup, s7_draw, s7_post),
]
