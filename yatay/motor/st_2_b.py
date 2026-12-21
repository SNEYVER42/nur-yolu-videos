"""2. liste: 20 tarz (B1-B20) — yatay 1920x1080."""
from ek import *
from reg import maker

STYLES = []
sty = maker(STYLES)
MONO, SANS, SERIF, DISP = "DejaVu Sans Mono", "Montserrat", "Lora", "Anton"
CX, CY = W / 2, 1000


def q(t, fps):
    return int(t * fps) / fps


# B1 Lastik hortum (rubber hose) — komedi
def b1_post(img, t, st):
    out = grain(img, 14, int(t * 12))
    r = random.Random(int(t * 12))
    for _ in range(3):
        x = r.randint(0, W - 3)
        out[:, x:x + 2] = (out[:, x:x + 2] * 0.6).astype(np.uint8)
    return vignette(out, 0.55)


@sty("B1 Lastik Hortum Karikatür · Komedi", post=b1_post)
def b1(c, t, st):
    t = q(t, 12)
    box(c, 0, 0, W, H, "#f4ead5")
    box(c, 0, 780, W, 300, "#e2d3b3")
    for i in range(0, W, 140):
        line(c, [(i, 780), (i - 60, H)], "#c9b894", 3)
    lit = t < 3.3 or t > 7
    if lit:
        rgrad(c, 1250, 260, 380, "#fff6c4", None, 0.7, 0)
    line(c, [(1250, 0), (1250, 200)], "#1b1917", 5)
    circ(c, 1250, 240, 46, "#f6e27a" if lit else "#6e6a60")
    c.save()
    c.translate(760, 560)
    bounce = abs(math.sin(t * 6)) * 18
    sq = 1 + 0.12 * math.sin(t * 12)
    c.translate(0, -bounce)
    c.scale(1 / sq, sq)
    rr(c, -90, 0, 180, 220, 70)
    col(c, "#1b1917")
    c.fill()
    for s in (-1, 1):
        ph = t * 6 + (0 if s > 0 else PI)
        c.new_path()
        c.move_to(s * 60, 210)
        c.curve_to(s * 80 + 40 * math.sin(ph), 280, s * 30, 300, s * 70 + 30 * math.sin(ph), 330)
        col(c, "#1b1917")
        c.set_line_width(16)
        c.stroke()
        ell(c, s * 80 + 30 * math.sin(ph), 340, 48, 22, "#1b1917")
        arm = -1.4 if (s > 0 and 3.3 < t < 7) else math.sin(t * 6 + s) * 0.5
        ex, ey = s * 190 * math.cos(arm * 0.6), 40 - 160 * math.sin(-arm)
        c.new_path()
        c.move_to(s * 80, 40)
        c.curve_to(s * 160, 20, ex - s * 40, ey + 60, ex, ey)
        col(c, "#1b1917")
        c.set_line_width(14)
        c.stroke()
        circ(c, ex, ey, 30, "#ffffff")
        circ(c, ex, ey, 30)
        col(c, "#1b1917")
        c.set_line_width(5)
        c.stroke()
    circ(c, 0, -90, 120, "#1b1917")
    ell(c, 0, -60, 90, 70, "#f4d2a8")
    for s in (-1, 1):
        ell(c, s * 34, -110, 26, 40, "#ffffff")
        c.new_path()
        c.move_to(s * 34, -100)
        c.arc(s * 34, -100, 18, -PI / 2 + 0.7, -PI / 2 + 2 * PI - 0.7)
        c.close_path()
        col(c, "#1b1917")
        c.fill()
    ell(c, 0, -60, 22, 16, "#1b1917")
    c.new_path()
    if 3.3 < t < 7:
        c.arc(0, -10, 40, 1.2 * PI, 1.8 * PI)
    else:
        c.arc(0, -40, 40, 0.15 * PI, 0.85 * PI)
    col(c, "#1b1917")
    c.set_line_width(7)
    c.stroke()
    c.restore()
    if 2 < t < 5:
        c.save()
        c.translate(1050, 380)
        c.rotate(0.15 * math.sin(t * 10))
        box(c, -90, -120, 180, 240, "#ffffff")
        text(c, "FATURA", 0, -60, 34, "#c84b31", family=SANS)
        text(c, "₺ 999", 0, 30, 46, "#1b1917", family=SANS)
        c.restore()
    if t < 0.6 or t > 9.4:
        k = cl(t / 0.6) if t < 1 else cl((10 - t) / 0.6)
        c.new_path()
        c.rectangle(0, 0, W, H)
        c.arc(CX, 540, 1100 * k + 1, 0, 2 * PI)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        col(c, "#1b1917")
        c.fill()
        c.set_fill_rule(cairo.FILL_RULE_WINDING)
    cap(c, t, [(0.6, 3.3, "O kadar cimriydi ki,"), (3.3, 7, "faturayı görünce"), (7, 9.4, "karanlığa küstü!")], CY, 66, "#f4ead5", family="Archivo Black", stroke="#1b1917", sw=12, hl="#d99b26", hlw=("küstü",))


# B2 Termal kamera korku — korku
def b2_post(img, t, st):
    th = lut_map(img, [(0, "#0b0726"), (0.25, "#252c73"), (0.5, "#b52d67"), (0.72, "#f16a32"), (1, "#fff36b")])
    th = cv2.GaussianBlur(th, (0, 0), 3)
    if int(t * 10) % 23 == 0:
        th = np.roll(th, 18, axis=1)
    return scanlines(grain(th, 10, int(t * 24)), 0.2, 3)


@sty("B2 Termal Kamera · Korku", post=b2_post)
def b2(c, t, st):
    box(c, 0, 0, W, H, "#1a1a1a")
    pan = -200 * seg(t, 0, 10)
    c.save()
    c.translate(pan, 0)
    box(c, 200, 200, 600, 500, "#333333")
    box(c, 1100, 150, 260, 600, "#2b2b2b")
    box(c, 1500, 300, 500, 480, "#303030")
    box(c, 0, 760, 2400, 400, "#252525")
    for k_, x in enumerate((380, 620, 1000, 1700)):
        g = 0.72 + 0.06 * math.sin(t * 2 + k_)
        c.save()
        c.translate(x, 760)
        rr(c, -60, -330, 120, 330, 50)
        c.set_source_rgba(g, g, g, 1)
        c.fill()
        circ(c, 0, -380, 50)
        c.set_source_rgba(min(1, g + 0.15), min(1, g + 0.15), min(1, g + 0.15), 1)
        c.fill()
        c.restore()
    ghost = seg(t, 4, 6)
    if ghost > 0:
        c.save()
        c.translate(1330, 760)
        rr(c, -50, -360, 100, 360, 46)
        c.set_source_rgba(0.55, 0.55, 0.55, ghost * (0.6 + 0.3 * math.sin(t * 9)))
        c.fill()
        circ(c, 0, -400, 44)
        c.set_source_rgba(0.6, 0.6, 0.6, ghost)
        c.fill()
        c.restore()
    c.restore()
    if ghost > 0:
        x = 1330 + pan
        for s in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            line(c, [(x + s[0] * 120, 560 + s[1] * 260), (x + s[0] * 120, 560 + s[1] * 200)], "#ffffff", 5)
            line(c, [(x + s[0] * 120, 560 + s[1] * 260), (x + s[0] * 60, 560 + s[1] * 260)], "#ffffff", 5)
    text(c, f"KAYNAK: {4 + (ghost > 0.5)}", 140, 90, 44, "#ffffff", family=MONO, align="l")
    text(c, f"{36.6 - 4 * ghost:.1f} °C", 1780, 90, 44, "#ffffff", family=MONO, align="r")
    circ(c, 70, 76, 14, "#ffffff", 0.5 + 0.5 * (int(t * 2) % 2))
    cap(c, t, [(0.3, 3.5, "Evde dört kişi vardı"), (3.5, 6.5, "kamera beş gösterdi"), (6.5, 9.9, "beşinci kim?")], CY, 58, "#ffffff", family=MONO, stroke="#000000", sw=8)


# B3 Şeffaf mikro dünya — bilim
@sty("B3 Şeffaf Mikro Dünya · Bilim", post=lambda im, t, st: glow(im, 0.3, 30))
def b3(c, t, st):
    lgrad(c, [(0, "#ddf6f0"), (1, "#a4d9e8")])
    z = 1 + 2.5 * seg(t, 0, 4)
    c.save()
    c.translate(CX, 540)
    c.scale(z, z)
    c.translate(-CX, -540)
    ell(c, CX, 540, 300, 360, "#56b8b0", 0.25)
    ell(c, CX, 540, 300, 360)
    col(c, "#3979a8", 0.6)
    c.set_line_width(4 / z)
    c.stroke()
    r = random.Random(33)
    for i in range(14):
        ax = CX + r.uniform(-220, 220)
        ay = 540 + r.uniform(-280, 280)
        dx = 20 * math.sin(t * (0.5 + r.random()) + i)
        dy = 20 * math.cos(t * (0.4 + r.random()) + i)
        rad = r.uniform(18, 46)
        ell(c, ax + dx, ay + dy, rad * 1.3, rad, "#ffffff", 0.35, rot=t * 0.3 + i)
        ell(c, ax + dx, ay + dy, rad * 1.3, rad, None, rot=t * 0.3 + i)
        col(c, "#3979a8", 0.7)
        c.set_line_width(3 / z)
        c.stroke()
        circ(c, ax + dx + 4, ay + dy, rad * 0.35, "#56b8b0", 0.8)
    c.restore()
    rr(c, 120, 120, 520, 140, 20)
    col(c, "#ffffff", 0.7)
    c.fill()
    text(c, f"×{int(10 ** (1 + 2 * seg(t, 0, 4)))} büyütme", 380, 210, 50, "#174d73", family=SANS)
    cap(c, t, [(0.3, 3.5, "Bir damla suyun içinde"), (3.5, 6.8, "çıplak gözle göremediğin"), (6.8, 9.9, "koca bir dünya yaşıyor.")], CY, 56, "#174d73", stroke="#ffffff", sw=10)


# B4 Kozmik plazma — uzay
@sty("B4 Kozmik Plazma · Uzay", post=lambda im, t, st: glow(im, 1.0, 40))
def b4(c, t, st):
    box(c, 0, 0, W, H, "#080b24")
    rgrad(c, CX, 540, 900, "#34216c", None, 0.7, 0)
    r = random.Random(4)
    for i in range(700):
        a0 = r.random() * 2 * PI
        R0 = 120 + r.random() * 800
        sp = 0.6 * (300 / R0) ** 1.2
        a = a0 + t * sp
        R = R0 * (1 - 0.06 * ((t * 0.3 + r.random()) % 1))
        x, y = CX + R * math.cos(a), 540 + R * math.sin(a) * 0.42
        colr = "#f05ca8" if R < 350 else ("#f8a85b" if R < 600 else "#5a55d6")
        circ(c, x, y, 1.5 + 3 * r.random(), colr, 0.85)
    circ(c, CX, 540, 110, "#000000")
    circ(c, CX, 540, 118)
    col(c, "#f8a85b")
    c.set_line_width(6)
    c.stroke()
    fl = seg(t, 6, 6.3) * (1 - seg(t, 6.3, 7.5))
    if fl > 0:
        rgrad(c, CX, 540, 1400, "#ffffff", None, fl, 0)
    cap(c, t, [(0.3, 3.5, "Bir kara deliğe yaklaşsaydın,"), (3.5, 6.5, "evrenin sana göstereceği"), (6.5, 9.9, "son şey ne olurdu?")], CY, 58, "#e7e9ff", family="Archivo Black", stroke="#34216c", sw=10)


# B5 Balmumu müze — tarih
def b5_setup():
    return {"tx": tex(505, 0.88, 1.05, (4, 1))}


@sty("B5 Balmumu Müze · Tarih", post=lambda im, t, st: vignette(grain(mult(im, st["tx"]), 5, int(t * 20)), 0.6), setup=b5_setup)
def b5(c, t, st):
    box(c, 0, 0, W, H, "#392b2b")
    poly(c, [(860, 0), (1060, 0), (1400, 900), (520, 900)])
    col(c, "#e2d4bc", 0.12)
    c.fill()
    px = -80 * seg(t, 0, 10)
    for x in (200, 1720):
        rr(c, x + px * 0.5 - 60, 300, 120, 600, 20)
        col(c, "#5a4237")
        c.fill()
    ell(c, CX, 900, 420, 70, "#2a1f1f")
    c.save()
    c.translate(CX + px, 0)
    poly(c, [(-260, 900), (-180, 430), (180, 430), (260, 900)])
    col(c, "#765144")
    c.fill()
    for k_ in range(6):
        line(c, [(-200 + k_ * 80, 900), (-120 + k_ * 50, 450)], "#5e3f35", 6)
    rr(c, -150, 420, 300, 60, 20)
    col(c, "#c28b63")
    c.fill()
    alive = seg(t, 4, 5.5)
    ell(c, 0, 300, 110, 135, "#d6b99a")
    ell(c, -30, 270, 60, 70, "#e2d4bc", 0.5)
    c.new_path()
    c.move_to(-120, 230)
    c.curve_to(-120, 90, 120, 90, 120, 230)
    c.curve_to(60, 200, -60, 200, -120, 230)
    col(c, "#c28b63")
    c.fill()
    ell(c, 0, 165, 140, 40, "#b07a52")
    for s in (-1, 1):
        if alive > 0:
            ell(c, s * 40, 290, 16, 10 * alive + 0.5, "#2a1a14")
        else:
            line(c, [(s * 40 - 16, 290), (s * 40 + 16, 290)], "#765144", 4)
    line(c, [(-30, 370), (30, 370)], "#765144", 4)
    c.restore()
    line(c, [(250, 920), (1670, 920)], "#a3212a", 12)
    for x in (250, 1670):
        line(c, [(x, 920), (x, 1080)], "#c28b63", 16)
    cap(c, t, [(0.3, 4, "Bir imparatorun tek kararı"), (4, 7, "koca bir ordunun"), (7, 9.9, "kaderini değiştirdi.")], 160, 60, "#e2d4bc", family=SERIF, stroke="#1c1414", sw=8)


# B6 Mekanik para dünyası — ekonomi
def gear(c, x, y, r, n, ang, h_):
    c.new_path()
    for i in range(n * 2):
        a = ang + i * PI / n
        rr_ = r if i % 2 == 0 else r * 0.82
        a2 = a + PI / n
        c.line_to(x + rr_ * math.cos(a), y + rr_ * math.sin(a))
        c.line_to(x + rr_ * math.cos(a2 - 0.05), y + rr_ * math.sin(a2 - 0.05))
    c.close_path()
    col(c, h_)
    c.fill()
    circ(c, x, y, r * 0.3, "#172c2b")


@sty("B6 Mekanik Para · Ekonomi", post=lambda im, t, st: grain(glow(im, 0.25, 20), 5, int(t * 20)))
def b6(c, t, st):
    box(c, 0, 0, W, H, "#172c2b")
    for i in range(0, W, 80):
        line(c, [(i, 0), (i, H)], "#1f3a38", 2)
    gear(c, 560, 460, 220, 14, t * 0.6, "#b68a43")
    gear(c, 860, 300, 130, 9, -t * 0.6 * 220 / 130 + 0.2, "#d9b96e")
    gear(c, 860, 650, 150, 10, -t * 0.6 * 220 / 150, "#426a57")
    pipe = [(1000, 300), (1300, 300), (1300, 700), (1700, 700)]
    line(c, pipe, "#5a4a2a", 60)
    line(c, pipe, "#7d6a3d", 40)
    for i in range(8):
        d = ((t * 0.25 + i / 8) % 1) * 1100
        p = (1000 + d, 300) if d < 300 else ((1300, d) if d < 700 else (1300 + d - 700, 700))
        circ(c, *p, 16, "#d9b96e")
    shrink = 1 - 0.4 * seg(t, 2, 8)
    c.save()
    c.translate(1720, 860)
    c.scale(shrink, shrink)
    poly(c, [(-130, -80), (130, -80), (100, 120), (-100, 120)])
    col(c, "#e6dfcb")
    c.fill()
    for k_ in range(4):
        circ(c, -60 + k_ * 40, -90, 30, ["#e05a47", "#f2c14e", "#6b8e23", "#e05a47"][k_])
    c.restore()
    c.new_path()
    c.arc(260, 860, 120, PI, 2 * PI)
    col(c, "#e6dfcb")
    c.set_line_width(10)
    c.stroke()
    a = PI + PI * (0.2 + 0.7 * seg(t, 1, 8))
    line(c, [(260, 860), (260 + 100 * math.cos(a), 860 + 100 * math.sin(a))], "#e05a47", 8)
    text(c, "ENFLASYON", 260, 920, 30, "#e6dfcb", family=SANS)
    cap(c, t, [(0.3, 3.5, "Maaşın aynı kaldı"), (3.5, 6.5, "ama makine dönüyor"), (6.5, 9.9, "ve sepetin küçülüyor.")], 120, 58, "#e6dfcb", stroke="#172c2b", sw=8, hl="#d9b96e", hlw=("küçülüyor",))


# B7 Sürreal zihin mimarisi — psikoloji
@sty("B7 Sürreal Zihin · Psikoloji", post=lambda im, t, st: glow(grain(im, 6, int(t * 10)), 0.25, 30))
def b7(c, t, st):
    lgrad(c, [(0, "#28234b"), (1, "#61558c")])
    z = 1.3 - 0.3 * seg(t, 0, 10)
    c.save()
    c.translate(CX, 540)
    c.scale(z, z)
    c.translate(-CX, -540)
    for k_ in range(3):
        c.save()
        c.translate(400 + k_ * 560, 700 - k_ * 140)
        c.rotate((k_ - 1) * 0.4)
        for i in range(8):
            box(c, i * 50, -i * 40, 52, 40, "#b7a0c8")
            box(c, i * 50, -i * 40 + 40, 52, 600, "#61558c", 0.6)
        c.restore()
    for k_ in range(5):
        x = 300 + k_ * 340
        y = 300 + 60 * math.sin(t * 0.8 + k_)
        c.save()
        c.translate(x, y)
        c.rotate(0.2 * math.sin(t * 0.5 + k_))
        rr(c, -50, -90, 100, 180, 8)
        col(c, "#e5c7ae")
        c.fill()
        rr(c, -38, -78, 76, 156, 6)
        col(c, "#28234b" if k_ != 2 else "#fff3d0")
        c.fill()
        c.restore()
    c.restore()
    for i in range(6):
        y = 860 + i * 40
        line(c, [(0, y), (W, y + 10 * math.sin(t + i))], "#e5e0d5", 30, 0.06)
    rr(c, 950, 640, 60, 120, 26)
    col(c, "#e5e0d5")
    c.fill()
    circ(c, 980, 610, 30, "#e5e0d5")
    cap(c, t, [(0.3, 3.5, "Seni yoran olay değil,"), (3.5, 6.8, "zihninde tekrar tekrar"), (6.8, 9.9, "yaşattığın şeydir.")], CY, 58, "#e5e0d5", stroke="#28234b", sw=8)


# B8 Biyolüminesans — doğa
@sty("B8 Biyolüminesans · Doğa", post=lambda im, t, st: glow(im, 1.1, 30))
def b8(c, t, st):
    box(c, 0, 0, W, H, "#071f25")
    r = random.Random(8)
    for i in range(14):
        x = r.uniform(0, W)
        line(c, [(x, H), (x + r.uniform(-60, 60), 0)], "#0c2a30", r.uniform(30, 90))
    hills(c, -50, W + 50, 820, 80, 81, "#0a2a2b", n=10, bottom=H + 10)
    for i in range(22):
        x = 80 + i * 85 + r.uniform(-20, 20)
        h_ = r.uniform(40, 120)
        y = 880 + r.uniform(-30, 40)
        line(c, [(x, y), (x, y - h_)], "#8be0b1", 8, 0.7)
        pulse = 0.6 + 0.4 * math.sin(t * 2 + i)
        c.new_path()
        c.arc(x, y - h_, 30 + h_ * 0.2, PI, 2 * PI)
        col(c, "#2a9d8f", pulse)
        c.fill()
        circ(c, x, y - h_ - 6, 6, "#c6f7db", pulse)
    for i in range(60):
        ph = i * 1.7
        x = (r.uniform(0, W) + 40 * math.sin(t * 0.7 + ph)) % W
        y = r.uniform(150, 800) + 30 * math.cos(t * 0.9 + ph)
        circ(c, x, y, 3 + 2 * math.sin(t * 5 + ph), "#c6f7db", 0.5 + 0.5 * math.sin(t * 3 + ph))
    cap(c, t, [(0.3, 3.5, "Bu canlı karanlıkta"), (3.5, 6.5, "ışık saçıyor"), (6.5, 9.9, "ve onunla avlanıyor.")], CY, 58, "#ffffff", stroke="#071f25", sw=8, hl="#8be0b1", hlw=("ışık",))


# B9 Patlatılmış yemek — yemek
@sty("B9 Katmanlı Malzeme · Yemek", post=lambda im, t, st: grain(im, 4, 1))
def b9(c, t, st):
    box(c, 0, 0, W, H, "#f5e7c8")
    rgrad(c, CX, 200, 900, "#ffffff", None, 0.6, 0)
    sp = seg(t, 1, 3) * (1 - seg(t, 7.5, 9))
    layers = [("ekmek", "#f4b942", 90), ("marul", "#527a46", 26), ("domates", "#a83c35", 30), ("peynir", "#f4d03f", 22), ("köfte", "#5a3a22", 60), ("sos", "#e87543", 16), ("ekmek", "#e8a73a", 60)]
    y = 300
    for k_, (name, h_, th) in enumerate(layers):
        yy = y + k_ * 55 * sp
        c.save()
        c.translate(CX, yy)
        c.rotate(0.05 * math.sin(t * 2 + k_) * sp)
        if k_ == 0:
            c.new_path()
            c.move_to(-300, 0)
            c.curve_to(-300, -140, 300, -140, 300, 0)
            c.close_path()
            col(c, h_)
            c.fill()
            for s in range(8):
                ell(c, -200 + s * 55, -50 - (s % 2) * 20, 10, 5, "#fff3d6")
        else:
            rr(c, -310 + k_ * 3, 0, 620 - k_ * 6, th, th / 2)
            col(c, h_)
            c.fill()
        c.restore()
        if sp > 0.5:
            text(c, name, CX + 380, yy + 20, 36, "#5a3a22", family=SANS, align="l", a=(sp - 0.5) * 2)
            line(c, [(CX + 310, yy + 10), (CX + 370, yy + 10)], "#5a3a22", 3, (sp - 0.5) * 2)
        y += th
    cap(c, t, [(0.3, 3.5, "Mükemmel burgerin sırrı"), (3.5, 6.5, "köftede değil,"), (6.5, 9.9, "bu üç katmanda.")], CY, 60, "#5a3a22", family="Archivo Black", stroke="#f5e7c8", sw=8)


# B10 Enerji çizgileri — spor/motivasyon
@sty("B10 Enerji Çizgileri · Motivasyon", post=lambda im, t, st: grain(im, 8, int(t * 24)))
def b10(c, t, st):
    box(c, 0, 0, W, H, "#101820")
    r = random.Random(10)
    for i in range(26):
        y = r.uniform(80, 1000)
        L = r.uniform(300, 900)
        x = (r.uniform(0, W) - t * r.uniform(600, 1400)) % (W + 1000) - 500
        poly(c, [(x, y), (x + L, y - 20), (x + L + 40, y), (x + 20, y + 26)])
        col(c, "#f04e23" if i % 3 == 0 else ("#f7b538" if i % 3 == 1 else "#4b5864"), 0.8)
        c.fill()
    ph = t * 10
    c.save()
    c.translate(900, 520)
    c.rotate(0.25)
    for s in (0, PI):
        line(c, [(0, 60), (90 * math.sin(ph + s), 170), (50 * math.sin(ph + s + 1) - 30, 280)], "#eaeaea", 30)
        line(c, [(0, -90), (80 * math.sin(ph + s + PI), -10)], "#eaeaea", 24)
    line(c, [(0, -120), (0, 70)], "#f04e23", 48)
    circ(c, 0, -170, 44, "#eaeaea")
    c.restore()
    cap(c, t, [(0.3, 3.5, "ŞAMPİYONLAR"), (3.5, 6.5, "HER GÜN MOTİVE OLMAZ"), (6.5, 9.9, "AMA DEVAM EDER")], 980, 110, "#ffffff", family=DISP, stroke="#101820", sw=8, hl="#f04e23", hlw=("devam",))


# B11 Sıvı cam arayüz — teknoloji
def b11_setup():
    s, c = new()
    box(c, 0, 0, W, H, "#10182b")
    r = random.Random(11)
    for i in range(9):
        rgrad(c, r.uniform(0, W), r.uniform(0, H), r.uniform(250, 500), ["#6e91d9", "#c3a5ff", "#9dd9e8"][i % 3], None, 0.8, 0)
    bg = to_bgr(s)
    return {"bg": bg, "bl": cv2.GaussianBlur(bg, (0, 0), 40)}


@sty("B11 Sıvı Cam Arayüz · Teknoloji", setup=b11_setup)
def b11(c, t, st):
    dx = int(40 * math.sin(t * 0.4))
    paint_img(c, np.roll(st["bg"], dx, axis=1))
    bl = np.roll(st["bl"], dx, axis=1)
    for k_, (x, y, w_, h_, t0) in enumerate(((240, 220, 520, 620, 0.3), (840, 160, 560, 360, 1.2), (840, 580, 560, 300, 2.1), (1480, 300, 260, 460, 3.0))):
        u = seg(t, t0, t0 + 0.8)
        if u <= 0:
            continue
        yy = y + (1 - u) * 120
        c.save()
        rr(c, x, yy, w_, h_, 36)
        c.clip()
        paint_img(c, bl)
        box(c, 0, 0, W, H, "#ffffff", 0.12 * u)
        sx = (t * 300 + k_ * 400) % (w_ + 400) - 200
        poly(c, [(x + sx, yy), (x + sx + 80, yy), (x + sx - 120, yy + h_), (x + sx - 200, yy + h_)])
        col(c, "#ffffff", 0.12)
        c.fill()
        c.restore()
        rr(c, x, yy, w_, h_, 36)
        col(c, "#f2f7ff", 0.55 * u)
        c.set_line_width(2)
        c.stroke()
        if k_ == 1:
            text(c, "Karar: önerilen", x + 40, yy + 90, 40, "#f2f7ff", family="Inter", align="l", a=u)
            ww = (w_ - 80) * seg(t, 2, 6)
            if ww > 24:
                rr(c, x + 40, yy + 150, ww, 24, 12)
                col(c, "#9dd9e8", u)
                c.fill()
    cap(c, t, [(0.3, 3.5, "Telefonun bir gün"), (3.5, 6.5, "senin yerine"), (6.5, 9.9, "bütün kararları verirse?")], CY, 56, "#f2f7ff", family="Inter", stroke="#10182b", sw=6)


# B12 Ahşap oyuncak tiyatrosu — çocuk masalı
def b12_setup():
    n = noise(121, [200, 40, 8])
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    g = 0.85 + 0.15 * np.sin(yy / 9 + n * 18)
    return {"wood": g[:, :, None].astype(np.float32)}


@sty("B12 Ahşap Oyuncak Tiyatrosu · Çocuk", post=lambda im, t, st: mult(im, st["wood"]), setup=b12_setup)
def b12(c, t, st):
    box(c, 0, 0, W, H, "#a85c38")
    box(c, 140, 90, 1640, 860, "#e9d7b5")
    hills(c, 140, 1780, 620, 120, 12, "#79966a", n=6, bottom=950)
    for x in (420, 1500):
        poly(c, [(x - 90, 640), (x, 540), (x + 90, 640)])
        col(c, "#a85c38")
        c.fill()
        box(c, x - 70, 640, 140, 140, "#dca75d")
        box(c, x - 20, 700, 40, 80, "#557a8a")
    hop = abs(math.sin(t * 3)) * 90
    x = lerp(500, 1400, seg(t, 0.5, 8))
    c.save()
    c.translate(x, 820 - hop)
    c.rotate(0.15 * math.sin(t * 6))
    ell(c, 0, 0, 80, 64, "#f4ece0")
    circ(c, 60, -60, 46, "#f4ece0")
    for s in (-1, 1):
        ell(c, 50 + s * 18, -130, 14, 46, "#f4ece0", rot=s * 0.2)
    circ(c, 72, -66, 7, "#2b1d14")
    circ(c, 0, 0, 8, "#a85c38")
    c.restore()
    if t > 6:
        s = pop(t, 6, 0.3)
        c.save()
        c.translate(1500, 820)
        c.scale(max(s, 0.02), max(s, 0.02))
        circ(c, 0, 0, 40, "#e9c46a")
        line(c, [(-20, -50), (0, -30), (20, -50)], "#3a7d44", 8)
        c.restore()
    box(c, 140, 90, 160, 860, "#79342a")
    box(c, 1620, 90, 160, 860, "#79342a")
    box(c, 100, 50, 1720, 60, "#dca75d")
    cap(c, t, [(0.3, 3.5, "Küçük tavşan"), (3.5, 6.5, "herkesin kaybettiğini"), (6.5, 9.9, "tek başına buldu!")], 1020, 58, "#f4ece0", family="Archivo Black", stroke="#5a2e1a", sw=10)


# B13 Canlanan fresk — dinî kıssa
def b13_setup():
    base = paper("#e5d2ad", seed=131, var=0.22, fiber=0.18)
    cr = np.zeros((H, W), np.uint8)
    r = random.Random(13)
    for _ in range(40):
        x, y = r.randint(0, W), r.randint(0, H)
        for _ in range(12):
            nx, ny = x + r.randint(-60, 60), y + r.randint(-40, 40)
            cv2.line(cr, (x, y), (nx, ny), 255, 1, cv2.LINE_AA)
            x, y = nx, ny
    base[cr > 0] = (base[cr > 0] * 0.6).astype(np.uint8)
    return {"bg": base, "tx": tex(132, 0.86, 1.04, (6, 2))}


@sty("B13 Canlanan Fresk · Kıssa", post=lambda im, t, st: mult(im, st["tx"]), setup=b13_setup)
def b13(c, t, st):
    paint_img(c, st["bg"])
    a = seg(t, 0.3, 3)
    box(c, 120, 620, 1680, 300, "#a9b7a5", 0.6 * a)
    hills(c, 120, 1800, 600, 120, 13, "#627d6c", n=7, bottom=650)
    for k_, x in enumerate((560, 760, 1280)):
        aa = seg(t, 1 + k_ * 0.8, 2.5 + k_ * 0.8)
        sway = 6 * math.sin(t * 1.2 + k_)
        c.save()
        c.translate(x + sway, 880)
        c.new_path()
        c.move_to(-70, 0)
        c.curve_to(-60, -200, -40, -320, 0, -340)
        c.curve_to(40, -320, 60, -200, 70, 0)
        c.close_path()
        col(c, ["#b96f4c", "#627d6c", "#d6a875"][k_], 0.9 * aa)
        c.fill()
        circ(c, 0, -370, 40, "#e5d2ad", 0.9 * aa)
        c.new_path()
        c.arc(0, -370, 44, PI * 0.9, PI * 2.1)
        col(c, ["#b96f4c", "#627d6c", "#d6a875"][k_], 0.9 * aa)
        c.set_line_width(14)
        c.stroke()
        c.restore()
    for i in range(3):
        box(c, 0, i * 6, W, 3, "#b96f4c", 0.4)
    cap(c, t, [(0.3, 3.5, "Her şeyini kaybeden biri"), (3.5, 6.5, "aslında neyi"), (6.5, 9.9, "kazanabilir?")], 130, 64, "#4a3020", family=SERIF, stroke="#e5d2ad", sw=8)


# B14 Topografik rölyef — coğrafya
def b14_setup():
    return {"n": noise(141, [300, 120, 40])}


@sty("B14 Topografik Rölyef · Coğrafya", setup=b14_setup)
def b14(c, t, st):
    rise = 0.15 + 0.85 * seg(t, 0, 5)
    sea = 0.35 + 0.15 * seg(t, 6, 9)
    h_ = st["n"] * rise
    pal = [(0, "#7dafc0"), (sea, "#7dafc0"), (sea + 0.01, "#d1b978"), (0.55, "#73966d"), (0.75, "#264b3c"), (0.9, "#9c7958"), (1, "#f2eee6")]
    img = lut_map(cv2.cvtColor((h_ * 255).astype(np.uint8), cv2.COLOR_GRAY2BGR), pal)
    lv = (h_ * 14).astype(np.uint8)
    edge = cv2.morphologyEx(lv, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0
    img[edge] = (img[edge] * 0.55).astype(np.uint8)
    paint_img(c, img)
    text(c, f"deniz seviyesi +{int(120 * seg(t, 6, 9))} m", 1860, 80, 40, "#1d3a3d", family=SANS, align="r")
    cap(c, t, [(0.3, 3.5, "Bu ülkenin bir yanı çöl"), (3.5, 6.5, "öbür yanı buzul"), (6.5, 9.9, "ve deniz yükselirse?")], CY, 58, "#ffffff", stroke="#264b3c", sw=10)


# B15 Röntgen anatomi — sağlık
@sty("B15 Röntgen Kesit · Sağlık", post=lambda im, t, st: glow(grain(im, 6, int(t * 20)), 0.6, 26))
def b15(c, t, st):
    box(c, 0, 0, W, H, "#071c32")
    for i in range(0, W, 60):
        line(c, [(i, 0), (i, H)], "#0c2a48", 1)
    sx = lerp(-100, W + 100, seg(t, 0.5, 4))
    c.save()
    c.translate(CX, 0)
    circ(c, 0, 200, 90, "#a9dde5", 0.15)
    rr(c, -170, 300, 340, 520, 120)
    col(c, "#a9dde5", 0.12)
    c.fill()
    if sx > CX - 200:
        line(c, [(0, 300), (0, 820)], "#eaf9f9", 12, 0.8)
        for k_ in range(6):
            c.new_path()
            c.arc(0, 420, 60 + k_ * 26, PI * 1.1, PI * 1.9)
            col(c, "#eaf9f9", 0.6)
            c.set_line_width(6)
            c.stroke()
        for x, y, rx, ry, h_, t0 in [(-60, 430, 50, 70, "#56a9c7", 2.5), (60, 430, 50, 70, "#56a9c7", 3.0), (-10, 480, 34, 40, "#ff4d6d", 3.5), (0, 640, 90, 50, "#22e58b", 4.5)]:
            g = seg(t, t0, t0 + 0.5)
            ell(c, x, y, rx, ry, h_, 0.6 * g * (0.8 + 0.2 * math.sin(t * 6)))
        for k_ in range(10):
            u = (t * 0.4 + k_ / 10) % 1
            circ(c, -10 + 90 * math.sin(u * 2 * PI), 480 + 300 * u, 5, "#22e58b", 0.8)
    c.restore()
    if t < 4.2:
        line(c, [(sx, 0), (sx, H)], "#6ee7f9", 6, 0.9)
    for k_ in range(10):
        line(c, [(1800, 200 + k_ * 60), (1830 if k_ % 5 else 1850, 200 + k_ * 60)], "#6ee7f9", 3)
    cap(c, t, [(0.5, 4, "Sekiz saat uyuduğunda"), (4, 7, "beyninde ve bedeninde"), (7, 9.9, "neler değişiyor?")], CY, 56, "#ffffff", stroke="#071c32", sw=8)


# B16 Anamorfik dünya — seyahat
@sty("B16 Anamorfik Perspektif · Seyahat", post=lambda im, t, st: grain(im, 4, 2))
def b16(c, t, st):
    lgrad(c, [(0, "#e9b96e"), (1, "#f1dfc1")])
    vx, vy = CX, 460
    z = (t * 0.35) % 1
    order = sorted(range(10), key=lambda k_: ((k_ / 10 + z) % 1))
    for k_ in order:
        d = ((k_ / 10 + z) % 1)
        s = 0.08 + d ** 2 * 3
        w_, h_ = 300 * s, 520 * s
        for side in (-1, 1):
            x = vx + side * (220 * s)
            poly(c, [(x, vy - h_ * 0.6), (x + side * w_, vy - h_ * 0.8), (x + side * w_, vy + h_ * 0.5), (x, vy + h_ * 0.4)])
            col(c, ["#c76f52", "#e9b96e", "#6e8c91"][k_ % 3], min(1, d * 3))
            c.fill()
    arch = 0.4 + seg(t, 0, 10) * 1.2
    c.new_path()
    c.rectangle(0, 0, W, H)
    c.move_to(vx - 300 * arch, H)
    c.line_to(vx - 300 * arch, vy - 200 * arch)
    c.arc(vx, vy - 200 * arch, 300 * arch, PI, 2 * PI)
    c.line_to(vx + 300 * arch, H)
    c.close_path()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    col(c, "#364d53", 0.85)
    c.fill()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    cap(c, t, [(0.3, 3.5, "Bu şehirde bir sokak"), (3.5, 6.5, "sanki başka bir gezegene"), (6.5, 9.9, "açılıyor gibi.")], CY, 58, "#f1dfc1", stroke="#364d53", sw=10)


# B17 Adli laboratuvar — suç dosyası
@sty("B17 Adli Laboratuvar · Suç", post=lambda im, t, st: vignette(grain(im, 5, int(t * 15)), 0.5))
def b17(c, t, st):
    box(c, 0, 0, W, H, "#202b31")
    poly(c, [(700, 0), (1220, 0), (1500, H), (420, H)])
    col(c, "#b9b7a7", 0.08)
    c.fill()
    box(c, 0, 700, W, 400, "#56666b")
    rr(c, 560, 300, 800, 460, 20)
    col(c, "#b9b7a7", 0.25)
    c.fill()
    for k_ in range(16):
        c.new_path()
        c.save()
        c.translate(960, 530)
        c.scale(1, 1.3)
        c.arc(0, 0, 14 + k_ * 9, 0.3 + k_ * 0.1, 2 * PI - 0.4)
        c.restore()
        col(c, "#2c3a40", 0.8)
        c.set_line_width(3)
        c.stroke()
    mx = 960 + 300 * math.cos(t * 0.6)
    my = 530 + 120 * math.sin(t * 0.9)
    circ(c, mx, my, 140, "#d6a65a", 0.12)
    circ(c, mx, my, 140)
    col(c, "#d6a65a")
    c.set_line_width(10)
    c.stroke()
    line(c, [(mx + 100, my + 100), (mx + 200, my + 200)], "#d6a65a", 24)
    for k_, x in enumerate((300, 1620)):
        if t > 2 + k_:
            poly(c, [(x - 50, 860), (x + 50, 860), (x, 780)])
            col(c, "#d6a65a")
            c.fill()
            text(c, str(k_ + 1), x, 850, 40, "#202b31", family=SANS)
    if t > 6:
        rr(c, 1350, 140, 460, 100, 12)
        col(c, "#8b514b", seg(t, 6, 6.4))
        c.fill()
        text(c, "EŞLEŞME %97", 1580, 210, 50, "#ffffff", family=MONO, a=seg(t, 6.1, 6.5))
    cap(c, t, [(0.3, 3.5, "Polis her delili inceledi"), (3.5, 6.5, "ama tek bir parmak izi"), (6.5, 9.9, "dosyayı değiştirdi.")], CY, 56, "#ffffff", family="Roboto", stroke="#202b31", sw=8)


# B18 İmkânsız geometri — felsefe
def iso(c, x, y, s, top, left, right):
    poly(c, [(x, y - s), (x + s * 0.87, y - s / 2), (x, y), (x - s * 0.87, y - s / 2)])
    col(c, top)
    c.fill()
    poly(c, [(x - s * 0.87, y - s / 2), (x, y), (x, y + s), (x - s * 0.87, y + s / 2)])
    col(c, left)
    c.fill()
    poly(c, [(x + s * 0.87, y - s / 2), (x, y), (x, y + s), (x + s * 0.87, y + s / 2)])
    col(c, right)
    c.fill()


@sty("B18 İmkânsız Geometri · Felsefe", post=lambda im, t, st: grain(im, 5, int(t * 10)))
def b18(c, t, st):
    box(c, 0, 0, W, H, "#1c2638")
    rgrad(c, CX, 300, 900, "#5d7187", None, 0.35, 0)
    c.save()
    c.translate(CX, 480)
    pts = []
    for i in range(12):
        a = i / 12 * 2 * PI + t * 0.25
        pts.append((300 * math.cos(a), 300 * math.sin(a) * 0.5 - 60 * math.sin(a * 3 + t)))
    for x, y in sorted(pts, key=lambda p: p[1]):
        iso(c, x, y, 72, "#d7c8a8", "#5d7187", "#a8bac3")
    c.restore()
    for k_ in range(3):
        iso(c, 300 + k_ * 660, 880 - 40 * math.sin(t + k_), 40, "#d7c8a8", "#5d7187", "#c17d62")
    cap(c, t, [(0.3, 3.5, "Geçmişini değiştirebilseydin,"), (3.5, 6.8, "bugünkü kişi"), (6.8, 9.9, "yine sen olur muydun?")], CY, 60, "#d7c8a8", family="Gelasio", stroke="#1c2638", sw=8)


# B19 Dev makro dünya — ilginç bilgi
@sty("B19 Dev Makro Dünya · İlginç Bilgi", post=lambda im, t, st: grain(im, 4, 3))
def b19(c, t, st):
    z = math.exp(3.2 * seg(t, 0.5, 7))
    box(c, 0, 0, W, H, "#f2e8d5")
    c.save()
    c.translate(CX, 540)
    c.scale(z, z)
    poly(c, [(-600, -40), (140, -40), (260, 0), (140, 40), (-600, 40)])
    col(c, "#d6a66d")
    c.fill()
    poly(c, [(140, -40), (260, 0), (140, 40)])
    col(c, "#526a78")
    c.fill()
    c.restore()
    if z > 8:
        a = cl((z - 8) / 10)
        box(c, 0, 0, W, H, "#2d3b45", a)
        for j in range(15):
            for i in range(22):
                x = i * 92 + (j % 2) * 46 + 20 * math.sin(t)
                y = j * 80 + 10
                c.new_path()
                for k_ in range(6):
                    an = k_ * PI / 3
                    (c.line_to if k_ else c.move_to)(x + 40 * math.cos(an), y + 40 * math.sin(an))
                c.close_path()
                col(c, "#8b9c8b", a * 0.8)
                c.set_line_width(4)
                c.stroke()
                circ(c, x, y, 6, "#c77c61", a)
    text(c, f"×{int(z)}", 1860, 80, 50, "#526a78" if z < 8 else "#f2e8d5", family=SANS, align="r")
    cap(c, t, [(0.3, 3.5, "Bir kalem ucunun içinde"), (3.5, 6.8, "katman katman"), (6.8, 9.9, "altıgen bir dünya var.")], CY, 58, "#ffffff", stroke="#2d3b45", sw=10)


# B20 Minyatür tiyatro seçimi — sen seç
@sty("B20 Minyatür Tiyatro Seçimi · Sen Seç", post=lambda im, t, st: vignette(glow(grain(im, 6, int(t * 15)), 0.4, 30), 0.5))
def b20(c, t, st):
    box(c, 0, 0, W, H, "#24243a")
    box(c, 200, 120, 1520, 760, "#51415f")
    box(c, 200, 760, 1520, 120, "#7a5a3a")
    for k_, (x, h_, t0) in enumerate(((680, "#c58a55", 1.0), (1240, "#7f9b9a", 2.0))):
        a = seg(t, t0, t0 + 0.6)
        poly(c, [(x - 40, 120), (x + 40, 120), (x + 220, 780), (x - 220, 780)])
        col(c, h_, 0.25 * a)
        c.fill()
        rr(c, x - 110, 380, 220, 380, 100)
        col(c, "#24243a")
        c.fill_preserve()
        col(c, h_, a)
        c.set_line_width(8)
        c.stroke()
        circ(c, x + 70, 580, 10, h_, a)
        text(c, "A" if k_ == 0 else "B", x, 340, 70, h_, family=DISP, a=a)
    c.save()
    c.translate(lerp(960, 680, seg(t, 6, 7.5)), 800)
    rr(c, -24, -110, 48, 110, 20)
    col(c, "#e6d8bc")
    c.fill()
    circ(c, 0, -130, 24, "#e6d8bc")
    c.restore()
    op = 1 - seg(t, 0, 1.2)
    cw = 760 * op + 120
    box(c, 200, 120, cw, 760, "#5a1c2a")
    box(c, 1720 - cw, 120, cw, 760, "#5a1c2a")
    box(c, 160, 80, 1600, 60, "#c58a55")
    cap(c, t, [(0.6, 3.5, "Önünde iki kapı var:"), (3.5, 6, "birinde özgürlük,"), (6, 9.9, "diğerinde ailen. Hangisi?")], CY, 60, "#ffffff", family=DISP, stroke="#24243a", sw=8, hl="#c58a55", hlw=("özgürlük",))
