"""3. liste: 20 tarz (C1-C20) — yatay 1920x1080."""
from ek import *
from reg import maker

STYLES = []
sty = maker(STYLES)
MONO, SANS, SERIF, DISP = "DejaVu Sans Mono", "Montserrat", "Lora", "Anton"
CX, CY = W / 2, 1000


def q(t, fps):
    return int(t * fps) / fps


def blob(c, x, y, r, t, seed, n=9, amp=0.18):
    pts = []
    for i in range(n):
        a = i / n * 2 * PI
        rr_ = r * (1 + amp * math.sin(t * 1.3 + seed + i * 1.7) + amp * 0.5 * math.cos(t * 0.7 + i * 2.3 + seed))
        pts.append((x + rr_ * math.cos(a), y + rr_ * math.sin(a)))
    c.new_path()
    P = pts + pts[:3]
    c.move_to((P[0][0] + P[1][0]) / 2, (P[0][1] + P[1][1]) / 2)
    for i in range(1, n + 1):
        c.curve_to(P[i][0], P[i][1], P[i][0], P[i][1], (P[i][0] + P[i + 1][0]) / 2, (P[i][1] + P[i + 1][1]) / 2)
    c.close_path()


# C1 Camlı arayüz katmanları — teknoloji
@sty("C1 Camlı Arayüz Katmanları · Teknoloji", post=lambda im, t, st: glow(im, 0.5, 30))
def c1(c, t, st):
    box(c, 0, 0, W, H, "#0a0a0f")
    rgrad(c, 1400, 300, 700, "#6b8aff", None, 0.35, 0)
    rgrad(c, 500, 800, 600, "#a8c5ff", None, 0.2, 0)
    for k_ in range(3):
        u = seg(t, 0.4 + k_ * 0.9, 1.2 + k_ * 0.9)
        x = 520 + k_ * 120 + (1 - u) * 900
        y = 230 + k_ * 150
        rr(c, x, y, 820, 300, 34)
        col(c, "#1c1c28", 0.75 * u)
        c.fill_preserve()
        col(c, "#a8c5ff", 0.6 * u)
        c.set_line_width(2)
        c.stroke()
        text(c, ["Bildirim", "Sonsuz akış", "Ödül döngüsü"][k_], x + 40, y + 80, 44, "#e8f0ff", family="Inter", align="l", a=u)
        text(c, f"KATMAN {k_ + 1}", x + 780, y + 80, 28, "#6b8aff", family=MONO, align="r", a=u)
        rr(c, x + 40, y + 140, 500 * u + 20, 18, 9)
        col(c, "#6b8aff", 0.8 * u)
        c.fill()
    cap(c, t, [(0.3, 3.5, "Bu uygulama seni"), (3.5, 6.5, "neden bu kadar tutuyor?"), (6.5, 9.9, "3 katmanlı tuzak.")], CY, 54, "#ffffff", family="Inter", stroke="#0a0a0f", sw=6)


# C2 Kil stop-motion — çocuk masalı
def c2_setup():
    return {"tx": tex(22, 0.84, 1.06, (40, 12, 3))}


@sty("C2 Kil Stop-Motion · Çocuk", post=lambda im, t, st: mult(im, st["tx"]), setup=c2_setup)
def c2(c, t, st):
    t = q(t, 8)
    box(c, 0, 0, W, H, "#f5e6d3")
    rgrad(c, 400, 200, 900, "#ffffff", None, 0.5, 0)
    hills(c, -40, W + 40, 820, 80, 21, "#d4a373", n=5, bottom=H + 10)
    for i in range(6):
        x = (i * 380 + t * 260) % (W + 300) - 150
        line(c, [(x, 300 + i * 70), (x + 160, 300 + i * 70)], "#e8d5b7", 10)
    lift = seg(t, 2, 7)
    bx = lerp(500, 1300, lift)
    by = 760 - 380 * lift + 20 * math.sin(t * 6)
    j = random.Random(int(t * 8))
    c.save()
    c.translate(bx + j.uniform(-3, 3), by + j.uniform(-3, 3))
    blob(c, 0, 0, 90, t, 1, amp=0.06)
    col(c, "#8b5e3c")
    c.fill()
    flap = math.sin(t * 14) * 0.6 * (lift > 0.05)
    c.save()
    c.rotate(-0.4 + flap)
    ell(c, -30, -60, 70, 28, "#6e4428")
    c.restore()
    circ(c, 50, -30, 46, "#8b5e3c")
    circ(c, 66, -40, 12, "#2c1810")
    poly(c, [(90, -26), (130, -18), (92, -10)])
    col(c, "#e09f3e")
    c.fill()
    c.restore()
    cap(c, t, [(0.3, 3.5, "Küçük kil kuş"), (3.5, 6.5, "rüzgâra karşı"), (6.5, 9.9, "uçmayı öğrendi.")], CY, 62, "#f5e6d3", family="Archivo Black", stroke="#2c1810", sw=12)


# C3 Neon ızgara glitch — bilim
def c3_post(img, t, st):
    out = glow(img, 0.9, 20)
    if int(t * 7) % 5 == 0:
        r = random.Random(int(t * 30))
        for _ in range(6):
            y = r.randint(0, H - 40)
            out[y:y + 30] = np.roll(out[y:y + 30], r.randint(-60, 60), axis=1)
        out = chroma(out, 8)
    return out


@sty("C3 Neon Izgara Glitch · Bilim", post=c3_post)
def c3(c, t, st):
    box(c, 0, 0, W, H, "#0d0d12")
    hz = 480
    warp = seg(t, 4, 7)
    for i in range(-30, 31):
        line(c, [(CX + i * 20, hz), (CX + i * 160, H)], "#00f5ff", 2, 0.6)
    for k_ in range(14):
        d = ((k_ / 14 + t * 0.3) % 1) ** 2
        y = hz + d * (H - hz)
        pts = [(x, y + warp * 60 * math.sin(x / 120 + t * 4) * d) for x in range(0, W + 40, 40)]
        line(c, pts, "#ff00aa", 2, 0.7)
    for i in range(-20, 21):
        line(c, [(CX + i * 20, hz), (CX + i * 120, 0)], "#1a1a2e", 1)
    x = (t * 500) % (W + 200) - 100
    for k_ in range(10):
        circ(c, x - k_ * 26, 330, 18 - k_ * 1.5, "#00f5ff", 0.8 - k_ * 0.08)
    circ(c, x, 330, 18, "#ffffff")
    text(c, f"v = {0.5 + 0.49 * warp:.2f} c", 1800, 90, 46, "#00f5ff", family=MONO, align="r")
    cap(c, t, [(0.3, 3.5, "Işık hızında ne olur?"), (3.5, 6.5, "Izgara bozulunca"), (6.5, 9.9, "görüyorsun.")], CY, 56, "#00f5ff", family=MONO, stroke="#0d0d12", sw=6)


# C4 Halftone dosya — suç/gizem
def c4_post(img, t, st):
    ht = halftone(img, 12, (30, 30, 30), (225, 236, 244))
    m = (img[:, :, 2].astype(np.int16) - img[:, :, 1]) > 60
    ht[m] = img[m]
    ht[900:] = img[900:]
    return grain(ht, 6, int(t * 12))


@sty("C4 Halftone Dosya · Gizem", post=c4_post)
def c4(c, t, st):
    box(c, 0, 0, W, H, "#e6e0d0")
    z = 1 + 0.4 * seg(t, 0, 8)
    c.save()
    c.translate(800, 480)
    c.scale(z, z)
    c.translate(-800, -480)
    lgrad(c, [(0, "#bdbdbd"), (1, "#5a5a5a")], 0, 120, 0, 760, rect=(360, 120, 880, 640))
    for x in (560, 800, 1040):
        circ(c, x, 380, 60, "#3a3a3a")
        rr(c, x - 80, 450, 160, 260, 60)
        col(c, "#3a3a3a")
        c.fill()
    circ(c, 1040, 380, 90)
    col(c, "#c41e3a")
    c.set_line_width(8)
    c.stroke()
    c.restore()
    if t > 4:
        s = max(pop(t, 4, 0.2), 0.02)
        c.save()
        c.translate(1500, 760)
        c.rotate(-0.2)
        c.scale(s, s)
        rr(c, -260, -80, 520, 160, 10)
        col(c, "#c41e3a")
        c.set_line_width(10)
        c.stroke()
        text(c, "ÇÖZÜLMEDİ", 0, 28, 74, "#c41e3a", family=SANS)
        c.restore()
    text(c, "DOSYA 1987/37", 1500, 200, 44, "#1a1a1a", family=MONO)
    cap(c, t, [(0.3, 3.5, "Bu fotoğraf"), (3.5, 6.5, "37 yıldır çözülemedi."), (6.5, 9.9, "Noktalara bak.")], CY, 60, "#1a1a1a", family=MONO, stroke="#f5f0e6", sw=8)


# C5 Organik sıvı morph — psikoloji
@sty("C5 Organik Sıvı Morph · Psikoloji", post=lambda im, t, st: glow(im, 0.2, 40))
def c5(c, t, st):
    lgrad(c, [(0, "#0d1b2a"), (1, "#1b263b")])
    spread = seg(t, 1, 5) * (1 - seg(t, 6.5, 9))
    for k_ in range(6):
        a = k_ / 6 * 2 * PI + t * 0.2
        x = CX + spread * 420 * math.cos(a)
        y = 500 + spread * 220 * math.sin(a)
        blob(c, x, y, 140 + 60 * spread, t, k_ * 3, amp=0.22)
        col(c, ["#415a77", "#778da9", "#e0e1dd"][k_ % 3], 0.55)
        c.fill()
    blob(c, CX, 500, 160 - 60 * spread, t, 99, amp=0.12)
    col(c, "#e0e1dd", 0.9)
    c.fill()
    cap(c, t, [(0.3, 3.5, "Kaygı bir sıvı gibi"), (3.5, 6.5, "her yere yayılır."), (6.5, 9.9, "Ama geri toplanabilir.")], CY, 56, "#e0e1dd", stroke="#0d1b2a", sw=6)


# C6 Ahşap oyma baskı — tarih/efsane
def c6_setup():
    return {"tx": tex(66, 0.75, 1.05, (60, 8, 2))}


@sty("C6 Ahşap Oyma Baskı · Efsane", post=lambda im, t, st: mult(grain(im, 8, int(t * 8)), st["tx"]), setup=c6_setup)
def c6(c, t, st):
    box(c, 0, 0, W, H, "#e8d5b8")
    for i in range(0, 700, 22):
        line(c, [(0, i), (W, i + 30 * math.sin(i))], "#1a0f0a", 5, 0.7)
    circ(c, 1450, 240, 130, "#f5e6d3")
    for k_ in range(18):
        a = k_ / 18 * 2 * PI + t * 0.1
        line(c, [(1450 + 150 * math.cos(a), 240 + 150 * math.sin(a)), (1450 + 230 * math.cos(a), 240 + 230 * math.sin(a))], "#1a0f0a", 8)
    hills(c, -40, W + 40, 700, 100, 61, "#1a0f0a", n=6, bottom=H + 10)
    vanish = seg(t, 5, 8)
    c.save()
    c.translate(800, 760)
    poly(c, [(-80, 0), (-60, -300), (60, -300), (80, 0)])
    col(c, "#8b4513", 1 - vanish)
    c.fill()
    circ(c, 0, -350, 60, "#8b4513", 1 - vanish)
    poly(c, [(-60, -400), (-40, -470), (-10, -420), (10, -480), (30, -420), (60, -470), (60, -400)])
    col(c, "#d2b48c", 1 - vanish)
    c.fill()
    for i in range(10):
        line(c, [(-50, -280 + i * 28), (50, -270 + i * 28)], "#1a0f0a", 4, (1 - vanish) * 0.7)
    c.restore()
    cap(c, t, [(0.3, 3.5, "Bu kral bir gece"), (3.5, 6.5, "ortadan kayboldu."), (6.5, 9.9, "Geriye bu baskı kaldı.")], CY, 62, "#f5e6d3", family=SERIF, stroke="#1a0f0a", sw=10)


# C7 İzometrik mini dünya — coğrafya
def isobox(c, x, y, w, d, h_, top, l, r):
    poly(c, [(x, y - h_), (x + w * 0.87, y - h_ - w / 2), (x + w * 0.87 - d * 0.87, y - h_ - w / 2 - d / 2), (x - d * 0.87, y - h_ - d / 2)])
    col(c, top)
    c.fill()
    poly(c, [(x, y), (x, y - h_), (x - d * 0.87, y - h_ - d / 2), (x - d * 0.87, y - d / 2)])
    col(c, l)
    c.fill()
    poly(c, [(x, y), (x, y - h_), (x + w * 0.87, y - h_ - w / 2), (x + w * 0.87, y - w / 2)])
    col(c, r)
    c.fill()


@sty("C7 İzometrik Mini Ada · Coğrafya", post=lambda im, t, st: grain(im, 3, 1))
def c7(c, t, st):
    box(c, 0, 0, W, H, "#e8f4f8")
    for i in range(10):
        y = 640 + i * 40
        line(c, [(0, y + 8 * math.sin(t * 2 + i)), (W, y + 8 * math.sin(t * 2 + i + 2))], "#a8dadc", 4, 0.7)
    isobox(c, CX - 240, 860, 560, 560, 60, "#a8dadc", "#457b9d", "#1d3557")
    isobox(c, CX - 200, 790, 460, 460, 30, "#cfe8c9", "#9cc69a", "#7fae7d")
    r = random.Random(7)
    for k_ in range(9):
        u = seg(t, 0.5 + k_ * 0.4, 1.2 + k_ * 0.4)
        gx, gy = r.uniform(0.2, 0.8), r.uniform(0.2, 0.8)
        x = CX - 200 + gx * 460 * 0.87 - gy * 460 * 0.87
        y = 760 - gx * 230 - gy * 230
        isobox(c, x, y, 50, 50, 140 * u * r.uniform(0.5, 1.4) + 1, ["#457b9d", "#e63946", "#f4a261"][k_ % 3], "#1d3557", "#a8dadc")
    cap(c, t, [(0.3, 3.5, "Bu ada neden"), (3.5, 6.5, "hiçbir haritada yoktu?"), (6.5, 9.9, "Mini dünyada gez.")], CY, 56, "#1d3557", stroke="#e8f4f8", sw=8)


# C8 Karanlık webcomic panel — korku
@sty("C8 Karanlık Webcomic · Korku", post=lambda im, t, st: grain(im, 8, int(t * 12)))
def c8(c, t, st):
    t = q(t, 12)
    box(c, 0, 0, W, H, "#0d0d0d")
    for k_, (x, y, w_, h_, t0) in enumerate([(80, 80, 560, 820, 0.2), (680, 80, 560, 820, 2.2), (1280, 80, 560, 820, 4.5)]):
        a = seg(t, t0, t0 + 0.5)
        if a <= 0:
            continue
        c.save()
        c.rectangle(x, y, w_, h_)
        c.clip()
        box(c, x, y, w_, h_, "#2a2a2a")
        if k_ < 2:
            rr(c, x + 160, y + 160, 240, 560, 6)
            col(c, "#c0c0c0")
            c.fill()
            if k_ == 0:
                circ(c, x + 360, y + 460, 14, "#0d0d0d")
                text(c, "03:00", x + w_ / 2, y + 100, 70, "#ffffff", family=MONO)
            else:
                box(c, x + 280, y + 160, 120, 560, "#0d0d0d")
        else:
            box(c, x, y, w_, h_, "#0d0d0d")
            for i in range(30):
                line(c, [(x + w_ / 2, y + 380), (x + w_ / 2 + 600 * math.cos(i * 0.21), y + 380 + 600 * math.sin(i * 0.21))], "#ffffff", 2, 0.15)
            for s in (-1, 1):
                ell(c, x + w_ / 2 + s * 60, y + 380, 26, 12, "#8b0000")
        c.restore()
        c.new_path()
        c.rectangle(x, y, w_, h_)
        col(c, "#ffffff", a)
        c.set_line_width(8)
        c.stroke()
    cap(c, t, [(0.3, 3.5, "Kapı her gece"), (3.5, 6.5, "aynı saatte açılıyor."), (6.5, 9.9, "Panel 3'te ne var?")], CY + 10, 58, "#ffffff", family="Archivo Black", stroke="#000000", sw=10, hl="#c0392b", hlw=("3'te",))


# C9 Keçe doku — hayvanlar
def c9_setup():
    return {"tx": tex(99, 0.82, 1.06, (3, 1))}


@sty("C9 Keçe Doku · Doğa", post=lambda im, t, st: mult(im, st["tx"]), setup=c9_setup)
def c9(c, t, st):
    box(c, 0, 0, W, H, "#f8edeb")
    hills(c, -40, W + 40, 640, 80, 90, "#84a59d", n=6, bottom=H + 10)
    hills(c, -40, W + 40, 760, 80, 91, "#6e8f86", n=6, bottom=H + 10)
    for k_ in range(5):
        x = 300 + k_ * 340 + 10 * math.sin(t + k_)
        poly(c, [(x, 360), (x - 90, 640), (x + 90, 640)])
        col(c, "#5e8a7e")
        c.fill()
        poly(c, [(x, 385), (x - 70, 620), (x + 70, 620)])
        col(c, "#f8edeb")
        c.set_line_width(4)
        c.set_dash([14, 10])
        c.stroke()
        c.set_dash([])
    fx = lerp(400, 1100, seg(t, 0.5, 6))
    c.save()
    c.translate(fx, 800)
    c.save()
    c.rotate(0.3 * math.sin(t * 3))
    ell(c, -170, -20, 90, 30, "#f28482", rot=-0.4)
    c.restore()
    ell(c, 0, 0, 140, 80, "#f28482")
    ell(c, 0, 0, 120, 62)
    col(c, "#ffffff")
    c.set_line_width(4)
    c.set_dash([14, 10])
    c.stroke()
    c.set_dash([])
    circ(c, 120, -70, 70, "#f28482")
    for s in (-1, 1):
        poly(c, [(120 + s * 40, -120), (120 + s * 60, -190), (120 + s * 10, -130)])
        col(c, "#f28482")
        c.fill()
    circ(c, 145, -80, 10, "#2b2d42")
    c.restore()
    cap(c, t, [(0.3, 3.5, "Bu tilki"), (3.5, 6.5, "ormanda neden"), (6.5, 9.9, "yalnız kaldı?")], CY, 58, "#2b2d42", stroke="#f8edeb", sw=10)


# C10 Retro CRT terminal — ilginç bilgi
@sty("C10 CRT Terminal · İlginç Bilgi", post=lambda im, t, st: scanlines(glow(im, 0.8, 16), 0.35, 3))
def c10(c, t, st):
    box(c, 0, 0, W, H, "#000000")
    rr(c, 160, 80, 1600, 880, 60)
    col(c, "#001100")
    c.fill()
    lines = ["> SİSTEM 1987 · KAYIT 0042", "> ÇIKTI OKUNUYOR...", "> 'BU MESAJI OKUYAN KİŞİ'", "> 'ARADIĞI CEVABI'", "> ...", "> HATA: SATIR EKSİK"]
    n = int(t * 16)
    cur = (240, 180)
    for i, l in enumerate(lines):
        k_ = int(cl(n - sum(len(x) for x in lines[:i]), 0, len(l)))
        if k_ > 0:
            adv = text(c, l[:k_], 240, 220 + i * 90, 52, "#00ff41", family=MONO, align="l")
            cur = (240 + adv, 180 + i * 90)
    if int(t * 3) % 2:
        box(c, cur[0] + 6, cur[1], 26, 50, "#66ff66")
    cap(c, t, [(0.3, 4, "1987'de bir bilgisayar"), (4, 7, "bunu yazdı."), (7, 9.9, "Hâlâ çözülemedi.")], CY + 20, 50, "#66ff66", family=MONO, stroke="#000000", sw=6)


# C11 Yumuşak 3D blob — spor/motivasyon
@sty("C11 Yumuşak 3D Blob · Motivasyon", post=lambda im, t, st: grain(im, 3, 1))
def c11(c, t, st):
    box(c, 0, 0, W, H, "#f7fff7")
    box(c, 0, 820, W, 260, "#4ecdc4")
    tries = int(t / 2.2)
    if tries < 3:
        box(c, 1500, 200, 120, 620, "#1a535c")
    u = (t % 2.2) / 2.2
    x = lerp(400, 1440, u) if tries < 3 else lerp(400, 1800, u)
    y = 760 - 300 * math.sin(u * PI)
    hit = tries < 3 and u > 0.9
    sx, sy = (0.7, 1.25) if hit else (1 + 0.1 * math.sin(u * PI * 2), 1 - 0.1 * math.sin(u * PI * 2))
    ell(c, x, 820, 80 * (1 - 0.3 * (760 - y) / 300), 16, "#1a535c", 0.3)
    c.save()
    c.translate(x, y)
    c.scale(sx, sy)
    g = cairo.RadialGradient(-30, -30, 10, 0, 0, 90)
    g.add_color_stop_rgba(0, 1, 0.85, 0.85, 1)
    g.add_color_stop_rgba(0.6, *hx("#ff6b6b")[:3], 1)
    g.add_color_stop_rgba(1, *hx("#c94545")[:3], 1)
    c.set_source(g)
    c.arc(0, 0, 80, 0, 2 * PI)
    c.fill()
    for s in (-1, 1):
        circ(c, s * 24, -10, 9, "#1a535c")
    c.restore()
    text(c, f"DENEME {min(tries + 1, 4)}", 1800, 90, 50, "#1a535c", family=SANS, align="r")
    cap(c, t, [(0.3, 3.5, "Her sabah aynı duvara"), (3.5, 6.6, "çarpıyor..."), (6.6, 9.9, "ta ki bir gün!")], 120, 64, "#1a535c", family="Archivo Black", stroke="#ffe66d", sw=10)


# C12 Kolaj yırtık kâğıt — seyahat
def torn(c, x, y, w, h_, seed, fill, a=1.0):
    r = random.Random(seed)
    pts = [(x + i * w / 12, y + r.uniform(-8, 8)) for i in range(13)]
    pts += [(x + w + r.uniform(-8, 8), y + i * h_ / 8) for i in range(9)]
    pts += [(x + w - i * w / 12, y + h_ + r.uniform(-8, 8)) for i in range(13)]
    pts += [(x + r.uniform(-8, 8), y + h_ - i * h_ / 8) for i in range(9)]
    poly(c, pts)
    col(c, fill, a)
    c.fill()


@sty("C12 Yırtık Kâğıt Kolaj · Seyahat", post=lambda im, t, st: grain(im, 5, int(t * 12)))
def c12(c, t, st):
    t = q(t, 12)
    box(c, 0, 0, W, H, "#f4f1de")
    items = [(260, 160, 700, 460, "#81b29a", 0.2, -0.05), (1000, 260, 640, 380, "#e07a5f", 1.0, 0.04), (620, 560, 760, 300, "#f2cc8f", 1.8, -0.02)]
    for k_, (x, y, w_, h_, f, t0, rot) in enumerate(items):
        u = seg(t, t0, t0 + 0.5)
        if u <= 0:
            continue
        c.save()
        c.translate(x + w_ / 2, y + h_ / 2 + (1 - u) * 300)
        c.rotate(rot)
        torn(c, -w_ / 2 + 10, -h_ / 2 + 12, w_, h_, k_ + 5, "#3d405b", 0.35)
        torn(c, -w_ / 2, -h_ / 2, w_, h_, k_, f)
        if k_ == 0:
            hills(c, -w_ / 2 + 30, w_ / 2 - 30, 80, 90, 3, "#3d405b", n=5, bottom=h_ / 2 - 30)
            circ(c, 150, -100, 50, "#f2cc8f")
        if k_ == 2:
            text(c, "BİLET · 12 YIL ÖNCE", 0, 20, 50, "#3d405b", family=MONO)
        box(c, -60, -h_ / 2 - 20, 120, 40, "#ffffff", 0.6)
        c.restore()
    cap(c, t, [(0.3, 3.5, "Bu bilet"), (3.5, 6.5, "12 yıl sonra elime geçti."), (6.5, 9.9, "Nereye çıkıyor?")], CY + 10, 58, "#3d405b", family="Gelasio", stroke="#f4f1de", sw=8)


# C13 İnce çizgi kozmos — uzay
@sty("C13 İnce Çizgi Kozmos · Uzay", post=lambda im, t, st: glow(im, 0.8, 18))
def c13(c, t, st):
    box(c, 0, 0, W, H, "#0b0c10")
    r = random.Random(13)
    for i in range(300):
        circ(c, r.random() * W, r.random() * H, r.random() * 1.6, "#c5c6c7", 0.5)
    pts = [(560, 520), (700, 360), (880, 420), (960, 260), (1100, 400), (1300, 340), (1380, 560), (1200, 680), (960, 620), (780, 700)]
    dx = 30 * math.sin(t * 0.3)
    u = seg(t, 1, 8) * len(pts)
    for i in range(len(pts) - 1):
        if u > i:
            a, b = pts[i], pts[i + 1]
            f = cl(u - i)
            line(c, [(a[0] + dx, a[1]), (lerp(a[0], b[0], f) + dx, lerp(a[1], b[1], f))], "#66fcf1", 2)
    for i, (x, y) in enumerate(pts):
        circ(c, x + dx, y, 6 + 3 * (u > i), "#66fcf1" if u > i else "#45a29e")
    cap(c, t, [(0.3, 3.5, "Bu yıldız kümesi"), (3.5, 6.5, "aslında bir mesaj."), (6.5, 9.9, "Noktaları birleştir.")], CY, 52, "#66fcf1", family="Inter", stroke="#0b0c10", sw=6)


# C14 Kalın düz toon — ekonomi
@sty("C14 Kalın Düz Toon · Ekonomi")
def c14(c, t, st):
    box(c, 0, 0, W, H, "#edf2f4")
    ink = "#2b2d42"

    def ob(x, y, w_, h_, f):
        rr(c, x, y, w_, h_, 24)
        col(c, f)
        c.fill_preserve()
        col(c, ink)
        c.set_line_width(10)
        c.stroke()
    targets = [(900, 160, "KİRA"), (900, 410, "FATURA"), (900, 660, "MARKET"), (1450, 410, "?")]
    for k_, (x, y, lab) in enumerate(targets):
        a = seg(t, 1 + k_ * 0.8, 1.4 + k_ * 0.8)
        if a > 0:
            line(c, [(520, 510), (x, y + 90)], ink, 8, a)
    ob(160, 360, 360, 300, "#8d99ae")
    text(c, "MAAŞ", 340, 535, 70, "#edf2f4", family=DISP)
    for k_, (x, y, lab) in enumerate(targets):
        a = seg(t, 1 + k_ * 0.8, 1.4 + k_ * 0.8)
        if a <= 0:
            continue
        ob(x, y, 360, 180, "#ef233c" if lab == "?" else ("#d90429" if k_ == 0 else "#8d99ae"))
        text(c, lab, x + 180, y + 115, 60, "#edf2f4", family=DISP)
    for k_ in range(6):
        u = (t * 0.7 + k_ / 6) % 1
        circ(c, lerp(520, 900, u), lerp(510, 250 + (k_ % 3) * 250, u), 22, "#ffd23f")
    cap(c, t, [(0.3, 3.5, "PARAN NEREYE GİDİYOR?"), (3.5, 9.9, "4 SANİYEDE GÖSTERİYORUM")], CY, 72, "#ef233c", family=DISP, stroke="#edf2f4", sw=8)


# C15 Yumuşak suluboya — felsefe
def c15_setup():
    return {"p": paper("#f8f1e9", seed=151, var=0.06, fiber=0.1)}


def c15_post(img, t, st):
    b = cv2.GaussianBlur(img, (0, 0), 6)
    return cv2.addWeighted(cv2.min(b, st["p"]), 0.9, st["p"], 0.1, 0)


@sty("C15 Yumuşak Suluboya · Felsefe", post=c15_post, setup=c15_setup)
def c15(c, t, st):
    box(c, 0, 0, W, H, "#f8f1e9")
    for k_, (x, y, r_, h_, t0) in enumerate(((600, 420, 360, "#a3b18a", 0.2), (1200, 520, 420, "#588157", 1.5), (900, 300, 260, "#e8d5b7", 3), (1400, 280, 200, "#3a5a40", 5))):
        u = seg(t, t0, t0 + 2.5)
        if u <= 0:
            continue
        blob(c, x, y, r_ * u + 1, t * 0.3, k_, amp=0.25)
        col(c, h_, 0.45)
        c.fill()
        blob(c, x + 20, y + 10, r_ * u * 0.7 + 1, t * 0.3, k_ + 5, amp=0.3)
        col(c, h_, 0.3)
        c.fill()
    cap(c, t, [(0.3, 3.5, "Bir soru sormak,"), (3.5, 6.5, "cevaptan daha mı"), (6.5, 9.9, "zordur?")], CY - 20, 66, "#3a5a40", family=SERIF, stroke="#f8f1e9", sw=4)


# C16 Manga hız çizgisi — spor aksiyon
@sty("C16 Manga Hız Çizgisi · Aksiyon", post=lambda im, t, st: grain(im, 6, int(t * 15)))
def c16(c, t, st):
    inv = int(t * 15) in (75, 76, 110)
    bg, ink = ("#000000", "#ffffff") if inv else ("#ffffff", "#000000")
    box(c, 0, 0, W, H, bg)
    r = random.Random(int(t * 15))
    for i in range(140):
        a = r.random() * 2 * PI
        R0 = 260 + r.random() * 200
        poly(c, [(CX + R0 * math.cos(a), 500 + R0 * math.sin(a)), (CX + 1400 * math.cos(a - 0.01), 500 + 1400 * math.sin(a - 0.01)), (CX + 1400 * math.cos(a + 0.01), 500 + 1400 * math.sin(a + 0.01))])
        col(c, ink)
        c.fill()
    c.save()
    c.translate(CX, 520)
    s = 1 + 0.1 * seg(t, 4, 5)
    c.scale(s, s)
    line(c, [(-60, -120), (-200, -40)], ink, 30)
    line(c, [(60, -120), (220, -200)], ink, 30)
    line(c, [(-50, 120), (-120, 300)], ink, 34)
    line(c, [(50, 120), (160, 260)], ink, 34)
    poly(c, [(-60, -160), (60, -160), (100, 120), (-100, 120)])
    col(c, "#ff0000")
    c.fill()
    circ(c, 0, -220, 70, ink)
    c.restore()
    cap(c, t, [(0.3, 3.5, "SON 3 SANİYE"), (3.5, 6.5, "HER ŞEY DEĞİŞTİ"), (6.5, 9.9, "HIZ ÇİZGİLERİNE BAK")], CY, 90, "#ffd700", family=DISP, stroke="#000000", sw=10)


# C17 Yumuşak piksel diorama — yemek
def c17_post(img, t, st):
    sm = cv2.resize(img, (W // 8, H // 8), interpolation=cv2.INTER_AREA)
    sm = (sm // 24) * 24
    return cv2.resize(sm, (W, H), interpolation=cv2.INTER_NEAREST)


@sty("C17 Yumuşak Piksel Diorama · Yemek", post=c17_post)
def c17(c, t, st):
    box(c, 0, 0, W, H, "#2d1b0e")
    box(c, 0, 700, W, 380, "#4a3728")
    box(c, 300, 200, 300, 220, "#8b5a2b")
    box(c, 330, 230, 240, 160, "#f5e6c8")
    for k_ in range(3):
        box(c, 1300 + k_ * 120, 260 - k_ * 20, 80, 160 + k_ * 20, "#d4a574")
    box(c, 760, 520, 400, 220, "#8b5a2b")
    box(c, 740, 500, 440, 40, "#d4a574")
    fill = seg(t, 1, 7)
    box(c, 780, 560, 360, 40, ["#f5e6c8", "#d4a574", "#e0803a"][min(2, int(fill * 3))])
    for k_ in range(5):
        u = (t * 0.5 + k_ / 5) % 1
        box(c, 820 + k_ * 70, 460 - u * 300, 30, 30, "#f5e6c8")
    for k_ in range(int(fill * 6)):
        box(c, 420 + k_ * 40, 780, 30, 30, ["#e05a47", "#3a7d44", "#f2c14e"][k_ % 3])
    cap(c, t, [(0.3, 3.5, "Bu çorba"), (3.5, 6.5, "dört pikselle başladı."), (6.5, 9.9, "Şimdi bak.")], CY, 56, "#f5e6c8", family=MONO, stroke="#2d1b0e", sw=6)


# C18 Kanıt panosu (sağlık)
def c18_setup():
    return {"bg": paper("#b08a5e", seed=181, var=0.3, fiber=0.3)}


@sty("C18 Kanıt Panosu · Sağlık", post=lambda im, t, st: vignette(grain(im, 5, 2), 0.4), setup=c18_setup)
def c18(c, t, st):
    paint_img(c, st["bg"])
    notes = [(300, 220, "Geç yatmak"), (700, 160, "Şekerli içecek"), (1180, 200, "Hareketsizlik"), (1560, 330, "Stres"), (420, 700, "Ekran ışığı")]
    cx_, cy_ = 1020, 620
    for k_, (x, y, lab) in enumerate(notes):
        u = seg(t, 3 + k_ * 0.5, 3.8 + k_ * 0.5)
        if u > 0:
            line(c, [(x, y), (lerp(x, cx_, u), lerp(y, cy_, u))], "#c41e3a", 5)
    rr(c, cx_ - 170, cy_ - 90, 340, 180, 8)
    col(c, "#f5f0e6")
    c.fill()
    text(c, "YORGUNLUK", cx_, cy_ + 18, 52, "#c41e3a", family=SANS)
    for k_, (x, y, lab) in enumerate(notes):
        a = seg(t, 0.3 + k_ * 0.5, 0.7 + k_ * 0.5)
        if a <= 0:
            continue
        c.save()
        c.translate(x, y)
        c.rotate((k_ % 2 - 0.5) * 0.1)
        box(c, -150, -60, 300, 130, "#f5f0e6", a)
        text(c, lab, 0, 20, 38, "#2c2c2c", family="Gelasio", italic=True, a=a)
        c.restore()
        circ(c, x, y - 50, 12, "#d4af37")
    cap(c, t, [(0.3, 3.5, "Bu 5 alışkanlık"), (3.5, 6.5, "aynı yere çıkıyor."), (6.5, 9.9, "İpleri takip et.")], CY, 58, "#f5f0e6", stroke="#2c2c2c", sw=10)


# C19 Yumuşak ışık ambiyans — huzur
@sty("C19 Yumuşak Işık Ambiyans · Huzur", post=lambda im, t, st: glow(cv2.GaussianBlur(im, (0, 0), 1.5), 0.6, 40))
def c19(c, t, st):
    lgrad(c, [(0, "#0d1b2a"), (1, "#1b263b")])
    r = random.Random(19)
    for i in range(80):
        circ(c, r.random() * W, r.random() * 600, 1.5, "#e0e1dd", 0.3 + 0.2 * math.sin(t + i))
    hills(c, -40, W + 40, 760, 60, 191, "#15202f", n=6, bottom=H + 10)
    p = 0.6 + 0.25 * math.sin(t * 1.2)
    rgrad(c, 1100, 700, 300, "#e0e1dd", None, 0.35 * p, 0)
    rr(c, 1070, 640, 60, 90, 10)
    col(c, "#e0e1dd", 0.9)
    c.fill()
    rgrad(c, 1100, 685, 40, "#fff3c8", None, p, 0)
    rr(c, 820, 650, 70, 130, 30)
    col(c, "#415a77")
    c.fill()
    circ(c, 855, 620, 30, "#415a77")
    cap(c, t, [(0.3, 3.5, "Bir gece."), (3.5, 6.5, "Bir ışık."), (6.5, 9.9, "Bir karar.")], CY - 20, 56, "#e0e1dd", family=SERIF, stroke="#0d1b2a", sw=4)


# C20 Seçim dalı — sen seç
@sty("C20 Seçim Dalı · Sen Seç", post=lambda im, t, st: glow(im, 0.4, 20))
def c20(c, t, st):
    box(c, 0, 0, W, H, "#1a1a2e")
    box(c, 0, 600, W, 480, "#16213e")
    split = seg(t, 1, 4)
    for s, colr in ((-1, "#e94560"), (1, "#ffffff")):
        line(c, [(CX, H), (CX, 820), (CX + s * 500 * split, 640), (CX + s * 700 * split, 560)], colr, 70, 0.9)
    poly(c, [(CX - 120, 820), (CX + 120, 820), (CX + 30, 1080), (CX - 30, 1080)])
    col(c, "#0f3460")
    c.fill()
    circ(c, CX, 860, 26, "#ffffff")
    if t > 4.5:
        for s, lab, colr in ((-1, "KAPIYI AÇ", "#e94560"), (1, "GERİ DÖN", "#ffffff")):
            sc = pop(t, 4.5 + (s > 0) * 0.3, 0.3)
            if sc <= 0:
                continue
            c.save()
            c.translate(CX + s * 560, 380)
            c.scale(sc, sc)
            rr(c, -230, -80, 460, 160, 20)
            col(c, colr)
            c.set_line_width(6)
            c.stroke()
            text(c, lab, 0, 22, 56, colr, family=DISP)
            c.restore()
    cap(c, t, [(0.3, 4.4, "Kapıyı mı açarsın?"), (4.4, 7, "Yoksa geri mi dönersin?"), (7, 9.9, "Seç.")], 130, 62, "#ffffff", family=DISP, stroke="#1a1a2e", sw=8, hl="#e94560", hlw=("seç",))
