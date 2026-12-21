"""4. liste: 20 tarz (D1-D20) — yatay 1920x1080."""
from ek import *
from reg import maker

STYLES = []
sty = maker(STYLES)
MONO, SANS, SERIF, DISP = "DejaVu Sans Mono", "Montserrat", "Lora", "Anton"
CX, CY = W / 2, 1000


def q(t, fps):
    return int(t * fps) / fps


# D1 1930'lar mürekkep karikatür (fırıncı) — fıkra
def d1_post(img, t, st):
    out = grain(img, 16, int(t * 12))
    if int(t * 12) % 7 == 0:
        out = (out * 0.92).astype(np.uint8)
    return vignette(out, 0.6)


@sty("D1 1930'lar Mürekkep Karikatür · Fıkra", post=d1_post)
def d1(c, t, st):
    t = q(t, 12)
    ink = "#1b1917"
    box(c, 0, 0, W, H, "#f4ead5")
    box(c, 0, 700, W, 380, "#d99b26", 0.35)
    rr(c, 1200, 240, 560, 460, 20)
    col(c, "#c84b31")
    c.fill()
    text(c, "FIRIN", 1480, 330, 70, "#f4ead5", family="Archivo Black")
    for k_ in range(3):
        ph = (t * 0.8 + k_ * 0.33) % 1
        c.new_path()
        c.move_to(1300 + k_ * 80, 240)
        for j in range(8):
            c.line_to(1300 + k_ * 80 + 30 * math.sin(j + t * 4), 240 - j * 30 * ph)
        col(c, "#6e8b74", 0.8)
        c.set_line_width(8)
        c.stroke()
    n = int(cl((t - 2) / 0.5, 0, 6))
    for k_ in range(n):
        x = 1050 - k_ * 160
        sq = 1 + 0.08 * math.sin(t * 10 + k_)
        c.save()
        c.translate(x, 760)
        c.scale(1 / sq, sq)
        rr(c, -45, -200, 90, 200, 40)
        col(c, ink)
        c.fill()
        circ(c, 0, -250, 55, ink)
        for s in (-1, 1):
            ell(c, s * 20, -260, 14, 22, "#ffffff")
            poly(c, [(s * 20, -260), (s * 20 + 12, -276), (s * 20 + 14, -248)])
            col(c, ink)
            c.fill()
        ell(c, 60, -110, 50, 14, "#ffffff")
        ell(c, 60, -110, 50, 14)
        col(c, ink)
        c.set_line_width(4)
        c.stroke()
        c.restore()
    c.save()
    c.translate(1480, 800)
    rr(c, -70, -220, 140, 220, 50)
    col(c, "#ffffff")
    c.fill_preserve()
    col(c, ink)
    c.set_line_width(8)
    c.stroke()
    circ(c, 0, -280, 70, "#f4d2a8")
    circ(c, 0, -280, 70)
    col(c, ink)
    c.stroke()
    ell(c, 0, -360, 70, 30, "#ffffff")
    for s in (-1, 1):
        ell(c, s * 24, -290, 12, 18, ink)
    c.restore()
    cap(c, t, [(0.3, 3.5, "Köyün en cimri fırıncısı"), (3.5, 6.5, "ekmek KOKUSUNU satınca"), (6.5, 9.9, "mahalle boş tabakla dizildi!")], CY, 64, "#f4ead5", family="Archivo Black", stroke=ink, sw=12)


# D2 Kazıma tahtası analog korku
def d2_post(img, t, st):
    out = grain(img, 8, int(t * 8))
    if int(t * 30) in (130, 131, 211):
        out = 255 - out
    return out


@sty("D2 Kazıma Tahtası · Korku", post=d2_post)
def d2(c, t, st):
    t8 = q(t, 8)
    box(c, 0, 0, W, H, "#09090b")
    r = random.Random(int(t8 * 8))
    z = 1 + 0.15 * seg(t, 0, 10)
    c.save()
    c.translate(CX, 540)
    c.scale(z, z)
    c.translate(-CX, -540)
    for i in range(70):
        y = 120 + i * 12
        line(c, [(660 + r.uniform(-4, 4), y + r.uniform(-2, 2)), (1260 + r.uniform(-4, 4), y + r.uniform(-2, 2))], "#eae6dc", 1.6, 0.55)
    gap = 300 * seg(t, 2, 5)
    box(c, CX - gap, 120, gap * 2 + 0.1, 840, "#09090b")
    for i in range(30):
        y = 200 + i * 24
        line(c, [(CX - gap + 20, y), (CX - gap + 60 + r.uniform(0, 30), y + 4)], "#8c887f", 1.5)
    if t > 5:
        a = seg(t, 5, 6.5)
        rr(c, CX - 40, 400, 80, 400, 30)
        col(c, "#eae6dc", 0.3 * a)
        c.fill()
        for s in (-1, 1):
            circ(c, CX + s * 14, 380, 5, "#9e1b1b", a)
    c.restore()
    cap(c, t, [(0.3, 3.5, "Gece 03.17'de"), (3.5, 6.5, "asansör kendi açılırsa"), (6.5, 9.9, "aynaya sakın bakma...")], CY, 62, "#eae6dc", family="Courier", stroke="#09090b", sw=6, hl="#9e1b1b", hlw=("sakın",))


# D3 Termal kızılötesi — bilim
def d3_post(img, t, st):
    out = d3_th(img, t)
    out[900:] = img[900:]
    return out


def d3_th(img, t):
    return grain(lut_map(cv2.GaussianBlur(img, (0, 0), 10), [(0, "#0b0726"), (0.3, "#3e1578"), (0.55, "#c91878"), (0.8, "#ff6b1a"), (1, "#fff36b")]), 6, int(t * 20))


@sty("D3 Termal Kızılötesi · Bilim", post=d3_post)
def d3(c, t, st):
    box(c, 0, 0, W, H, "#101010")
    lie = seg(t, 3, 6)
    c.save()
    c.translate(CX, 560)
    ell(c, 0, 0, 260, 330)
    c.set_source_rgba(0.55, 0.55, 0.55, 1)
    c.fill()
    rr(c, -330, 300, 660, 400, 160)
    c.set_source_rgba(0.45, 0.45, 0.45, 1)
    c.fill()
    for s in (-1, 1):
        ell(c, s * 95, -60, 50, 30)
        c.set_source_rgba(0.75, 0.75, 0.75, 1)
        c.fill()
    ell(c, 0, 60, 60 + 20 * lie, 80 + 20 * lie)
    g = 0.6 + 0.4 * lie
    c.set_source_rgba(g, g, g, 1)
    c.fill()
    c.restore()
    for s in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        line(c, [(CX + s[0] * 130, 620 + s[1] * 110), (CX + s[0] * 130, 620 + s[1] * 70)], "#ffffff", 5)
        line(c, [(CX + s[0] * 130, 620 + s[1] * 110), (CX + s[0] * 90, 620 + s[1] * 110)], "#ffffff", 5)
    text(c, f"BURUN: {33.8 + 1.6 * lie:.1f} °C", 1820, 90, 46, "#ffffff", family=MONO, align="r")
    cap(c, t, [(0.3, 3, "Yalan söylerken"), (3, 6.5, "burnun gerçekten ısınır."), (6.5, 9.9, "Termal kamera gösteriyor.")], CY, 56, "#ffffff", family=MONO, stroke="#000000", sw=8)


# D4 70'ler retro-fütüristik krom — uzay
@sty("D4 70'ler Krom Airbrush · Uzay", post=lambda im, t, st: grain(glow(im, 0.6, 30), 5, int(t * 12)))
def d4(c, t, st):
    lgrad(c, [(0, "#141026"), (0.55, "#2e4c80"), (0.72, "#e86f3a"), (0.73, "#141026"), (1, "#141026")])
    for i in range(18):
        y = 790 + ((i / 18 + t * 0.15) % 1) ** 2 * 300
        line(c, [(0, y), (W, y)], "#f6c86e", 2, 0.5)
    for i in range(-14, 15):
        line(c, [(CX + i * 30, 790), (CX + i * 260, H)], "#f6c86e", 2, 0.4)
    g = cairo.RadialGradient(CX - 120, 300, 30, CX, 420, 320)
    g.add_color_stop_rgba(0, 1, 1, 1, 1)
    g.add_color_stop_rgba(0.4, *hx("#d8e4f0")[:3], 1)
    g.add_color_stop_rgba(0.75, *hx("#2e4c80")[:3], 1)
    g.add_color_stop_rgba(1, *hx("#e86f3a")[:3], 1)
    c.set_source(g)
    c.arc(CX, 420, 300, 0, 2 * PI)
    c.fill()
    for k_ in range(5):
        c.new_path()
        c.save()
        c.translate(CX, 420)
        c.scale(1, 0.25)
        c.arc(0, 0, 300 - k_ * 30, 0, PI)
        c.restore()
        col(c, "#141026", 0.25)
        c.set_line_width(10)
        c.stroke()
    for k_, (x, y) in enumerate(((300, 160), (1600, 240), (1400, 620))):
        s = 30 + 20 * math.sin(t * 2 + k_)
        poly(c, [(x, y - s * 2), (x + s * 0.2, y - s * 0.2), (x + s * 2, y), (x + s * 0.2, y + s * 0.2), (x, y + s * 2), (x - s * 0.2, y + s * 0.2), (x - s * 2, y), (x - s * 0.2, y - s * 0.2)])
        col(c, "#ffffff", 0.9)
        c.fill()
    px = lerp(-100, 700, seg(t, 1, 8))
    poly(c, [(px, 640), (px + 160, 610), (px + 200, 640), (px + 160, 670)])
    col(c, "#d8e4f0")
    c.fill()
    cap(c, t, [(0.3, 3.5, "Jüpiter'e paraşütle atlasaydın,"), (3.5, 6.5, "elmas yağmuru altında"), (6.5, 9.9, "47. dakikada ne olurdu?")], CY, 58, "#d8e4f0", family="Archivo Black", stroke="#141026", sw=10)


# D5 Kinetik arşiv kolajı — tarih
def d5_setup():
    return {"bg": paper("#ddd3be", seed=505, var=0.2, fiber=0.2)}


@sty("D5 Kinetik Arşiv Kolajı · Tarih", post=lambda im, t, st: grain(im, 7, int(t * 12)), setup=d5_setup)
def d5(c, t, st):
    t = q(t, 12)
    paint_img(c, st["bg"])
    jump = [(0, 0), (-200, 60), (-500, -40)][min(2, int(t / 3.3))]
    c.save()
    c.translate(*jump)
    for k_, (x, y, w_, h_, rot) in enumerate(((300, 140, 600, 420, -0.06), (980, 180, 520, 600, 0.04), (1560, 260, 600, 380, -0.03))):
        c.save()
        c.translate(x + w_ / 2, y + h_ / 2)
        c.rotate(rot)
        box(c, -w_ / 2 + 12, -h_ / 2 + 14, w_, h_, "#1f1e1c", 0.35)
        box(c, -w_ / 2, -h_ / 2, w_, h_, "#f2efe6")
        for i in range(0, w_ - 40, 14):
            for j in range(0, h_ - 120, 14):
                v = 0.5 + 0.5 * math.sin(i * 0.02 + k_) * math.cos(j * 0.03)
                circ(c, -w_ / 2 + 20 + i, -h_ / 2 + 20 + j, 5 * v + 0.2, "#1f1e1c")
        text(c, ["TELGRAF 1908", "SINIR", "ÇEVİRİ HATASI"][k_], 0, h_ / 2 - 40, 40, "#1f1e1c", family=MONO)
        box(c, -60, -h_ / 2 - 18, 120, 36, "#c43e2f", 0.8)
        c.restore()
    hl = seg(t, 4, 5.5)
    box(c, 980, 720, 520 * hl + 0.1, 36, "#e8c547", 0.7)
    c.restore()
    cap(c, t, [(0.3, 3.3, "1908'de tek bir telgraf"), (3.3, 6.6, "yanlış çevrildi"), (6.6, 9.9, "ve sınırlar değişti.")], CY, 70, "#1f1e1c", family=DISP, stroke="#e8c547", sw=14)


# D6 Kasa fişi brütalizmi — ekonomi
@sty("D6 Kasa Fişi Brütalizmi · Ekonomi", post=lambda im, t, st: grain(im, 4, int(t * 20)))
def d6(c, t, st):
    box(c, 0, 0, W, H, "#c8c4ba")
    for i in range(0, W, 60):
        line(c, [(i, 0), (i, H)], "#b5b1a6", 1)
    up = 900 * seg(t, 0, 7)
    x0 = 700
    box(c, x0, H - up - 40, 520, up + 40, "#f3f1ec")
    rows = [("KAHVE", "100,00"), ("Çiftçi", "6,00"), ("Kavurma", "9,00"), ("Nakliye", "11,00"), ("Marka", "28,00"), ("Kira+Personel", "46,00")]
    for i, (a, b) in enumerate(rows):
        y = H - up + 60 + i * 80
        if y > H:
            continue
        text(c, a, x0 + 30, y, 38, "#141414", family=MONO, align="l")
        text(c, b, x0 + 490, y, 38, "#e63222" if i == 1 else "#141414", family=MONO, align="r")
        line(c, [(x0 + 30, y + 22), (x0 + 490, y + 22)], "#141414", 1, 0.3)
    y = H - up + 60 + 6 * 80 + 20
    for i in range(40):
        box(c, x0 + 40 + i * 11, y, 4 + (i * 7) % 5, 80, "#141414")
    text(c, f"%{int(6 * seg(t, 5, 7))}", 380, 560, 220, "#198754", family=DISP)
    text(c, "çiftçiye", 380, 640, 50, "#141414", family=MONO)
    cap(c, t, [(0.3, 3.5, "100 TL'lik kahve"), (3.5, 6.5, "çiftçiye sadece 6 TL"), (6.5, 9.9, "gerisi nereye?")], 120, 60, "#141414", family=MONO, stroke="#c8c4ba", sw=6, hl="#e63222", hlw=("6",))


# D7 Canlı kömür karakalem — psikoloji
def d7_setup():
    return {"p": paper("#eae3d5", seed=707, var=0.1, fiber=0.15)}


@sty("D7 Kömür Karakalem · Psikoloji", post=lambda im, t, st: cv2.min(cv2.GaussianBlur(im, (0, 0), 2.2), st["p"]), setup=d7_setup)
def d7(c, t, st):
    t = q(t, 10)
    box(c, 0, 0, W, H, "#ffffff")
    r = random.Random(int(t * 10))
    ghost = seg(t, 4, 6)
    c.save()
    c.translate(820, 560)
    for k_ in range(6):
        c.new_path()
        c.move_to(-60 + r.uniform(-4, 4), -260)
        c.curve_to(-80, -100, -110, 100, -90 + r.uniform(-6, 6), 300)
        c.move_to(60, -260)
        c.curve_to(80, -100, 110, 100, 90 + r.uniform(-6, 6), 300)
        col(c, "#1c1a19", (0.35 if k_ else 0.6) * (1 - 0.8 * ghost))
        c.set_line_width(3 + k_)
        c.stroke()
    circ(c, 0, -330, 70)
    col(c, "#1c1a19", 0.6 * (1 - 0.8 * ghost))
    c.set_line_width(6)
    c.stroke()
    c.restore()
    if ghost > 0:
        c.save()
        c.translate(1180, 620)
        c.scale(0.8, 0.8)
        for k_ in range(5):
            c.new_path()
            c.move_to(-120, 200)
            c.curve_to(-120, -100, 120, -100, 120, 200)
            col(c, "#1c1a19", 0.45 * ghost)
            c.set_line_width(4 + k_ * 2)
            c.stroke()
        circ(c, 0, -170, 70)
        col(c, "#1c1a19", 0.6 * ghost)
        c.set_line_width(6)
        c.stroke()
        c.restore()
        for i in range(30):
            circ(c, 900 + r.uniform(0, 300), 380 + r.uniform(0, 300), 3, "#b85d3b", 0.4 * ghost)
    cap(c, t, [(0.3, 3.5, "Yastığa başını koyduğun an"), (3.5, 6.5, "beynin 7 yıl önceki"), (6.5, 9.9, "o hatayı oynatır.")], CY, 60, "#1c1a19", family=SERIF, stroke="#eae3d5", sw=6, hl="#b85d3b", hlw=("hatayı",))


# D8 Herbaryum levhası — doğa
def d8_setup():
    return {"p": paper("#f5efe0", seed=808, var=0.08, fiber=0.14)}


@sty("D8 Herbaryum Levhası · Doğa", post=lambda im, t, st: grain(im, 4, 3), setup=d8_setup)
def d8(c, t, st):
    paint_img(c, st["p"])
    c.new_path()
    c.rectangle(80, 80, W - 160, H - 220)
    col(c, "#7a5230")
    c.set_line_width(3)
    c.stroke()
    ox, oy = 900, 340
    for k_ in range(8):
        a = PI * 0.15 + k_ * PI * 0.1
        pts = [(ox + 100 * math.cos(a) * (1 - j / 20) + j * 18 * math.cos(a) + 30 * math.sin(t * 1.5 + j * 0.4 + k_), oy + 130 + j * 22) for j in range(20)]
        line(c, pts, "#b9663f", 22 - k_ % 3 * 3)
        for j in range(2, 20, 3):
            circ(c, pts[j][0], pts[j][1], 5, "#f5efe0")
    ell(c, ox, oy, 150, 170, "#c47a54")
    ell(c, ox - 40, oy - 50, 40, 50, "#e2a07a", 0.6)
    for s in (-1, 1):
        circ(c, ox + s * 60, oy + 20, 18, "#f5efe0")
        circ(c, ox + s * 60, oy + 20, 8, "#2d4c3b")
    for i in range(20):
        line(c, [(140, 200 + i * 30), (160 if i % 5 else 180, 200 + i * 30)], "#7a5230", 2)
    text(c, "Octopus vulgaris", 1500, 220, 50, "#2d4c3b", family=SERIF, italic=True)
    text(c, "Lev. IX", 1500, 280, 34, "#7a5230", family=SERIF)
    lx = 1450 + 120 * math.sin(t * 0.7)
    for k_ in range(int(9 * seg(t, 2, 7))):
        circ(c, 1400 + (k_ % 3) * 40, 620 + (k_ // 3) * 30, 9, "#d49a2a")
    circ(c, lx, 650, 120, "#ffffff", 0.3)
    circ(c, lx, 650, 120)
    col(c, "#7a5230")
    c.set_line_width(8)
    c.stroke()
    cap(c, t, [(0.3, 3.5, "Ahtapot"), (3.5, 6.5, "tek beyinle değil,"), (6.5, 9.9, "dokuz beyinle düşünür.")], CY, 60, "#2d4c3b", family=SERIF, stroke="#f5efe0", sw=6)


# D9 Mat guaj mutfak — yemek
def d9_post(img, t, st):
    sm = cv2.pyrMeanShiftFiltering(cv2.resize(img, (W // 4, H // 4)), 6, 18)
    return mult(cv2.resize(sm, (W, H), interpolation=cv2.INTER_CUBIC), st["tx"])


@sty("D9 Mat Guaj Mutfak · Yemek", post=d9_post, setup=lambda: {"tx": tex(909, 0.88, 1.04, (30, 8, 2))})
def d9(c, t, st):
    box(c, 0, 0, W, H, "#faf3e3")
    box(c, 0, 720, W, 360, "#42281d")
    rr(c, CX - 330, 560, 660, 320, 60)
    col(c, "#4a6b41")
    c.fill()
    ell(c, CX, 560, 330, 70, "#e6a82e")
    for k_ in range(10):
        circ(c, CX - 260 + k_ * 56, 560 + 20 * math.sin(k_ + t * 3), 22, "#d6452e")
    for k_ in range(4):
        u = (t * 0.4 + k_ / 4) % 1
        c.new_path()
        c.arc(CX - 150 + k_ * 100, 460 - u * 300, 40 + u * 40, PI * 0.2, PI * 1.6)
        col(c, "#faf3e3", 0.8 * (1 - u))
        c.set_line_width(18)
        c.stroke()
        col(c, "#c9b48a", 0.5 * (1 - u))
        c.set_line_width(6)
        c.stroke()
    for k_ in range(18):
        u = ((t * 0.3 + k_ / 18) % 1)
        circ(c, 1500 + 40 * math.sin(k_), 200 + u * 360, 9, ["#d6452e", "#e6a82e", "#42281d"][k_ % 3])
    cap(c, t, [(0.3, 3.5, "Saray mutfağında"), (3.5, 6.5, "tek tatlı 14 saat pişerdi."), (6.5, 9.9, "Sır kimyadaydı.")], CY, 62, "#42281d", family=SERIF, stroke="#faf3e3", sw=10)


# D10 Manga ekran tonu — spor
def d10_post(img, t, st):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    dots = st["d"] < ((255 - g.astype(np.float32)) / 255 * 7) ** 2
    out = np.full_like(img, 247)
    out[dots] = (17, 14, 14)
    red = (img[:, :, 2].astype(np.int16) - img[:, :, 0]) > 80
    out[red] = img[red]
    yel = (img[:, :, 2].astype(np.int16) > 200) & (img[:, :, 0] < 80)
    out[yel] = img[yel]
    if int(t * 15) in (40, 41, 90):
        out = 255 - out
    return out


def d10_setup():
    yy, xx = np.mgrid[0:H, 0:W]
    return {"d": (((xx % 12) - 6) ** 2 + ((yy % 12) - 6) ** 2).astype(np.float32)}


@sty("D10 Manga Ekran Tonu · Spor", post=d10_post, setup=d10_setup)
def d10(c, t, st):
    box(c, 0, 0, W, H, "#e8e8e8")
    poly(c, [(0, 0), (1100, 0), (700, H), (0, H)])
    col(c, "#9a9a9a")
    c.fill()
    for i in range(50):
        a = i / 50 * 2 * PI
        line(c, [(1100 + 200 * math.cos(a), 500 + 200 * math.sin(a)), (1100 + 1500 * math.cos(a), 500 + 1500 * math.sin(a))], "#111111", 3)
    c.save()
    c.translate(1100 + 10 * math.sin(t * 30) * seg(t, 2.6, 2.8), 520)
    line(c, [(0, -100), (-60, 120), (-160, 220)], "#111111", 46)
    line(c, [(0, -100), (100, 140), (220, 120)], "#111111", 46)
    line(c, [(0, -240), (0, -60)], "#ff3b1f", 70)
    line(c, [(0, -220), (-150, -140)], "#111111", 36)
    line(c, [(0, -220), (160, -300)], "#111111", 36)
    circ(c, 10, -300, 60, "#111111")
    c.restore()
    for k_ in range(6):
        line(c, [(1250 + k_ * 40, 260 - k_ * 10), (1400 + k_ * 50, 200 - k_ * 20)], "#ff3b1f", 10)
    cap(c, t, [(0.3, 3.5, "35. KİLOMETRE"), (3.5, 6.5, "SENİ DURDURAN BACAK DEĞİL"), (6.5, 9.9, "BEYNİNDEKİ SAHTE FREN!")], CY, 76, "#ffb800", family=DISP, stroke="#0e0e11", sw=12)


# D11 CRT osiloskop — teknoloji
@sty("D11 CRT Osiloskop · Teknoloji", post=lambda im, t, st: chroma(scanlines(glow(im, 1.0, 14), 0.35, 3), 2))
def d11(c, t, st):
    box(c, 0, 0, W, H, "#070b08")
    rr(c, 360, 80, 1200, 820, 80)
    col(c, "#13261a")
    c.fill()
    for i in range(1, 10):
        line(c, [(360 + i * 120, 100), (360 + i * 120, 880)], "#1f3d29", 2)
    for j in range(1, 7):
        line(c, [(380, 80 + j * 117), (1540, 80 + j * 117)], "#1f3d29", 2)
    fr = 1 + 2 * seg(t, 2, 7)
    pts = [(CX + 420 * math.sin(fr * u * 2 * PI + t * 2), 490 + 300 * math.sin(3 * u * 2 * PI)) for u in [k_ / 400 for k_ in range(401)]]
    line(c, pts, "#39ff88", 4)
    line(c, [(380 + i * 3, 830 + 40 * math.sin(i * 0.08 - t * 10)) for i in range(386)], "#ffb000", 3, 0.8)
    text(c, "1 ms · 12 MİLYAR TRANSİSTÖR", CX, 160, 38, "#39ff88", family=MONO)
    cap(c, t, [(0.3, 3.5, "Ekrana dokunduğun"), (3.5, 6.5, "1 milisaniyede"), (6.5, 9.9, "içeride neler oluyor?")], CY, 56, "#39ff88", family=MONO, stroke="#070b08", sw=6)


# D12 Polimer hamur — çocuk masalı
def d12_post(img, t, st):
    out = mult(img, st["tx"])
    b = cv2.GaussianBlur(out, (0, 0), 9)
    m = st["m"]
    return (out * (1 - m) + b * m).astype(np.uint8)


def d12_setup():
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    return {"tx": tex(1212, 0.85, 1.05, (30, 10, 2)), "m": np.clip((380 - yy) / 300, 0, 1)[:, :, None]}


@sty("D12 Polimer Hamur · Çocuk", post=d12_post, setup=d12_setup)
def d12(c, t, st):
    t = q(t, 12)
    box(c, 0, 0, W, H, "#f2dfc4")
    for i in range(7):
        circ(c, 150 + i * 280, 180, 60, "#f2bd42", 0.4)
    box(c, 0, 720, W, 360, "#e06d44")
    box(c, 1300, 300, 400, 420, "#4e8a7c")
    rr(c, 1380, 360, 240, 200, 30)
    col(c, "#f2bd42")
    c.fill()
    for k_ in range(8):
        a = k_ / 8 * 2 * PI + t
        circ(c, 1500 + 70 * math.cos(a), 460 + 70 * math.sin(a), 14, "#f2dfc4")
    x = lerp(300, 1150, seg(t, 0.5, 7))
    j = random.Random(int(t * 12))
    c.save()
    c.translate(x + j.uniform(-3, 3), 680 + j.uniform(-2, 2))
    for k_ in range(14):
        a = PI + k_ / 13 * PI
        poly(c, [(130 * math.cos(a) * 0.9, 90 * math.sin(a) * 0.9), (180 * math.cos(a), 140 * math.sin(a)), (130 * math.cos(a + 0.2) * 0.9, 90 * math.sin(a + 0.2) * 0.9)])
        col(c, "#6b4c3b")
        c.fill()
    ell(c, 0, 0, 140, 90, "#8a6a52")
    ell(c, 140, 20, 60, 46, "#d8b896")
    circ(c, 190, 14, 12, "#2a1a10")
    circ(c, 140, -6, 8, "#2a1a10")
    c.restore()
    cap(c, t, [(0.3, 3.5, "Gölgesini kaybeden kirpi"), (3.5, 6.5, "gece yarısı"), (6.5, 9.9, "yıldız tamircisine gitti!")], CY, 62, "#faf3e6", family="Archivo Black", stroke="#6b4c3b", sw=12)


# D13 Taş kabartma ve güneş — kıssa
def d13_setup():
    return {"bg": paper("#dfd3be", seed=1313, var=0.2, fiber=0.25)}


@sty("D13 Taş Kabartma & Güneş · Kıssa", post=lambda im, t, st: grain(im, 5, int(t * 10)), setup=d13_setup)
def d13(c, t, st):
    paint_img(c, st["bg"])
    sun = lerp(-0.9, 0.9, seg(t, 0, 10))
    for k_ in range(24):
        x = k_ * 82
        poly(c, [(x, 40), (x + 41, 0), (x + 82, 40), (x + 41, 80)])
        col(c, "#a89578")
        c.set_line_width(4)
        c.stroke()
    for x, kind in ((560, 0), (960, 1), (1360, 2)):
        sh = 30 * sun
        c.save()
        c.translate(x + sh, 875)
        if kind == 1:
            rr(c, -160, -420, 320, 420, 30)
        else:
            rr(c, -60, -360, 120, 360, 40)
        col(c, "#5c4e3c", 0.35)
        c.fill()
        c.restore()
        c.save()
        c.translate(x, 860)
        if kind == 1:
            rr(c, -160, -420, 320, 420, 30)
            col(c, "#c4b498")
            c.fill()
            for i in range(5):
                box(c, -150, -400 + i * 80, 300, 40, "#d4a94e", 0.25)
        else:
            rr(c, -60, -360, 120, 360, 40)
            col(c, "#c4b498")
            c.fill()
            circ(c, 0, -400, 44, "#c4b498")
        c.restore()
    bx = CX + sun * 900
    poly(c, [(bx - 80, 0), (bx + 80, 0), (bx + 340, H), (bx - 340, H)])
    col(c, "#f8e4a8", 0.25)
    c.fill()
    for i in range(50):
        r = random.Random(i)
        circ(c, bx + r.uniform(-250, 250), (r.random() * H + t * 30) % H, 2.5, "#d4a94e", 0.7)
    cap(c, t, [(0.3, 3.5, "Kıtlık yılında"), (3.5, 6.5, "son ekmeğini veren fırıncı"), (6.5, 9.9, "ertesi sabah ne gördü?")], CY + 20, 60, "#f8f0dc", family=SERIF, stroke="#5c4e3c", sw=8)


# D14 Posta pulu ve mühür — coğrafya
def stamp_box(c, w, h_, fill):
    box(c, -w / 2, -h_ / 2, w, h_, "#ffffff")
    for i in range(int(w / 20) + 1):
        circ(c, -w / 2 + i * 20, -h_ / 2, 7, "#f2ebdc")
        circ(c, -w / 2 + i * 20, h_ / 2, 7, "#f2ebdc")
    for j in range(int(h_ / 20) + 1):
        circ(c, -w / 2, -h_ / 2 + j * 20, 7, "#f2ebdc")
        circ(c, w / 2, -h_ / 2 + j * 20, 7, "#f2ebdc")
    box(c, -w / 2 + 20, -h_ / 2 + 20, w - 40, h_ - 40, fill)


@sty("D14 Posta Pulu & Mühür · Coğrafya", post=lambda im, t, st: grain(im, 4, 3))
def d14(c, t, st):
    box(c, 0, 0, W, H, "#f2ebdc")
    for i in range(0, H, 90):
        line(c, [(0, i), (W, i)], "#e2d8c2", 2)
    for k_, (x, y, f, t0) in enumerate(((420, 400, "#1e4e79", 0.3), (860, 360, "#2d6a4f", 1.3), (1300, 420, "#d1493b", 2.3))):
        u = seg(t, t0, t0 + 0.3)
        if u <= 0:
            continue
        s = 1.4 - 0.4 * u
        c.save()
        c.translate(x, y)
        c.scale(s, s)
        c.rotate((k_ - 1) * 0.06)
        stamp_box(c, 320, 400, f)
        hills(c, -140, 140, 100, 80, k_, "#e09f3e", n=4, bottom=180)
        circ(c, 60, -80, 40, "#f2ebdc")
        c.restore()
    if t > 4:
        a = seg(t, 4, 4.15)
        c.save()
        c.translate(1100, 560)
        c.rotate(-0.2)
        circ(c, 0, 0, 170 * a + 1)
        col(c, "#1e4e79", 0.75)
        c.set_line_width(10)
        c.stroke()
        for k_ in range(5):
            line(c, [(-360, -60 + k_ * 30), (-170, -60 + k_ * 30 + 10 * math.sin(k_))], "#1e4e79", 6, 0.7 * a)
        text(c, "İKİ KITA", 0, 16, 54, "#1e4e79", family=SANS, a=0.8 * a)
        c.restore()
    cap(c, t, [(0.3, 3.5, "Hem iki kıtada"), (3.5, 6.5, "hem iki saat diliminde"), (6.5, 9.9, "yaşayan şehir hangisi?")], CY, 58, "#1e4e79", stroke="#f2ebdc", sw=8)


# D15 Floroskopi — sağlık
@sty("D15 Floroskopi Kesit · Sağlık", post=lambda im, t, st: glow(grain(im, 6, int(t * 20)), 0.7, 24))
def d15(c, t, st):
    box(c, 0, 0, W, H, "#050a12")
    scan = seg(t, 0.3, 3)
    c.save()
    c.translate(CX, 0)
    for s in (-1, 1):
        rr(c, s * 90 - 60, 80, 120, 900, 60)
        col(c, "#102a43" if scan < 1 else "#6ee7f9", 0.6 if scan < 1 else 0.18)
        c.fill()
        if scan > 0:
            line(c, [(s * 90, 100), (s * 90, 500), (s * 90 + 5, 940)], "#6ee7f9", 14, 0.7 * scan)
        pump = 0.5 + 0.5 * math.sin(t * 4)
        ell(c, s * 90 - s * 10, 640, 50 + 10 * pump, 120, "#22e58b", 0.5 * seg(t, 3, 4))
        for k_ in range(8):
            u = (t * 0.5 + k_ / 8) % 1
            circ(c, s * 90 + 20, 900 - u * 800, 6, "#22e58b" if t < 6.5 else "#ff4d6d", 0.9 * seg(t, 3, 4))
    c.restore()
    if scan < 1:
        box(c, 0, scan * H - 4, W, 8, "#6ee7f9", 0.9)
    for k_ in range(18):
        line(c, [(80, 60 + k_ * 50), (100 if k_ % 5 else 120, 60 + k_ * 50)], "#6ee7f9", 3)
    cap(c, t, [(0.3, 3.5, "Günde 10 saat oturmak"), (3.5, 6.5, "bacaktaki ikinci kalbi"), (6.5, 9.9, "sessizce kapatıyor.")], CY, 56, "#6ee7f9", family="Inter", stroke="#050a12", sw=6, hl="#ff4d6d", hlw=("kapatıyor",))


# D16 Modern ukiyo-e — seyahat
def d16_setup():
    return {"p": paper("#f3ead8", seed=1616, var=0.08, fiber=0.18)}


@sty("D16 Ukiyo-e Ahşap Baskı · Seyahat", post=lambda im, t, st: cv2.min(im, st["p"]), setup=d16_setup)
def d16(c, t, st):
    lgrad(c, [(0, "#f3c9a8"), (0.5, "#ffffff"), (1, "#ffffff")])
    circ(c, 1450, 260, 120, "#c94a32")
    for k_ in range(3):
        x = (k_ * 700 + t * 30) % (W + 400) - 200
        rr(c, x, 140 + k_ * 50, 380, 30, 15)
        col(c, "#ffffff", 0.9)
        c.fill()
    for k_, (y, h_, sp) in enumerate(((560, "#7c9a82", 20), (700, "#1c3d5a", 60), (860, "#2a2623", 110))):
        off = (t * sp) % 400
        c.new_path()
        c.move_to(-800, H)
        for i in range(-2, 9):
            x = i * 400 - off
            c.line_to(x, y)
            c.curve_to(x + 100, y - 140, x + 300, y - 140, x + 400, y)
        c.line_to(W + 400, H)
        c.close_path()
        col(c, h_)
        c.fill()
        if k_ == 1:
            for i in range(-2, 9):
                c.new_path()
                c.arc(i * 400 - off + 200, y - 90, 40, PI, 2.2 * PI)
                col(c, "#ffffff")
                c.set_line_width(8)
                c.stroke()
        if k_ == 0:
            c.save()
            c.translate(520, 560)
            poly(c, [(-160, 0), (0, -120), (160, 0)])
            col(c, "#2a2623")
            c.fill()
            box(c, -120, 0, 240, 120, "#c94a32")
            c.restore()
    cap(c, t, [(0.3, 3.5, "1300 yıldır aynı ailenin"), (3.5, 6.5, "işlettiği gizli"), (6.5, 9.9, "kaplıca kasabası")], CY, 58, "#f3ead8", family="Gelasio", stroke="#1c3d5a", sw=10)


# D17 Mantar pano, polaroid, kırmızı ip — suç
@sty("D17 Polaroid & Kırmızı İp · Suç", post=lambda im, t, st: vignette(grain(im, 6, int(t * 15)), 0.7))
def d17(c, t, st):
    box(c, 0, 0, W, H, "#1c1917")
    box(c, 160, 60, 1600, 840, "#8c6846")
    rgrad(c, 1200, 200, 900, "#e0b96a", None, 0.4, 0)
    pols = [(420, 300, -0.08), (1000, 260, 0.05), (1520, 360, -0.04), (700, 680, 0.06), (1300, 700, -0.06)]
    for k_, (x, y, rot) in enumerate(pols):
        c.save()
        c.translate(x, y)
        c.rotate(rot)
        box(c, -130, -150, 260, 300, "#efe9dc")
        box(c, -110, -130, 220, 210, "#5a5048")
        rr(c, -40, -60, 80, 140, 30)
        col(c, "#3a332e")
        c.fill()
        circ(c, 0, -80, 34, "#3a332e")
        if k_ == 2:
            red = 1 - seg(t, 6, 7)
            box(c, -110, 90, 220 * red + 0.1, 40, "#1c1917")
            text(c, "D.B.C.", 0, 125, 34, "#1c1917", family=MONO, a=1 - red)
        c.restore()
    u = seg(t, 1, 7) * (len(pols) - 1)
    for i in range(len(pols) - 1):
        if u > i:
            (x1, y1, _), (x2, y2, _) = pols[i], pols[i + 1]
            f = cl(u - i)
            line(c, [(x1, y1 - 140), (lerp(x1, x2, f), lerp(y1, y2, f) - 140)], "#c92a2a", 5)
    for x, y, _ in pols:
        circ(c, x, y - 140, 12, "#e0b96a")
    cap(c, t, [(0.3, 3.5, "1971'de uçaktan atlayan yolcu"), (3.5, 6.5, "geriye bir kravat bıraktı"), (6.5, 9.9, "50 yıl sonra konuştu.")], CY, 54, "#efe9dc", family="Courier", stroke="#1c1917", sw=8)


# D18 Art Deco altın — felsefe
@sty("D18 Art Deco Altın · Felsefe", post=lambda im, t, st: glow(grain(im, 4, int(t * 10)), 0.4, 20))
def d18(c, t, st):
    box(c, 0, 0, W, H, "#0b1d1b")
    z = math.exp(1.2 * seg(t, 0, 10))
    for k_ in range(8):
        s = (0.25 + k_ * 0.25) * z % 3.2 + 0.05
        w_, h_ = 520 * s, 720 * s
        c.new_path()
        c.move_to(CX - w_ / 2, 540 + h_ / 2)
        c.line_to(CX - w_ / 2, 540 - h_ / 4)
        c.arc(CX, 540 - h_ / 4, w_ / 2, PI, 2 * PI)
        c.line_to(CX + w_ / 2, 540 + h_ / 2)
        col(c, "#d8b26e", cl(1.3 - s / 3))
        c.set_line_width(4 + s * 3)
        c.stroke()
    for i in range(24):
        a = PI + i / 23 * PI
        line(c, [(CX + 80 * math.cos(a), 600 + 80 * math.sin(a)), (CX + 400 * math.cos(a), 600 + 400 * math.sin(a))], "#d8b26e", 2, 0.5)
    rr(c, CX - 16, 760, 32, 110, 14)
    col(c, "#f3e7ce")
    c.fill()
    circ(c, CX, 740, 18, "#f3e7ce")
    op = seg(t, 1, 4)
    for s in (-1, 1):
        x0 = CX + s * 230 * op
        poly(c, [(x0, 300), (x0 + s * 230, 300), (x0 + s * 230, 900), (x0, 900)])
        col(c, "#153e3b")
        c.fill()
        line(c, [(x0 + s * 30, 330), (x0 + s * 200, 330), (x0 + s * 200, 870), (x0 + s * 30, 870), (x0 + s * 30, 330)], "#d8b26e", 4)
    cap(c, t, [(0.3, 3.5, "Her tahtası değişen gemi"), (3.5, 6.5, "hâlâ aynı gemi mi?"), (6.5, 9.9, "Peki ya sen?")], CY, 58, "#d8b26e", family="Gelasio", stroke="#0b1d1b", sw=6)


# D19 Bauhaus kinetik geometri — paradoks
@sty("D19 Bauhaus Kinetik Geometri · Paradoks", post=lambda im, t, st: grain(im, 4, 1))
def d19(c, t, st):
    box(c, 0, 0, W, H, "#f1ece1")
    pal = ["#d93829", "#1d4e89", "#ebb92f", "#181818"]
    n = int(cl(t / 0.2, 0, 23))
    if t > 5:
        u = seg(t, 5, 6)
        a1, a2 = -PI / 2 + 4 / 23 * 2 * PI, -PI / 2 + 17 / 23 * 2 * PI
        line(c, [(640 + 340 * math.cos(a1), 500 + 340 * math.sin(a1)), (640 + 340 * math.cos(a2), 500 + 340 * math.sin(a2))], "#d93829", 10, u)
    for k_ in range(n):
        a = k_ / 23 * 2 * PI - PI / 2
        x, y = 640 + 340 * math.cos(a), 500 + 340 * math.sin(a)
        s = max(pop(t, k_ * 0.2, 0.25), 0.02)
        c.save()
        c.translate(x, y)
        c.scale(s, s)
        if k_ % 3 == 0:
            circ(c, 0, 0, 34, pal[k_ % 4])
        elif k_ % 3 == 1:
            box(c, -30, -30, 60, 60, pal[k_ % 4])
        else:
            poly(c, [(0, -36), (34, 26), (-34, 26)])
            col(c, pal[k_ % 4])
            c.fill()
        c.restore()
    p = 50.7 * seg(t, 4.6, 7)
    c.save()
    c.translate(1450, 480)
    if p > 0.2:
        c.new_path()
        c.move_to(0, 0)
        c.arc(0, 0, 260, -PI / 2, -PI / 2 + 2 * PI * p / 100)
        c.close_path()
        col(c, "#1d4e89")
        c.fill()
    c.new_path()
    c.arc(0, 0, 260, 0, 2 * PI)
    col(c, "#181818")
    c.set_line_width(8)
    c.stroke()
    text(c, f"%{p:.1f}", 0, 30, 100, "#ebb92f", family=DISP)
    c.restore()
    cap(c, t, [(0.3, 3.5, "23 kişilik bir odada"), (3.5, 6.5, "iki kişinin doğum günü aynı"), (6.5, 9.9, "olma ihtimali %50'den fazla!")], CY, 60, "#181818", family="Archivo Black", stroke="#f1ece1", sw=8, hl="#d93829", hlw=("%50'den",))


# D20 Kutu oyunu kart seçimi — sen seç
@sty("D20 Kutu Oyunu Kart Seçimi · Sen Seç", post=lambda im, t, st: vignette(grain(im, 6, int(t * 15)), 0.55))
def d20(c, t, st):
    box(c, 0, 0, W, H, "#4a2e1b")
    rr(c, 100, 60, 1720, 900, 40)
    col(c, "#1b3d32")
    c.fill()
    rgrad(c, CX, 300, 900, "#f8e7b0", None, 0.3, 0)
    for k_, (x, lab, sub, t0) in enumerate(((620, "A", "Kapıyı aç", 1.0), (1300, "B", "Bacadan kaç", 1.6))):
        u = seg(t, t0, t0 + 0.6)
        if u <= 0:
            continue
        fl = seg(t, t0 + 0.6, t0 + 1.3)
        flip = max(abs(math.cos(fl * PI)), 0.02)
        face = fl > 0.5
        c.save()
        c.translate(x, lerp(1200, 500, u))
        c.scale(flip, 1)
        rr(c, -210, -310, 420, 620, 24)
        col(c, "#f5eedb" if face else "#b5332a")
        c.fill_preserve()
        col(c, "#d4a34a")
        c.set_line_width(10)
        c.stroke()
        if face:
            text(c, lab, 0, -170, 110, "#22252a", family=SERIF)
            hills(c, -170, 170, 40, 120, k_ + 3, "#1b3d32", n=4, bottom=160)
            text(c, sub, 0, 250, 46, "#22252a", family=SERIF)
        else:
            circ(c, 0, 0, 60, "#d4a34a")
        c.restore()
    if t > 5:
        c.save()
        c.translate(CX, 860)
        circ(c, 0, 0, 70, "#d4a34a")
        line(c, [(0, 0), (60 * math.sin(t * 3), -60 * math.cos(t * 3))], "#22252a", 8)
        c.restore()
        text(c, f"{max(0, 3 - int(t - 5))}", CX + 140, 890, 80, "#f5eedb", family=DISP)
    cap(c, t, [(0.3, 3.5, "Kapı çalıyor."), (3.5, 6.5, "Elinde fener tutan yabancı."), (6.5, 9.9, "A mı, B mi? Yoruma yaz.")], 130, 58, "#f5eedb", family=SERIF, stroke="#1b3d32", sw=8)
