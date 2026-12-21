"""1. liste: 20 tarz (A1-A20) — yatay 1920x1080."""
from ek import *
from reg import maker

STYLES = []
sty = maker(STYLES)
MONO, SANS, SERIF, DISP = "DejaVu Sans Mono", "Montserrat", "Lora", "Anton"
CX, CY = W / 2, 1000


def q(t, fps):
    return int(t * fps) / fps


# A1 Kırmızı Oda Teleks Baskı — suç dosyası
@sty("A1 Teleks Baskı · Suç Dosyası", post=lambda im, t, st: scanlines(grain(glow(im, 0.25, 30), 9, int(t * 12)), 0.25, 3))
def a1(c, t, st):
    t = q(t, 12)
    box(c, 0, 0, W, H, "#0d0f12")
    rgrad(c, CX, 200, 800, "#3a1a1a", None, 0.6, 0)
    top = 120 - 60 * seg(t, 0, 9)
    x0 = 560
    box(c, x0, top, 800, 1000, "#e5e0d5")
    box(c, x0, top, 800, 80, "#b91c1c")
    text(c, "DOSYA 1978-0417 · ÇÖZÜLMEDİ", CX, top + 54, 34, "#e5e0d5", family=MONO)
    lines = ["03:12 TELSİZ KAYDI ALINDI", "SÜRE: 14 SN", "KAYNAK: BİLİNMİYOR", "FREKANS: 147.250 MHz", "İÇERİK: ............", "  'GERİ DÖNMEYİN'", "DURUM: AÇIK"]
    chars = int(t * 14)
    for i, l in enumerate(lines):
        n = cl(chars - sum(len(x) for x in lines[:i]), 0, len(l))
        text(c, l[:int(n)], x0 + 40, top + 160 + i * 70, 36, "#b91c1c" if "GERİ" in l else "#1f2328", family=MONO, align="l")
    for i in range(0, 1000, 6):
        box(c, x0, top + i, 800, 1, "#000000", 0.05)
    for k_, (yy, lab) in enumerate(((300, "KANIT 03"), (700, "BANT 14 SN"))):
        text(c, lab, 260, yy, 40, "#b91c1c", family=MONO, a=seg(t, 1 + k_, 1.5 + k_))
    if 6.2 < t < 6.5 or 6.8 < t < 6.9:
        box(c, 0, 0, W, H, "#b91c1c", 0.35)
    cap(c, t, [(0.3, 3, "1978, gece yarısı"), (3, 6, "14 saniyelik kayıt"), (6, 9.9, "hâlâ çözülemedi")], 1040, 50, "#f59e0b", family=MONO, stroke="#000000", sw=6)


# A2 Neo-Brütalist Kutu Diyagram — ekonomi
@sty("A2 Neo-Brütalist Kutu · Ekonomi", post=lambda im, t, st: grain(im, 3, 1))
def a2(c, t, st):
    box(c, 0, 0, W, H, "#f4f1ea")

    def bb(x, y, w, h, fill, t0, label, fs=40):
        s = pop(t, t0, 0.35)
        if s <= 0:
            return
        c.save()
        c.translate(x + w / 2, y + h / 2)
        c.scale(s, s)
        box(c, -w / 2 + 14, -h / 2 + 14, w, h, "#111111")
        box(c, -w / 2, -h / 2, w, h, fill)
        c.new_path()
        c.rectangle(-w / 2, -h / 2, w, h)
        col(c, "#111111")
        c.set_line_width(6)
        c.stroke()
        text(c, label, 0, 14, fs, "#111111", family=SANS)
        c.restore()
    for i in range(3):
        u = seg(t, 1.2 + i * 1.2, 1.6 + i * 1.2)
        x1 = 260 + i * 560
        if u > 0:
            line(c, [(CX, 350), (CX, 350 + 100 * u), (lerp(CX, x1 + 200, u), 350 + 100 * u), (lerp(CX, x1 + 200, u), 350 + 160 * u)], "#111111", 8)
    bb(660, 170, 600, 180, "#ffd400", 0.3, "“ÜCRETSİZ” KART", 46)
    for i, (lab, fc) in enumerate([("Yıllık aidat", "#00a86b"), ("Nakit avans faizi", "#ff6b00"), ("Döviz komisyonu", "#d9e2ec")]):
        bb(260 + i * 560 - 40, 520, 480, 170, fc, 1.6 + i * 1.2, lab)
    n = int(847 * seg(t, 5.5, 8))
    if t > 5.3:
        box(c, 660, 770, 600, 120, "#111111")
        text(c, f"₺ {n} / yıl", CX, 855, 72, "#ffd400", family=SANS)
    cap(c, t, [(0.2, 2.5, "Ücretsiz mi?"), (2.5, 5.2, "3 kalemde saklı"), (8, 9.9, "Gerçek maliyet")], 100, 56, "#111111", stroke="#ffd400", sw=0)


# A3 Laboratuvar Kesit Asetat — bilim
@sty("A3 Laboratuvar Asetat · Bilim", post=lambda im, t, st: glow(im, 0.15, 20))
def a3(c, t, st):
    box(c, 0, 0, W, H, "#e8f1f2")
    for i in range(0, W, 40):
        line(c, [(i, 0), (i, H)], "#cbd5e1", 1, 0.6)
    for j in range(0, H, 40):
        line(c, [(0, j), (W, j)], "#cbd5e1", 1, 0.6)
    fr = seg(t, 2, 7)
    for j in range(4):
        for i in range(8):
            x0 = 640 + i * 150 + (j % 2) * 75
            y0 = 330 + j * 140
            jit = (1 - fr) * 30
            x = x0 + jit * math.sin(t * 4 + i * 2 + j)
            y = y0 + jit * math.cos(t * 3.3 + i + j * 2)
            if fr > 0.6 and i < 7:
                line(c, [(x + 40, y), (x0 + 110, y0)], "#00b4d8", 3, (fr - 0.6) * 2.5)
            circ(c, x, y, 30, "#ff5a5f")
            for s in (-1, 1):
                circ(c, x + s * 30, y + 24, 16, "#ffffff")
                circ(c, x + s * 30, y + 24, 16)
                col(c, "#0f2942")
                c.set_line_width(3)
                c.stroke()
    for k_ in range(3):
        x = (k_ * 700 + t * 120 * (1 + k_ * 0.4)) % (W + 600) - 300
        poly(c, [(x, 0), (x + 160, 0), (x + 460, H), (x + 300, H)])
        col(c, "#00b4d8", 0.08)
        c.fill()
    rr(c, 80, 260, 460, 300, 20)
    col(c, "#0f2942", 0.92)
    c.fill()
    text(c, "SU DONARKEN", 310, 360, 56, "#e8f1f2", family=SANS)
    text(c, f"{4 - 4 * fr:+.1f} °C", 310, 440, 52, "#f7b801", family=MONO)
    text(c, f"hacim +%{9 * fr:.0f}", 310, 510, 44, "#f7b801", family=MONO)
    cap(c, t, beats(["Moleküller", "yavaşlar,", "altıgen kurar,", "ve genleşir."], 1, 2.2), CY, 54, "#0f2942", stroke="#ffffff", sw=10)


# A4 Yörünge Radyo Telemetrisi — uzay
@sty("A4 Radyo Telemetri · Uzay", post=lambda im, t, st: glow(grain(im, 5, int(t * 20)), 0.6, 30))
def a4(c, t, st):
    box(c, 0, 0, W, H, "#050811")
    r = random.Random(4)
    for i in range(200):
        circ(c, r.random() * W, r.random() * H, r.random() * 2, "#e2e8f0", 0.6)
    cx, cy = 700, 520
    for k_ in range(1, 7):
        circ(c, cx, cy, k_ * 65)
        col(c, "#7dd3fc", 0.25)
        c.set_line_width(2)
        c.stroke()
    for a in range(0, 360, 30):
        line(c, [(cx, cy), (cx + 400 * math.cos(math.radians(a)), cy + 400 * math.sin(math.radians(a)))], "#1e293b", 2)
    ang = t * 1.4
    for k_ in range(20):
        aa = ang - k_ * 0.03
        line(c, [(cx, cy), (cx + 395 * math.cos(aa), cy + 395 * math.sin(aa))], "#7dd3fc", 4, 0.5 * (1 - k_ / 20))
    circ(c, cx, cy, 90, "#c08457")
    for b in range(5):
        box(c, cx - 88, cy - 70 + b * 30, 176, 10, "#e3b07a", 0.6)
    ma = t * 0.9
    mx, my = cx + 260 * math.cos(ma), cy + 120 * math.sin(ma)
    circ(c, mx, my, 22, "#c084fc")
    pulse = (t % 1.6) / 1.6
    circ(c, mx, my, 22 + 120 * pulse)
    col(c, "#c084fc", 1 - pulse)
    c.set_line_width(4)
    c.stroke()
    pts = [(1180 + i * 5.5, 520 + 90 * math.sin(i * 0.3 - t * 6) * (0.4 + 0.6 * (abs(math.sin(i * 0.05 + t)) > 0.6))) for i in range(121)]
    rr(c, 1150, 300, 700, 440, 16)
    col(c, "#1e293b")
    c.set_line_width(3)
    c.stroke()
    line(c, pts, "#f97316", 4)
    text(c, "SİNYAL 22.4 MHz · TEKRAR 1.6 sn", 1500, 800, 30, "#7dd3fc", family=MONO)
    cap(c, t, [(0.3, 3.5, "Jüpiter'in uydusundan"), (3.5, 6.8, "tekrarlı bir sinyal"), (6.8, 9.9, "Kim gönderiyor?")], CY, 54, "#e2e8f0", family=MONO, stroke="#050811", sw=6)


# A5 Arşiv Fiş Kartı Kolaj — tarih
def a5_setup():
    return {"bg": paper("#6b4a33", seed=55, var=0.2, fiber=0.15)}


@sty("A5 Arşiv Fiş Kartı · Tarih", post=lambda im, t, st: vignette(grain(im, 6, int(t * 18)), 0.5), setup=a5_setup)
def a5(c, t, st):
    t = q(t, 18)
    paint_img(c, st["bg"])
    rgrad(c, 1600, 100, 1100, "#ffd9a0", None, 0.35, 0)
    cards = [(500, 330, -0.08, "1890 · POSTA KAYDI", 0.3), (1000, 560, 0.06, "Telgraf No. 417", 1.6), (1420, 330, -0.03, "Sınır Karakolu", 3.0)]
    for x, y, rot, title, t0 in cards:
        u = seg(t, t0, t0 + 0.6)
        if u <= 0:
            continue
        c.save()
        c.translate(lerp(x + 1100, x, u), y)
        c.rotate(rot + (1 - u) * 0.6)
        box(c, -330 + 14, -180 + 18, 660, 360, "#000000", 0.35)
        box(c, -330, -180, 660, 360, "#efe6d5")
        box(c, -330, -110, 660, 4, "#8c3b2b")
        for k_ in range(5):
            box(c, -330, -50 + k_ * 45, 660, 2, "#2f5d62", 0.4)
        text(c, title, -300, -130, 38, "#3b2f2f", family=SERIF, align="l")
        text(c, "Memur notu: “Haberi bekletin.”", -300, -10, 30, "#3b2f2f", family=SERIF, italic=True, align="l", bold=False)
        circ(c, 0, -170, 14, "#c89d54")
        c.restore()
    if t > 5:
        s = pop(t, 5, 0.2)
        c.save()
        c.translate(1150, 680)
        c.rotate(-0.2)
        c.scale(s, s)
        rr(c, -220, -70, 440, 140, 12)
        col(c, "#8c3b2b", 0.85)
        c.set_line_width(8)
        c.stroke()
        text(c, "SAVAŞ DURDU", 0, 22, 58, "#8c3b2b", family=SANS, a=0.85)
        c.restore()
    cap(c, t, [(0.2, 3, "Bir posta memuru"), (3, 5.5, "tek bir not yazdı"), (5.5, 9.9, "ve bir savaş durdu.")], CY, 56, "#efe6d5", family=SERIF, stroke="#3b2f2f", sw=8)


# A6 Sinaps Ağ — psikoloji
@sty("A6 Sinaps Ağ · Psikoloji", post=lambda im, t, st: glow(im, 0.7, 26))
def a6(c, t, st):
    box(c, 0, 0, W, H, "#14131a")
    r = random.Random(66)
    nodes = [(r.uniform(120, 1800), r.uniform(180, 860)) for _ in range(34)]
    edges = [(i, j) for i in range(34) for j in range(i + 1, 34) if math.dist(nodes[i], nodes[j]) < 330]
    grown = seg(t, 0.3, 4)
    for k_, (i, j) in enumerate(edges):
        if k_ / len(edges) > grown:
            continue
        (x1, y1), (x2, y2) = nodes[i], nodes[j]
        line(c, [(x1, y1), (x2, y2)], "#312e81", 3)
        p = (t * 0.7 + k_ * 0.13) % 1
        circ(c, lerp(x1, x2, p), lerp(y1, y2, p), 5, "#38bdf8")
    alarm = seg(t, 5, 5.5) * (1 - seg(t, 8, 8.8))
    for i, (x, y) in enumerate(nodes):
        if i / 34 > grown:
            continue
        hot = alarm > 0 and i % 4 == 0
        circ(c, x, y, 12 + 4 * math.sin(t * 3 + i), "#f472b6" if hot else ("#a3e635" if t > 8.5 and i % 3 == 0 else "#38bdf8"))
    if alarm > 0:
        text(c, "TEHLİKE?", CX, 560, 120, "#f472b6", family=SANS, a=alarm)
    cap(c, t, [(0.3, 3, "Beynin “tehlike” dediği"), (3, 6.5, "çoğu zaman tehlike değil,"), (6.5, 9.9, "alışkanlık kırılmasıdır.")], CY, 54, "#f8fafc", stroke="#14131a", sw=6)


# A7 Toprak altı kesit (karınca yuvası) — doğa
def a7_setup():
    return {"tx": tex(77, 0.82, 1.08, (8, 3, 1))}


@sty("A7 Toprak Altı Kesit · Doğa", post=lambda im, t, st: mult(im, st["tx"]), setup=a7_setup)
def a7(c, t, st):
    dy = -900 * seg(t, 0.5, 8)
    c.save()
    c.translate(0, dy)
    box(c, 0, -10, W, 330, "#9fd0e8")
    rgrad(c, 1500, 80, 500, "#fff6c0", None, 0.6, 0)
    for h_, y, hh in [("#6b8e23", 300, 50), ("#8a6a40", 350, 400), ("#6e5232", 750, 450), ("#4e3a26", 1200, 500), ("#2b2118", 1700, 700)]:
        box(c, 0, y, W, hh, h_)
    r = random.Random(7)
    for i in range(400):
        circ(c, r.random() * W, 350 + r.random() * 2000, 2 + r.random() * 6, "#d9a05b", 0.25)
    path = [(960, 350), (760, 600), (1160, 850), (700, 1150), (1100, 1450), (900, 1800)]
    line(c, path, "#1c140d", 46)
    for (x, y) in path[1:]:
        ell(c, x, y, 140, 60, "#1c140d")
    for k_ in range(6):
        ell(c, 700 + (k_ - 3) * 28, 1165, 14, 12, "#e9d8a6")
    for i in range(14):
        u = (t * 0.08 + i / 14) % 1
        n = len(path) - 1
        f = u * n
        a_, b_ = path[int(f)], path[min(int(f) + 1, n)]
        x, y = lerp(a_[0], b_[0], f % 1), lerp(a_[1], b_[1], f % 1)
        for s in range(3):
            circ(c, x + s * 9, y, 6 - s, "#9b2226")
    c.restore()
    text(c, f"−{3.0 * seg(t, 0.5, 8):.1f} m", 1840, 90, 54, "#fff8e7", family=SANS, align="r")
    cap(c, t, [(0.3, 3.5, "Karıncalar yerin altında"), (3.5, 6.5, "mantar bahçesi kurar"), (6.5, 9.9, "ve onu havalandırır.")], CY, 54, "#fff8e7", stroke="#2b2118", sw=8)


# A8 Tarif Defteri Kâğıt Bandı — yemek
@sty("A8 Tarif Şeridi · Yemek", post=lambda im, t, st: grain(im, 4, 2))
def a8(c, t, st):
    box(c, 0, 0, W, H, "#fffdf7")
    for j in range(0, H, 60):
        line(c, [(0, j), (W, j)], "#e6dec8", 2)
    for i, (lab, h_) in enumerate([("SOĞAN", "#f2c14e"), ("TEREYAĞI", "#f7e07a"), ("TUZ", "#e6dec8"), ("SU", "#a5d0e6")]):
        y = 140 + i * 190
        x = 120 - 400 * (1 - seg(t, 0.3 + i * 0.4, 0.8 + i * 0.4))
        rr(c, x, y, 420, 150, 30)
        col(c, h_)
        c.fill_preserve()
        col(c, "#2e2a27")
        c.set_line_width(5)
        c.stroke()
        text(c, lab, x + 210, y + 92, 44, "#2e2a27", family=SANS)
    circ(c, 1040, 470, 300, "#3a3a3a")
    circ(c, 1040, 470, 260, "#555555")
    cara = seg(t, 2, 8)
    for i in range(36):
        a = i * 2.4 + t * 0.3
        r_ = 40 + (i * 37) % 200
        ell(c, 1040 + r_ * math.cos(a), 470 + r_ * math.sin(a), 30, 10, ["#f6e2a8", "#e0a44a", "#a8622a"][min(2, int(cara * 3))], rot=a)
    for k_ in range(3):
        u = (t * 0.6 + k_ / 3) % 1
        line(c, [(970 + k_ * 70, 160 - u * 120), (990 + k_ * 70 + 20 * math.sin(u * 6), 80 - u * 120)], "#c7c2b8", 8, 1 - u)
    x0 = 1430
    rr(c, x0, 300, 70, 420, 35)
    col(c, "#e6dec8")
    c.fill()
    h_ = 420 * seg(t, 1, 8.5)
    if h_ > 70:
        rr(c, x0, 720 - h_, 70, h_, 35)
        col(c, "#3a7d44")
        c.fill()
    text(c, f"{int(18 * seg(t, 1, 8.5))} dk", x0 + 35, 800, 56, "#2e2a27", family=SANS)
    text(c, "kısık ateş", x0 + 35, 860, 34, "#2e2a27", family=SANS, bold=False)
    cap(c, t, [(0.3, 3, "Soğanı yakmadan"), (3, 6, "karamelize etmenin sırrı:"), (6, 9.9, "sabır, ateş değil.")], 1010, 56, "#2e2a27", stroke="#fffdf7", sw=8, hl="#e05a47", hlw=("sabır",))


# A9 Kronometre Rayı — spor
@sty("A9 Kronometre Rayı · Spor", post=lambda im, t, st: grain(im, 8, int(t * 24)))
def a9(c, t, st):
    box(c, 0, 0, W, H, "#111317")
    sp = t * 900
    for i in range(5):
        y = 380 + i * 120
        box(c, 0, y, W, 112, "#2c2c2e")
        for k_ in range(12):
            x = (k_ * 220 - sp) % (W + 220) - 110
            box(c, x, y + 52, 120, 8, "#ffffff", 0.5)
    for k_ in range(40):
        y = 340 + (k_ * 53) % 640
        x = (k_ * 151 - sp * 2.2) % (W + 300) - 150
        line(c, [(x, y), (x + 200, y)], "#ffffff", 3, 0.3)
    rx, ry = 760, 700
    ph = t * 12
    for s in (0, PI):
        line(c, [(rx + 10, ry), (rx + 10 + 70 * math.sin(ph + s), ry + 90), (rx + 10 + 40 * math.sin(ph + s + 1), ry + 170)], "#e5e5ea", 22)
    line(c, [(rx, ry - 120), (rx + 10, ry)], "#ff3b30", 34)
    for s in (0, PI):
        line(c, [(rx, ry - 100), (rx + 60 * math.sin(ph + s + PI), ry - 30)], "#ff3b30", 18)
    circ(c, rx + 6, ry - 170, 34, "#e5e5ea")
    bpm = 120 + 60 * seg(t, 1, 4) - 30 * seg(t, 6, 8)
    text(c, f"{int(bpm)}", 1620, 230, 190, "#ff3b30" if bpm > 170 else "#34c759", family=DISP)
    text(c, "BPM", 1620, 300, 44, "#ffffff", family=SANS)
    text(c, f"00:{int(t * 30) % 60:02d}.{int(t * 100) % 100:02d}", 330, 200, 90, "#ffcc00", family=MONO)
    pts = [(700 + i * 6, 300 - 50 * max(0, math.sin(i * 0.4 - t * bpm / 9)) ** 6) for i in range(110)]
    line(c, pts, "#34c759", 4)
    cap(c, t, [(0.2, 2.5, "İLK 5 DAKİKA"), (2.5, 5.5, "NABIZ SIÇRAR"), (5.5, 8, "PES ETME"), (8, 9.9, "SONRA OTURUR")], 1030, 90, "#ffffff", family=DISP, stroke="#111317", sw=6)


# A10 Devre Kartı Bakır Yol — teknoloji
def a10_setup():
    r = random.Random(10)
    paths = []
    for i in range(26):
        side = r.choice([0, 1])
        x, y = (0 if side == 0 else W), r.uniform(80, 1000)
        pts = [(x, y)]
        for k_ in range(4):
            if k_ % 2 == 0:
                x = cl(x + (1 if side == 0 else -1) * r.uniform(120, 300), 60, W - 60)
            else:
                y = cl(y + r.choice([-1, 1]) * r.uniform(60, 200), 60, 1020)
            pts.append((x, y))
        pts.append((960 + r.uniform(-120, 120) * (1 if side else -1), pts[-1][1]))
        pts.append((pts[-1][0], 520 + r.uniform(-100, 100)))
        paths.append(pts)
    return {"p": paths}


@sty("A10 Devre Kartı · Teknoloji", post=lambda im, t, st: glow(im, 0.6, 22), setup=a10_setup)
def a10(c, t, st):
    box(c, 0, 0, W, H, "#0b2b26")
    for i in range(0, W, 30):
        for j in range(0, H, 30):
            circ(c, i, j, 1.5, "#134e4a")
    for k_, pts in enumerate(st["p"]):
        line(c, pts, "#b45309", 10)
        line(c, pts, "#d97706", 5)
        L = len(pts) - 1
        u = ((t * 0.35 + k_ * 0.137) % 1) * L
        a_, b_ = pts[int(u)], pts[min(int(u) + 1, L)]
        circ(c, lerp(a_[0], b_[0], u % 1), lerp(a_[1], b_[1], u % 1), 9, "#fde68a")
        circ(c, pts[0][0], pts[0][1], 14, "#e5e7eb")
    rr(c, 800, 360, 320, 320, 20)
    col(c, "#111827")
    c.fill()
    for i in range(8):
        for s in (0, 1):
            box(c, 815 + i * 38, 340 + s * 340, 18, 22, "#e5e7eb")
    heat = seg(t, 4, 8)
    rgrad(c, 960, 520, 300, "#ff5a1f", None, 0.55 * heat, 0)
    text(c, "%100", 960, 545, 72, "#10b981" if heat < 0.5 else "#fbbf24", family=MONO)
    text(c, f"{30 + 12 * heat:.0f} °C", 960, 620, 44, "#fde68a", family=MONO)
    cap(c, t, [(0.3, 3.5, "Şarj %100 olsa da"), (3.5, 6.5, "akım durmaz"), (6.5, 9.9, "pil ısınmaya devam eder")], CY, 54, "#fde68a", stroke="#0b2b26", sw=8)


# A11 Masal Kutusu Kukla Sahne — çocuk masalı
@sty("A11 Masal Kutusu Sahne · Çocuk", post=lambda im, t, st: vignette(grain(im, 5, int(t * 15)), 0.4))
def a11(c, t, st):
    t = q(t, 15)
    box(c, 0, 0, W, H, "#5c4b51")
    x0, y0, w_, h_ = 260, 110, 1400, 800
    box(c, x0, y0, w_, h_, "#a8dadc")
    rgrad(c, 1350, 300, 420, "#fdf6ec", None, 0.9, 0)
    for i in range(5):
        x = (i * 330 + t * 30) % 1500 + 200
        for k_ in range(3):
            ell(c, x + k_ * 60, 260 + (i % 2) * 110, 80, 40, "#fdf6ec", 0.95)
    hills(c, x0, x0 + w_, 760, 140, 111, "#8ab17d", n=7, bottom=y0 + h_)
    sw = math.sin(t * 1.6) * 0.12
    c.save()
    c.translate(960, y0)
    c.rotate(sw)
    line(c, [(0, 0), (0, 360)], "#5c4b51", 3)
    c.translate(0, 360)
    rr(c, -70, 40, 140, 190, 50)
    col(c, "#f4a261")
    c.fill()
    circ(c, 0, 20, 52, "#fdf6ec")
    circ(c, 0, 20, 52)
    col(c, "#5c4b51")
    c.set_line_width(4)
    c.stroke()
    circ(c, 0, 150, 34, "#e9c46a")
    line(c, [(0, 150), (0, 125)], "#5c4b51", 4)
    line(c, [(0, 150), (16, 150)], "#5c4b51", 4)
    c.restore()
    op = 1 - seg(t, 0.3, 2.2)
    for s in (-1, 1):
        cw = w_ / 2 * op + 1
        xx = x0 if s < 0 else x0 + w_ - cw
        box(c, xx, y0, cw, h_, "#9b2335")
        for k_ in range(8):
            box(c, xx + k_ * cw / 8, y0, 8, h_, "#7a1a28", 0.5)
    box(c, x0 - 40, y0 - 70, w_ + 80, 90, "#e9c46a")
    box(c, x0 - 40, y0 + h_ - 10, w_ + 80, 60, "#e9c46a")
    for i in range(24):
        r = random.Random(i)
        circ(c, x0 + r.random() * w_, y0 + (t * 40 + r.random() * h_) % h_, 3, "#fdf6ec", 0.6)
    cap(c, t, [(2.3, 5, "Bulutların ardında"), (5, 7.5, "küçük bir saatçi"), (7.5, 9.9, "hiç acele etmezdi.")], 1030, 54, "#fdf6ec", stroke="#5c4b51", sw=8)


# A12 Taş Yazıt & Işık Sütunu — din kıssası
def a12_setup():
    return {"bg": paper("#57534e", seed=121, var=0.35, fiber=0.2)}


@sty("A12 Taş Yazıt & Işık · Kıssa", post=lambda im, t, st: grain(im, 6, int(t * 10)), setup=a12_setup)
def a12(c, t, st):
    paint_img(c, st["bg"])
    c.save()
    c.translate(0, -60 * seg(t, 0, 10))
    rr(c, 460, 140, 1000, 900, 40)
    col(c, "#d6c7b2")
    c.fill()
    rr(c, 510, 190, 900, 800, 30)
    col(c, "#c4b49c")
    c.fill()
    for x, h_ in ((760, 1.0), (920, 0.85), (1060, 0.75), (1200, 0.9)):
        c.save()
        c.translate(x, 900)
        c.scale(h_, h_)
        rr(c, -50, -380, 100, 380, 40)
        col(c, "#a8957a")
        c.fill()
        circ(c, 0, -420, 42, "#a8957a")
        line(c, [(-50, -360), (-50, 0)], "#f5efe6", 3, 0.6)
        c.restore()
    c.restore()
    bx = lerp(250, 1700, seg(t, 0.5, 9))
    poly(c, [(bx - 70, 0), (bx + 70, 0), (bx + 260, H), (bx - 260, H)])
    col(c, "#f5d98a", 0.22)
    c.fill()
    for i in range(60):
        r = random.Random(i)
        y = (r.random() * H + t * (20 + r.random() * 30)) % H
        circ(c, bx + (r.random() - 0.5) * (200 + y * 0.3), y, 2 + r.random() * 3, "#f5efe6", 0.6)
    cap(c, t, [(0.3, 3.5, "Sabır,"), (3.5, 6.5, "beklemek değil;"), (6.5, 9.9, "sarsılmadan durmaktır.")], 110, 66, "#f5efe6", family=SERIF, stroke="#1c1917", sw=8, hl="#c69c4a", hlw=("sabır",))


# A13 Atlas Koordinat — coğrafya
@sty("A13 Atlas Koordinat · Coğrafya", post=lambda im, t, st: grain(im, 3, 5))
def a13(c, t, st):
    box(c, 0, 0, W, H, "#dce7e3")
    z = 1 + 0.5 * seg(t, 1, 6)
    c.save()
    c.translate(CX, 520)
    c.scale(z, z)
    c.translate(-CX, -520)
    for i in range(-10, 40):
        line(c, [(i * 80, 0), (i * 80 + 60, H)], "#1f3a3d", 1, 0.3)
    for j in range(0, 20):
        line(c, [(0, j * 80), (W, j * 80 - 30)], "#1f3a3d", 1, 0.3)
    hills(c, 0, W, 360, 160, 131, "#f2cc8f", n=12, bottom=900)
    line(c, [(950, 100), (970, 1000)], "#e07a5f", 6)
    for x, lab in ((780, "A"), (1140, "B")):
        circ(c, x, 520, 22, "#3d405b")
        text(c, lab, x, 480, 40, "#3d405b", family=SANS)
    c.restore()
    if t > 5:
        for k_, (x, hh) in enumerate(((350, 2), (1570, 3))):
            s = pop(t, 5 + k_ * 0.4, 0.3)
            if s <= 0:
                continue
            c.save()
            c.translate(x, 500)
            c.scale(s, s)
            circ(c, 0, 0, 150, "#ffffff")
            circ(c, 0, 0, 150)
            col(c, "#1f3a3d")
            c.set_line_width(8)
            c.stroke()
            a = (hh + t * 0.1) / 12 * 2 * PI
            line(c, [(0, 0), (80, 0) if False else (80 * math.sin(a), -80 * math.cos(a))], "#1f3a3d", 10)
            line(c, [(0, 0), (0, -115)], "#e07a5f", 5)
            text(c, f"{hh + 12}:00", 0, 215, 54, "#1f3a3d", family=SANS)
            c.restore()
    text(c, "41°N · 28°E", 60, 80, 40, "#1f3a3d", family=MONO, align="l")
    cap(c, t, [(0.3, 3, "Tek bir çizgi"), (3, 5.5, "iki köyü ayırıyor"), (5.5, 9.9, "ve saatler farklı akıyor.")], CY + 20, 54, "#1f3a3d", stroke="#ffffff", sw=8)


# A14 Klinik Eğri — sağlık
@sty("A14 Klinik Eğri · Sağlık")
def a14(c, t, st):
    box(c, 0, 0, W, H, "#f7f9fb")
    c.save()
    c.translate(330, 560)
    circ(c, 0, -300, 85, "#cbd5e1")
    rr(c, -115, -200, 230, 520, 80)
    col(c, "#cbd5e1")
    c.fill()
    pulse = 0.5 + 0.5 * math.sin(t * 7)
    rgrad(c, -20, -100, 60 + 20 * pulse, "#ef4444", None, 0.7, 0)
    c.restore()
    x0, y0, w_, h_ = 640, 160, 1120, 600
    line(c, [(x0, y0), (x0, y0 + h_), (x0 + w_, y0 + h_)], "#1e293b", 4)
    u = seg(t, 0.8, 7)

    def f(x):
        return 0.15 + 0.7 * math.exp(-((x - 0.35) / 0.18) ** 2) - 0.25 * max(0, x - 0.55)
    pts = [(x0 + w_ * k_ / 100, y0 + h_ - h_ * f(k_ / 100)) for k_ in range(int(101 * u))]
    if len(pts) > 1:
        line(c, pts, "#6366f1", 7)
        circ(c, *pts[-1], 12, "#ef4444")
    for k_, lab in enumerate(["06:00", "10:00", "14:00", "18:00"]):
        text(c, lab, x0 + k_ * 360, y0 + h_ + 50, 30, "#1e293b", family=SANS, bold=False)
    if t > 5.5:
        rr(c, 1100, 180, 640, 120, 24)
        col(c, "#10b981", seg(t, 5.5, 6))
        c.fill()
        text(c, "Uyandıktan 90 dk sonra iç", 1420, 255, 40, "#ffffff", family=SANS, a=seg(t, 5.6, 6.1))
    cap(c, t, [(0.3, 3, "Kahveyi hemen içersen"), (3, 5.5, "öğleden sonra çökersin")], CY, 56, "#1e293b", stroke="#f7f9fb", sw=8, hl="#ef4444", hlw=("çökersin",))


# A15 Bilet & Kartpostal — seyahat
def a15_setup():
    return {"bg": paper("#f6efe2", seed=151, var=0.08, fiber=0.12)}


@sty("A15 Kartpostal & Bilet · Seyahat", post=lambda im, t, st: grain(im, 4, 3), setup=a15_setup)
def a15(c, t, st):
    paint_img(c, st["bg"])
    c.save()
    c.translate(860, 470)
    c.rotate(-0.03)
    box(c, -620, -390, 1240, 780, "#ffffff")
    c.rectangle(-580, -350, 1160, 560)
    c.clip()
    L = 1160
    off = (t * 260) % (3 * L)
    zones = [("#2a9d8f", "#264653"), ("#e9c46a", "#e76f51"), ("#ffffff", "#7a9eb1")]
    for rep in (0, 1):
        for i in range(3):
            zx = -580 + i * L - off + rep * 3 * L
            box(c, zx, -350, L, 560, zones[i][0])
            hills(c, zx, zx + L, 60, 200, 150 + i, zones[i][1], n=6, bottom=210)
    c.reset_clip()
    for k_ in range(5):
        box(c, -586 + k_ * 290, -350, 12, 560, "#264653")
    text(c, "ESKİŞEHİR → ERZURUM", 0, 300, 46, "#264653", family=SANS)
    c.restore()
    s = pop(t, 6.5, 0.2)
    if s > 0:
        c.save()
        c.translate(1640, 760)
        c.scale(s, s)
        c.rotate(0.3)
        circ(c, 0, 0, 130)
        col(c, "#e76f51", 0.8)
        c.set_line_width(8)
        c.stroke()
        text(c, "3 İKLİM", 0, 14, 46, "#e76f51", family=SANS, a=0.85)
        c.restore()
    cap(c, t, [(0.3, 3, "Bu tren hattında"), (3, 6.4, "20 dakikada"), (6.4, 9.9, "üç iklim değişiyor.")], 1015, 56, "#264653", stroke="#f6efe2", sw=8)


# A16 Komedi Sahne Kartonu — fıkra
@sty("A16 Komedi Kartonu · Fıkra", post=lambda im, t, st: grain(im, 4, int(t * 24)))
def a16(c, t, st):
    z = 1.35 if 6 < t < 7.5 else 1.0
    c.save()
    c.translate(900, 520)
    c.scale(z, z)
    c.translate(-900, -520)
    box(c, 0, 0, W, H, "#fff275")
    for i in range(16):
        a = i / 16 * 2 * PI + t * 0.2
        poly(c, [(900, 520), (900 + 1800 * math.cos(a), 520 + 1800 * math.sin(a)), (900 + 1800 * math.cos(a + 0.18), 520 + 1800 * math.sin(a + 0.18))])
        col(c, "#fde047")
        c.fill()
    box(c, 200, 820, 1520, 40, "#2563eb")
    line(c, [(1150, 820), (1150, 640), (1060, 640)], "#18181b", 22)
    spray = seg(t, 2.5, 3)
    for i in range(14):
        a = PI + (i - 7) * 0.07
        L = 300 * spray * (0.6 + 0.4 * math.sin(t * 9 + i))
        if L > 1:
            line(c, [(1060, 640), (1060 + L * math.cos(a), 640 + L * math.sin(a) + 30 * spray)], "#2563eb", 8)
    c.save()
    c.translate(720, 560)
    rr(c, -110, 40, 220, 300, 60)
    col(c, "#ff3366")
    c.fill_preserve()
    col(c, "#18181b")
    c.set_line_width(8)
    c.stroke()
    head(c, 0, -40, 120, "#ffd9b3", ink="#18181b", eye=blink(t), mouth=2 if t > 3 else 1, brow=0.7 if t > 3 else 0, look=0.7 if t > 3 else 0, lw=8)
    line(c, [(100, 120), (190, 70 + 20 * math.sin(t * 6))], "#18181b", 16)
    c.restore()
    c.restore()
    cap(c, t, [(0.2, 2.5, "“TAMİR ETTİM!”"), (2.5, 6, "dedi Temel..."), (6, 9.9, "KOMŞUDAN AKIYOR!")], 150, 90, "#18181b", family=DISP, stroke="#ffffff", sw=12)


# A17 Diyalektik Terazi — felsefe
@sty("A17 Terazi Çizimi · Felsefe", post=lambda im, t, st: glow(grain(im, 6, int(t * 8)), 0.3, 20))
def a17(c, t, st):
    box(c, 0, 0, W, H, "#18181b")
    rgrad(c, CX, 100, 1000, "#3f3f46", None, 0.7, 0)
    for i in range(1, 12):
        circ(c, CX, 540, i * 70)
        col(c, "#52525b", 0.4)
        c.set_line_width(1.5)
        c.stroke()
    ang = 0.22 * math.sin(t * 0.9) * (1 - seg(t, 6, 9)) + 0.18 * seg(t, 6, 9)
    line(c, [(CX, 880), (CX, 280)], "#d4af37", 10)
    poly(c, [(CX - 100, 890), (CX + 100, 890), (CX, 830)])
    col(c, "#d4af37")
    c.fill()
    c.save()
    c.translate(CX, 280)
    c.rotate(ang)
    line(c, [(-420, 0), (420, 0)], "#d4af37", 10)
    c.restore()
    for s, lab in ((-1, "SEÇENEK"), (1, "VAZGEÇİŞ")):
        px = CX + s * 420 * math.cos(ang)
        py = 280 + s * 420 * math.sin(ang)
        line(c, [(px, py), (px - 120, py + 280)], "#a1a1aa", 3)
        line(c, [(px, py), (px + 120, py + 280)], "#a1a1aa", 3)
        c.new_path()
        c.arc(px, py + 280, 130, 0, PI)
        col(c, "#d4af37")
        c.fill()
        text(c, lab, px, py + 470, 36, "#e4e4e7", family=SANS)
    circ(c, CX, 280, 22, "#e4e4e7")
    cap(c, t, [(0.3, 3.5, "Özgürlük"), (3.5, 6.5, "seçeneklerin çokluğu değil,"), (6.5, 9.9, "vazgeçebilme gücüdür.")], 140, 62, "#f4f4f5", family=SERIF, stroke="#18181b", sw=6, hl="#d4af37", hlw=("vazgeçebilme",))


# A18 Makro Gerçek Kartı — ilginç bilgi
@sty("A18 Makro Gerçek Kartı · İlginç Bilgi")
def a18(c, t, st):
    box(c, 0, 0, W, H, "#fef9c3")
    for i in range(0, W, 24):
        for j in range(0, H, 24):
            circ(c, i, j, 2.5, "#fef08a")
    rr(c, 160, 180, 1000, 760, 50)
    col(c, "#ffffff")
    c.fill_preserve()
    col(c, "#1e293b")
    c.set_line_width(10)
    c.stroke()
    c.save()
    rr(c, 165, 185, 990, 750, 46)
    c.clip()
    for j in range(8):
        for i in range(9):
            x = 200 + i * 130 + (j % 2) * 65
            y = 220 + j * 108
            c.new_path()
            for k_ in range(6):
                a = k_ * PI / 3 + PI / 6
                (c.line_to if k_ else c.move_to)(x + 62 * math.cos(a), y + 62 * math.sin(a))
            c.close_path()
            col(c, "#facc15")
            c.fill_preserve()
            col(c, "#ea580c")
            c.set_line_width(4)
            c.stroke()
    c.restore()
    mx = 660 + 320 * math.sin(t * 0.8)
    my = 560 + 200 * math.cos(t * 0.6)
    circ(c, mx, my, 150, "#ffffff", 0.35)
    circ(c, mx, my, 150)
    col(c, "#1e293b")
    c.set_line_width(14)
    c.stroke()
    line(c, [(mx + 105, my + 105), (mx + 210, my + 210)], "#1e293b", 30)
    for lab, ccol, t0, t1 in (("YANLIŞ: şeker", "#ea580c", 2.5, 5.5), ("DOĞRU: düşük nem", "#0d9488", 5.5, 10)):
        if t0 < t < t1:
            s = pop(t, t0, 0.25)
            c.save()
            c.translate(1530, 560)
            c.scale(s, s)
            c.rotate(-0.06)
            rr(c, -300, -90, 600, 180, 30)
            col(c, ccol)
            c.fill()
            text(c, lab, 0, 22, 50, "#ffffff", family=SANS)
            c.restore()
    cap(c, t, [(0.3, 5.3, "Bal neden bozulmaz?"), (5.3, 9.9, "Arılar suyunu uçurur.")], 110, 62, "#1e293b", stroke="#fef9c3", sw=8)


# A19 90'lar Cel-Shaded Kaset — retro kültür
def a19_post(img, t, st):
    out = grain(img, 10, int(t * 12))
    y = int((t * 160) % H)
    out[y:y + 22] = np.clip(out[y:y + 22].astype(np.int16) + 40, 0, 255).astype(np.uint8)
    return chroma(out, 4)


@sty("A19 90'lar Cel Kaset · Retro", post=a19_post)
def a19(c, t, st):
    t = q(t, 12)
    box(c, 0, 0, W, H, "#1d1e2c")
    box(c, 0, 820, W, 300, "#2b2c3e")
    poly(c, [(0, 0), (700, 0), (0, 800)])
    col(c, "#ff9f1c", 0.12)
    c.fill()
    rr(c, 260, 150, 860, 640, 50)
    col(c, "#5c677d")
    c.fill()
    rr(c, 300, 190, 640, 520, 40)
    col(c, "#2ec4b6" if int(t * 2) % 4 else "#e71d36")
    c.fill()
    for i in range(0, 520, 8):
        box(c, 300, 190 + i, 640, 3, "#000000", 0.25)
    text(c, "03:00", 620, 470, 130, "#fdfffc", family=DISP)
    text(c, "YAYIN SONU", 620, 560, 44, "#fdfffc", family=SANS)
    for k_ in range(3):
        circ(c, 1030, 280 + k_ * 120, 32, "#1d1e2c")
    rr(c, 1260, 480, 480, 280, 20)
    col(c, "#fdfffc")
    c.fill()
    for s in (-1, 1):
        circ(c, 1500 + s * 110, 600, 60, "#1d1e2c")
        a = t * 4 * s
        for k_ in range(3):
            line(c, [(1500 + s * 110, 600), (1500 + s * 110 + 50 * math.cos(a + k_ * 2.1), 600 + 50 * math.sin(a + k_ * 2.1))], "#fdfffc", 6)
    box(c, 1290, 500, 420, 40, "#ff9f1c")
    cap(c, t, [(0.3, 3, "2000'lerin başında"), (3, 6.5, "bu kanal sadece"), (6.5, 9.9, "3 saat yayın yaptı")], 980, 68, "#fdfffc", family=DISP, stroke="#1d1e2c", sw=10)


# A20 Karar Ağacı Kapı — sen seç
@sty("A20 Karar Ağacı Kapı · Sen Seç", post=lambda im, t, st: glow(grain(im, 6, int(t * 20)), 0.7, 24))
def a20(c, t, st):
    box(c, 0, 0, W, H, "#0f172a")
    for i in range(12):
        z = ((i / 12 + t * 0.05) % 1)
        s = 0.2 + z * 1.6
        c.new_path()
        c.rectangle(CX - 700 * s, 500 - 380 * s, 1400 * s, 760 * s)
        col(c, "#1e293b", 1 - z)
        c.set_line_width(3)
        c.stroke()
    for k_, (x, ccol, lab) in enumerate(((560, "#38bdf8", "SOL"), (960, "#f59e0b", "ORTA"), (1360, "#f43f5e", "SAĞ"))):
        a = seg(t, 0.5 + k_ * 0.4, 1 + k_ * 0.4)
        line(c, [(960, 1080), (960, 900), (x, 840), (x, 720)], ccol, 4, a * 0.6)
        rr(c, x - 110, 300, 220, 400, 12)
        col(c, "#0b1222")
        c.fill_preserve()
        col(c, ccol, a)
        c.set_line_width(7)
        c.stroke()
        text(c, lab, x, 770, 44, ccol, family=SANS, a=a)
    u = seg(t, 3, 9)
    if u < 1:
        c.new_path()
        c.arc(1700, 200, 100, -PI / 2, -PI / 2 + 2 * PI * (1 - u))
        col(c, "#e2e8f0")
        c.set_line_width(14)
        c.stroke()
    text(c, f"{max(0, math.ceil(6 * (1 - u)))}", 1700, 240, 110, "#e2e8f0", family=SANS)
    if t > 8.5:
        text(c, "Yoruma yaz: SOL / ORTA / SAĞ", CX, 1000, 50, "#f8fafc", family=SANS, a=seg(t, 8.5, 9))
    cap(c, t, [(0.3, 2.8, "Karanlık koridor"), (2.8, 5.5, "3 kapı"), (5.5, 8.4, "Biri seni dışarı çıkarır")], 130, 58, "#f8fafc", stroke="#0f172a", sw=8)
