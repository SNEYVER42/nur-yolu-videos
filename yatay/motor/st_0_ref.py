"""Referans videolardan 5 tarz (R1-R5) — yatay 1920x1080."""
from ek import *
from reg import maker

STYLES = []
sty = maker(STYLES)
CY = 1000  # alt altyazı çizgisi


def cam(c, z, cx=W / 2, cy=H / 2):
    c.translate(cx, cy)
    c.scale(z, z)
    c.translate(-cx, -cy)


# ---------------- R1: Retro düz karikatür (berber fıkrası) ----------------
def r1_setup():
    return {"tex": tex(101, 0.9, 1.03, (5, 2))}


def r1_post(img, t, st):
    return vignette(grain(mult(img, st["tex"]), 6, int(t * 12)), 0.3)


@sty("Ref · Retro Karikatür (Berber)", post=r1_post, setup=r1_setup)
def r1(c, t, st):
    c.save()
    cam(c, 1.0 + 0.08 * seg(t, 0, 10), 900, 450)
    box(c, 0, 0, W, 640, "#f1dfb9")
    for i in range(0, W, 40):
        box(c, i, 640, 38, 180, "#a9d3bd" if (i // 40) % 2 else "#9cc8b1")
    box(c, 0, 632, W, 12, "#c99a5b")
    for j in range(5):
        for i in range(20):
            box(c, i * 100, 820 + j * 55, 100, 55, "#2d2a2a" if (i + j) % 2 else "#e9e2d3")
    rr(c, 520, 70, 820, 420, 24)
    col(c, "#d4b07a")
    c.fill()
    rr(c, 542, 92, 776, 376, 16)
    col(c, "#f8ecd2")
    c.fill()
    for i, h_ in enumerate(["#c9a33a", "#7fb3a0", "#d98d5f", "#b7c46a", "#e0b25a", "#8db0c9", "#c9a33a", "#7fb3a0"]):
        rr(c, 120 + i * 60 + (1200 if i > 3 else 0), 500, 38, 90, 10)
        col(c, h_, 0.85)
        c.fill()
    box(c, 100, 590, 1720, 10, "#a77b46")
    circ(c, 200, 160, 64, "#fbf3e2")
    circ(c, 200, 160, 64)
    col(c, "#6b4a2c")
    c.set_line_width(7)
    c.stroke()
    a = t * 0.6
    line(c, [(200, 160), (200 + 40 * math.sin(a), 160 - 40 * math.cos(a))], "#3a2a20", 6)
    rr(c, 1640, 80, 130, 140, 10)
    col(c, "#fffaf0")
    c.fill()
    box(c, 1640, 80, 130, 36, "#c0392b")
    text(c, "12", 1705, 200, 70, "#2a2220", family="Montserrat")
    cx = 860
    rr(c, cx - 210, 640, 420, 280, 40)
    col(c, "#b8322a")
    c.fill()
    c.new_path()
    c.move_to(cx, 560)
    c.curve_to(cx - 210, 570, cx - 250, 820, cx - 230, 960)
    c.line_to(cx + 230, 960)
    c.curve_to(cx + 250, 820, cx + 210, 570, cx, 560)
    col(c, "#fbf8f1")
    c.fill_preserve()
    col(c, "#2a2220")
    c.set_line_width(6)
    c.stroke()
    for i in range(9):
        x = cx - 200 + i * 50
        line(c, [(x, 600 + abs(i - 4) * 8), (x - 10, 950)], "#c9c2b4", 5)
    sh = math.sin(t * 22) * 3 * seg(t, 5.5, 6)
    hx_, hy = cx + sh, 410
    tear = seg(t, 6.2, 7.2)
    head(c, hx_, hy, 140, "#f0c9a0", eye=blink(t), look=-0.3 if t > 6 else 0.2, mouth=2 if 6 < t < 8 else 0, brow=0.6 if t > 6 else 0, lw=7)
    for s in (-1, 1):
        ell(c, hx_ + s * 52, hy + 40, 56, 26, "#1f1a18", rot=s * 0.25)
    c.new_path()
    c.save()
    c.translate(hx_, hy - 92)
    c.scale(1.25, 0.55)
    c.arc(0, 0, 112, PI, 2 * PI)
    c.restore()
    col(c, "#4b4a52")
    c.fill()
    rr(c, hx_ - 150, hy - 100, 190, 26, 13)
    col(c, "#3a393f")
    c.fill()
    if tear > 0:
        ell(c, hx_ + 80, hy + 10 + tear * 50, 12, 18, "#6bb6e8")
    foam = 1 - seg(t, 2.5, 7)
    for i in range(7):
        circ(c, hx_ - 90 + (i % 4) * 20, hy + 60 + (i // 4) * 20, 16 * (0.4 + 0.6 * max(foam, 0.3)), "#ffffff")
    bx = 1230
    c.new_path()
    c.move_to(bx - 110, 960)
    c.curve_to(bx - 120, 700, bx - 90, 600, bx, 590)
    c.curve_to(bx + 90, 600, bx + 120, 700, bx + 110, 960)
    col(c, "#f7f4ee")
    c.fill_preserve()
    col(c, "#2a2220")
    c.set_line_width(6)
    c.stroke()
    poly(c, [(bx - 28, 600), (bx, 618), (bx + 28, 600), (bx + 28, 636), (bx, 618), (bx - 28, 636)])
    col(c, "#c0392b")
    c.fill()
    head(c, bx, 470, 100, "#f2cfab", eye=blink(t, 2), look=-0.8, mouth=1, lw=6)
    for s in (-1, 1):
        circ(c, bx + s * 34, 460, 26)
        col(c, "#2a2220")
        c.set_line_width(5)
        c.stroke()
        ell(c, bx + s * 95, 450, 22, 34, "#d9d6d2")
    sw = math.sin(t * 5) * 26
    ax, ay = bx - 200, 500 + sw
    line(c, [(bx - 70, 660), (bx - 150, 600), (ax, ay)], "#f7f4ee", 32)
    line(c, [(ax - 8, ay - 10), (ax - 60, ay - 36)], "#cfd6dc", 11)
    c.restore()
    cap(c, t, [(0.3, 1.8, "Bırak,"), (1.8, 3.6, "ben Erzurumluyum,"), (3.6, 5.6, "susuz tıraş et!"),
               (6.0, 7.8, "“Yav,” der,"), (7.8, 9.9, "bu tarafı bitir.")],
        CY, 60, "#ffffff", stroke="#2a2220", sw=12, hl="#ffd34d", hlw=("erzurumluyum", "susuz"))


# ---------------- R2: Kandil-kâğıt kıssa (yüzsüz figür + nur) ----------------
def r2_setup():
    return {"bg": paper("#e8dbbd", seed=202, var=0.14, burn=0.6, fiber=0.08)}


def r2_post(img, t, st):
    return vignette(grain(img, 5, int(t * 10)), 0.45)


def hooded(c, x, y, s, robe, ink="#4a3a2c", hand=0.0, seed=0, t=0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rr(c, -34, -150, 68, 150, 30)
    col(c, robe)
    c.fill_preserve()
    col(c, ink)
    c.set_line_width(3)
    c.stroke()
    r = random.Random(seed + int(t * 6))
    for i in range(7):
        yy = -120 + i * 17
        line(c, [(-26, yy + r.uniform(-3, 3)), (26, yy + 8 + r.uniform(-3, 3))], ink, 1.6, 0.55)
    circ(c, 0, -168, 24, "#efe4cc")
    circ(c, 0, -168, 24)
    col(c, ink)
    c.set_line_width(3)
    c.stroke()
    if hand > 0:
        line(c, [(22, -120), (40, -150 - 60 * hand)], ink, 12)
        line(c, [(22, -120), (40, -150 - 60 * hand)], robe, 7)
    c.restore()


@sty("Ref · Kandil-Kâğıt Kıssa", post=r2_post, setup=r2_setup)
def r2(c, t, st):
    paint_img(c, st["bg"])
    line(c, [(220, 0), (220, H)], "#b7a689", 2, 0.8)
    c.save()
    c.translate(110, 80)
    ell(c, 0, 0, 52, 16, "#c9a04a")
    line(c, [(48, -2), (70, -26)], "#c9a04a", 6)
    circ(c, 72, -32, 8 + 2 * math.sin(t * 9), "#ffcf5a")
    c.restore()
    for i, (s, yy) in enumerate([("Darü'l-Erkam", 260), ("üç yıl sonra", 310), ("Şuarâ 214", 620)]):
        text(c, s, 40, yy, 30, "#a2392b", family="Gelasio", italic=True, bold=False, align="l", a=seg(t, 0.5 + i, 1.2 + i))
    rgrad(c, W / 2, 620, 560, "#ffe59a", None, 0.55 + 0.1 * math.sin(t * 2), 0)
    rr(c, 560, 700, 800, 46, 10)
    col(c, "#9b4a36")
    c.fill()
    for i in range(13):
        line(c, [(580 + i * 60, 708), (592 + i * 60, 738)], "#6e3324", 3)
    for i in range(8):
        hooded(c, 620 + i * 90, 695, 0.95, "#8ea585" if i % 2 else "#7f9877", seed=i, t=t)
    hooded(c, 1400, 695, 0.8, "#7b6a55", hand=seg(t, 4.2, 4.8), seed=9, t=t)
    for i in range(3):
        a = seg(t, 2.0 + i * 0.3, 2.4 + i * 0.3) * (1 - seg(t, 4.0, 4.4))
        text(c, "?", 760 + i * 200, 470, 70, "#5a4634", family="Gelasio", italic=True, a=a)
    if t > 4.6:
        u = seg(t, 4.6, 5.6)
        words_in(c, "“Ben varım yâ Resulallah!”", W / 2, 250, 80, "#9b2f22", t, 4.6, family="Gelasio")
        rgrad(c, 1400, 520, 120 * u + 1, "#fff3b0", None, 0.8 * u, 0)
    else:
        words_in(c, "“Kim benimle birlikte?”", W / 2, 250, 76, "#5a4634", t, 0.6, family="Gelasio")
    cap(c, t, [(0.3, 2.2, "kim benimle birlikte?"), (2.2, 4.4, "Kırk kişi susuyor."), (4.6, 7.0, "Ama biri..."), (7.0, 9.9, "Ben varım yâ Resulallah!")],
        CY - 40, 58, "#ffffff", stroke="#3a2a1e", sw=10, hl="#f4c542", hlw=("susuyor", "biri", "resulallah", "benimle"))


# ---------------- R3: Gece "sen seç" ----------------
def r3_post(img, t, st):
    return grain(img, 7, int(t * 15))


@sty("Ref · Gece Sen Seç", post=r3_post)
def r3(c, t, st):
    lgrad(c, [(0, "#05060c"), (0.6, "#121a33"), (1, "#0a0f1e")])
    for i in range(11):
        h_ = 250 + (i * 137) % 300
        box(c, i * 180 - 20, 700 - h_, 160, h_ + 400, "#0d1326")
        for j in range(int(h_ / 60)):
            if (i * 7 + j * 3) % 5 == 0:
                box(c, i * 180 + 20, 730 - h_ + j * 60, 36, 28, "#f3c96b", 0.6 + 0.4 * (math.sin(t * 3 + i + j) > 0.95))
    box(c, 0, 700, W, 400, "#151c34")
    lamp = 0.6 + 0.4 * (math.sin(t * 17) > -0.7 or t < 3)
    rgrad(c, 1500, 380, 360, "#ffd98a", None, 0.35 * lamp, 0)
    line(c, [(1500, 700), (1500, 360), (1450, 350)], "#2a3352", 12)
    n = int(cl((t - 2.0) / 0.4, 0, 8))
    for i in range(n):
        x = 900 + i * 120
        rr(c, x - 30, 560, 60, 150, 24)
        col(c, "#0a0d1a")
        c.fill()
        circ(c, x, 535, 34, "#0a0d1a")
        for s in (-1, 1):
            rgrad(c, x + s * 12, 530, 22, "#6dff9a", None, 0.9, 0)
            circ(c, x + s * 12, 530, 6, "#d8ffe4")
    ox = 420
    rr(c, ox - 190, 820, 380, 360, 110)
    col(c, "#3e5c3a")
    c.fill()
    sweat = seg(t, 3, 3.6)
    head(c, ox, 740, 130, "#f3ead2", ink="#1b1b1b", eye=blink(t), look=0.7 if t > 2 else 0, mouth=-1 if t > 3 else 0, brow=0.8 * sweat, lw=7)
    if sweat > 0:
        ell(c, ox + 110, 680 + 20 * math.sin(t * 3), 12, 18, "#8fd3ff")
    text(c, "SU 4 · MAKARNA 1 · ŞARJ %55", W / 2, 60, 28, "#c9d2e6", family="DejaVu Sans Mono")
    if t < 1.4:
        text(c, "1. GÜN · 01:12", W / 2, 200, 40, "#c9d2e6", family="DejaVu Sans Mono", a=1 - seg(t, 1.0, 1.4))
        text(c, "YUKARI BAKMA", W / 2, 290, 90, "#e03a3a", family="Montserrat", a=1 - seg(t, 1.0, 1.4))
    if t > 7.3:
        box(c, 0, 0, W, H, "#000000", 0.4 * seg(t, 7.3, 7.6))
        for k_, (lab, sub, ccol, x) in enumerate([("GİT", "Gözler kapalı, 300 m", "#f4c542", 700), ("KAL", "Evde, perdeler kapalı", "#4aa3ff", 1220)]):
            s = pop(t, 7.3 + k_ * 0.35, 0.3)
            if s <= 0:
                continue
            c.save()
            c.translate(x, 480)
            c.scale(s, s)
            rr(c, -220, -160, 440, 320, 26)
            col(c, "#0b1124", 0.95)
            c.fill_preserve()
            col(c, ccol)
            c.set_line_width(6)
            c.stroke()
            text(c, lab, 0, 30, 120, ccol, family="Montserrat")
            text(c, sub, 0, 105, 28, "#e8ecf5", family="Montserrat")
            c.restore()
        text(c, "Yoruma yaz: GİT mi KAL mı?", W / 2, 760, 44, "#ffffff", family="Montserrat", a=seg(t, 8.2, 8.6))
    else:
        cap(c, t, beats(["KAYDIRIYORSUN", "SOKAKTA", "HERKES", "YUKARI", "BAKIYOR", "SONRA", "SEN DE"], 0.3, 1.0), 960, 96, "#ffd23f", stroke="#000000", sw=14)


# ---------------- R4: 2.5D kâğıt dokulu kıssa + ayet ----------------
def r4_setup():
    return {"ayet": arabic_rgba("وَلَا تُطِعْ كُلَّ حَلَّافٍ مَهِينٍ", 100, (232, 196, 108)), "tex": tex(404, 0.9, 1.04, (4, 1))}


def r4_post(img, t, st):
    return grain(mult(img, st["tex"]), 4, int(t * 10))


def scorpion(c, x, y, s, t):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for i in range(5):
        ell(c, -i * 26, 0, 22, 14, "#7a3a1e")
    for i in range(6):
        a = -0.5 - i * 0.35
        circ(c, -120 + 70 * math.cos(a), -60 * math.sin(-a) - 10 - i * 8, 12 - i, "#6e3219")
    for s2 in (-1, 1):
        line(c, [(10, 0), (40, s2 * 16), (60, s2 * 8)], "#7a3a1e", 9)
    for i in range(4):
        line(c, [(-i * 26, 8), (-i * 26 - 10, 26 + 4 * math.sin(t * 8 + i))], "#5a2a14", 5)
    c.restore()


@sty("Ref · 2.5D Kıssa + Ayet", post=r4_post, setup=r4_setup)
def r4(c, t, st):
    lgrad(c, [(0, "#9fd0e8"), (0.32, "#d8eef2"), (0.33, "#5fa0a8"), (1, "#2f7f8a")])
    for i in range(3):
        x = (i * 700 + t * 20) % (W + 400) - 200
        for k_ in range(4):
            ell(c, x + k_ * 70, 110 + i * 30, 90, 40, "#ffffff", 0.9)
    hills(c, -50, W + 50, 330, 70, 41, "#7fa36a", n=8, bottom=360)
    hills(c, -50, W + 50, 350, 30, 42, "#5d8f4f", n=14, bottom=365)
    for i in range(26):
        y = 380 + i * 22
        r = random.Random(i)
        xo = (t * (20 + r.random() * 30) + r.random() * W) % (W + 200) - 100
        line(c, [(xo, y), (xo + 60 + r.random() * 90, y)], "#d7f1f2", 3, 0.35)
    u = seg(t, 1.0, 6.5)
    fx = lerp(350, 1550, u)
    fy = 640 + (0 if u < 0.05 else 25) + 6 * math.sin(t * 3)
    if u > 0.02:
        ell(c, fx, fy + 30, 150, 24, "#bfe8ea", 0.5)
    ell(c, fx, fy, 120, 70, "#4caf50")
    ell(c, fx + 70, fy - 40, 60, 45, "#5cc261")
    circ(c, fx + 92, fy - 70, 22, "#f5f0b0")
    circ(c, fx + 94, fy - 70, 10, "#1a1a1a")
    for i in range(6):
        circ(c, fx - 60 + i * 22, fy - 10 + (i % 2) * 18, 9, "#2f8a3a")
    scorpion(c, fx - 10, fy - 70, 0.9, t)
    if t < 1.2:
        ell(c, 360, 720, 280, 70, "#a48a64")
    box(c, 0, 850, W, 240, "#5d8f4f")
    r = random.Random(7)
    for i in range(200):
        x = r.random() * W
        y = 850 + r.random() * 230
        line(c, [(x, y + 30), (x + 6 * math.sin(t * 2 + i), y)], "#3f6e38", 5)
        if i % 5 == 0:
            circ(c, x, y, 6, ["#f6e27a", "#f7f7f7", "#e86f6f"][i % 3])
    if t > 6.6:
        a = seg(t, 6.6, 7.4)
        box(c, 0, 0, W, H, "#1a1410", 0.55 * a)
        paste(c, st["ayet"], W / 2, 380, a)
        words_in(c, "Yemin edip duran, aşağılık kimselerin hiçbirine boyun eğme.", W / 2, 560, 50, "#f6ead0", t, 7.2, per=0.12, family="Gelasio", italic=True)
        text(c, "Kalem Sûresi, 10", W / 2, 650, 36, "#d6b25a", family="Gelasio", italic=True, a=seg(t, 8.4, 8.9))
    else:
        cap(c, t, [(0.3, 2.0, "Akrep yemin etmiş:"), (2.0, 4.0, "kurbağaya yalvarmış."), (4.0, 6.5, "Nehrin tam ortasında...")],
            CY, 54, "#ffffff", stroke="#1e2a2a", sw=9, hl="#f4d35e", hlw=("yemin",))


# ---------------- R5: Yuvarlak kafa çöp adam diyalog ----------------
def r5_post(img, t, st):
    return vignette(img, 0.3)


def stick(c, x, y, s, t, gray=False, sit=False, talk=False, mouth=0, look=0.0, seed=0):
    ink = "#141414"
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if sit:
        line(c, [(0, 0), (60, 10), (60, 90)], ink, 9)
        line(c, [(0, 0), (40, 20), (40, 100)], ink, 9)
        line(c, [(0, 0), (0, -150)], ink, 9)
        line(c, [(0, -120), (70, -80), (130, -110)], ink, 9)
        line(c, [(130, -110), (400, -300)], "#6b4a2c", 6)
        c.new_path()
        c.move_to(400, -300)
        c.curve_to(450, -200, 460, 0, 470, 120)
        col(c, "#dfe6ee", 0.6)
        c.set_line_width(2)
        c.stroke()
    else:
        box(c, -45, -230, 90, 160, "#9aa1a8")
        poly(c, [(-8, -230), (8, -230), (4, -120), (0, -105), (-4, -120)])
        col(c, "#2a2f36")
        c.fill()
        line(c, [(-20, -70), (-30, 60)], ink, 9)
        line(c, [(20, -70), (30, 60)], ink, 9)
        sw = math.sin(t * 6) * 20 if talk else 0
        line(c, [(-45, -210), (-90, -120 + sw), (-120, -150 + sw)], ink, 9)
        line(c, [(45, -210), (70, -110)], ink, 9)
        rr(c, 50, -110, 80, 60, 8)
        col(c, "#2b2b2b")
        c.fill()
    head(c, 0, -300 if not sit else -230, 80, "#9a9fa6" if gray else "#f3e6b8", ink=ink, eye=blink(t, seed), look=look, mouth=mouth, lw=5)
    c.restore()


@sty("Ref · Çöp Adam Diyalog", post=r5_post)
def r5(c, t, st):
    lgrad(c, [(0, "#0d1a33"), (0.5, "#1d3557"), (1, "#0c1626")])
    r = random.Random(3)
    for i in range(110):
        circ(c, r.random() * W, r.random() * 450, 1.5 + r.random() * 2, "#ffffff", 0.4 + 0.5 * abs(math.sin(t + i)))
    for i in range(4):
        x = (i * 560 + t * 14) % (W + 400) - 200
        for k_ in range(4):
            ell(c, x + k_ * 70, 120 + (i % 2) * 90, 90, 40, "#24385e", 0.9)
    hills(c, -40, W + 40, 500, 90, 51, "#14243b", n=7, bottom=620)
    c.new_path()
    c.move_to(0, 600)
    for i in range(37):
        c.line_to(i * 54, 600 + 30 * math.sin(i * 0.7 + t * 0.6))
    c.line_to(W, H)
    c.line_to(0, H)
    col(c, "#2b4c74")
    c.fill()
    for i in range(10):
        y = 640 + i * 40
        x = (i * 197 + t * 40) % W
        line(c, [(x, y), (x + 120, y)], "#8fb8de", 3, 0.5)
    ell(c, 640, 880, 260, 90, "#2c2a2e")
    who = int(t / 1.25) % 2
    stick(c, 640, 840, 1.05, t, sit=True, mouth=1 if who == 0 else 0, look=0.5)
    stick(c, 1300, 900, 1.05, t, gray=True, talk=(who == 1), mouth=2 if who == 1 else 0, look=-0.5, seed=3)
    cap(c, t, [(0.2, 1.25, "Niye balık"), (1.25, 2.5, "tutmuyorsun?"), (2.5, 3.75, "Bugünlük yeter."), (3.75, 5.0, "Ama daha çok"),
               (5.0, 6.25, "satabilirsin!"), (6.25, 7.5, "E sonra?"), (7.5, 8.75, "Emekli olursun!"), (8.75, 10, "Şu an ne yapıyorum?")],
        CY + 10, 58, "#ffffff", stroke="#000000", sw=10, hl="#ffe14d", hlw=("satabilirsin", "emekli", "yeter"))
