"""İçerik alan şablon sahneler. Her şablon: f(c, t, d, p) — t sahne içi saniye, d sahne süresi, p plan.json'daki parametreler.
Görünüm seçili tarzlardan gelir (kod yanında yazılı). POST: şablon -> kare sonrası işlem."""
import ek
from ek import *
from st_0_ref import hooded, stick
from st_2_b import gear

MONO, SANS, SERIF, DISP = "DejaVu Sans Mono", "Montserrat", "Gelasio", "Anton"
CX = W / 2
_BG = {}


def _paper(base, seed, burn=0.0):
    k = (base, seed, burn)
    if k not in _BG:
        _BG[k] = paper(base, seed=seed, var=0.14, burn=burn, fiber=0.08)
    return _BG[k]


def _wrap(c, s, size, family, maxw):
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    out, cur = [], ""
    for w in s.split():
        n = (cur + " " + w).strip()
        if tx(c, n).x_advance > maxw and cur:
            out.append(cur)
            cur = w
        else:
            cur = n
    return out + [cur] if cur else out


def yazi(c, s, x, y, size, h, family=SANS, maxw=1500, lh=1.18, a=1.0, **kw):
    for i, l in enumerate(_wrap(c, s, size, family, maxw)):
        text(c, l, x, y + i * size * lh, size, h, family=family, a=a, **kw)


# R2 Kandil-kâğıt kıssa: yüzsüz figürler, nur, el yazısı alıntı, kenar notları
def kandil(c, t, d, p):
    paint_img(c, _paper("#e8dbbd", 202, 0.6))
    line(c, [(220, 0), (220, H)], "#b7a689", 2, 0.8)
    c.save()
    c.translate(110, 80)
    ell(c, 0, 0, 52, 16, "#c9a04a")
    line(c, [(48, -2), (70, -26)], "#c9a04a", 6)
    circ(c, 72, -32, 8 + 2 * math.sin(t * 9), "#ffcf5a")
    c.restore()
    for i, s in enumerate(p.get("notlar", [])):
        text(c, s, 40, 260 + i * 50, 30, "#a2392b", family=SERIF, italic=True, bold=False, align="l", a=seg(t, 0.3 + i * 0.4, 0.9 + i * 0.4))
    if p.get("nur", True):
        rgrad(c, p.get("nur_x", CX), 620, 560, "#ffe59a", None, 0.5 + 0.1 * math.sin(t * 2), 0)
    n = p.get("figur", 8)
    if not n:  # figürsüz anlatı: dağ + mağara ağzından nur (Hira vb.), sahne boş kalmasın
        cx = CX + 40
        for k, (pk, w, hc) in enumerate([(380, 1500, "#c7b08a"), (470, 1150, "#a88f68")]):
            r = random.Random(17 + k)
            pts = [(cx - w / 2, H)]
            for i in range(1, 12):
                u = i / 12
                y = 1 - (1 - abs(2 * u - 1)) ** 1.3
                pts.append((cx - w / 2 + u * w, pk + y * (H - pk) * 0.62 + r.uniform(-14, 14)))
            pts.append((cx + w / 2, H))
            c.move_to(*pts[0])
            for q in pts[1:]:
                c.line_to(*q)
            c.close_path(); col(c, hc); c.fill()
        ay = 720  # mağara ağzı: kemer
        c.move_to(cx - 70, ay + 60); c.line_to(cx - 70, ay); c.arc(cx, ay, 70, math.pi, 0); c.line_to(cx + 70, ay + 60)
        c.close_path(); col(c, "#2c2016"); c.fill()
        k = 0.85 + 0.15 * math.sin(t * 2)
        for i in range(9):  # nur huzmeleri
            ang = -math.pi / 2 + (i - 4) * 0.2 + 0.03 * math.sin(t + i)
            line(c, [(cx, ay), (cx + 900 * math.cos(ang), ay + 900 * math.sin(ang))], "#fff0b8", 26, 0.10 * k)
        rgrad(c, cx, ay + 10, 190, "#fff6d4", None, 0.95 * k, 0)
    if n:
        x0 = CX - (n - 1) * 45
        rr(c, x0 - 70, 700, (n - 1) * 90 + 140, 46, 10)
        col(c, "#9b4a36")
        c.fill()
        el = p.get("el", -1)
        for i in range(n):
            hooded(c, x0 + i * 90, 695, 0.95, "#8ea585" if i % 2 else "#7f9877", hand=seg(t, el, el + 0.5) if (el >= 0 and i == n - 1) else 0, seed=i, t=t)
    if p.get("alinti"):
        words_in(c, p["alinti"], CX, 250, 76, p.get("renk", "#9b2f22"), t, 0.3, family=SERIF)


# R4 kapanış: Arapça ayet + meal + kaynak
def ayet(c, t, d, p):
    paint_img(c, _paper("#2a2118", 404))
    rgrad(c, CX, 420, 900, "#6b5636", None, 0.5, 0)
    ar = p.get("arapca")
    satir = [ar] if isinstance(ar, str) else list(ar or [])  # birden çok ayet: her biri ayrı satır
    if satir:
        if "_ar" not in p:
            boy = 92 if len(satir) == 1 else 76
            imgs = [arabic_rgba(s_, boy, (232, 196, 108)) for s_ in satir]
            p["_ar"] = [im if im.shape[1] <= 1640 else cv2.resize(im, (1640, int(im.shape[0] * 1640 / im.shape[1])), interpolation=cv2.INTER_AREA) for im in imgs]
        h = sum(im.shape[0] for im in p["_ar"]) + 10 * (len(p["_ar"]) - 1)
        y = 380 - h / 2 - (40 if len(satir) > 1 else 0)
        for im in p["_ar"]:
            paste(c, im, CX, y + im.shape[0] / 2, seg(t, 0.2, 1.0))
            y += im.shape[0] + 10
    ym = 560 + (50 if len(satir) > 1 else 0)
    yazi(c, p.get("meal", ""), CX, ym, 50, "#f6ead0", family=SERIF, italic=True, maxw=1500, a=seg(t, 0.8, 1.6))
    text(c, p.get("kaynak", ""), CX, p.get("kaynak_y", ym + 200), 36, "#d6b25a", family=SERIF, italic=True, a=seg(t, 1.4, 2.0))


# R5 Çöp adam diyalog (gece kıyı). p.konusan: [[saniye, 0|1], ...]
def diyalog(c, t, d, p):
    lgrad(c, [(0, "#0d1a33"), (0.5, "#1d3557"), (1, "#0c1626")])
    r = random.Random(3)
    for i in range(110):
        circ(c, r.random() * W, r.random() * 450, 1.5 + r.random() * 2, "#ffffff", 0.4 + 0.5 * abs(math.sin(t + i)))
    hills(c, -40, W + 40, 500, 90, 51, "#14243b", n=7, bottom=620)
    box(c, 0, 600, W, 480, "#2b4c74")
    ell(c, 640, 880, 260, 90, "#2c2a2e")
    who = 0
    for tt, w_ in p.get("konusan", [[0, 0]]):
        if t >= tt:
            who = w_
    stick(c, 640, 840, 1.05, t, sit=True, mouth=1 if who == 0 else 0, look=0.5)
    stick(c, 1300, 900, 1.05, t, gray=True, talk=(who == 1), mouth=2 if who == 1 else 0, look=-0.5, seed=3)


# R3 / B20 seçim: iki seçenek kartı. p: a, b, a_alt, b_alt, cagri, gorunum: gece|tiyatro, hud
def secim(c, t, d, p):
    tiy = p.get("gorunum", "tiyatro") == "tiyatro"
    if tiy:
        box(c, 0, 0, W, H, "#24243a")
        box(c, 200, 120, 1520, 760, "#51415f")
    else:
        lgrad(c, [(0, "#05060c"), (1, "#121a33")])
        text(c, p.get("hud", ""), CX, 60, 28, "#c9d2e6", family=MONO)
    for k_, (x, lab, sub, h_) in enumerate(((700, p.get("a", "A"), p.get("a_alt", ""), "#c58a55" if tiy else "#f4c542"),
                                           (1220, p.get("b", "B"), p.get("b_alt", ""), "#7f9b9a" if tiy else "#4aa3ff"))):
        s = max(pop(t, 0.3 + k_ * 0.35, 0.3), 0.02)
        if tiy:
            poly(c, [(x - 40, 120), (x + 40, 120), (x + 240, 860), (x - 240, 860)])
            col(c, h_, 0.18 * min(s, 1))
            c.fill()
        c.save()
        c.translate(x, 480)
        c.scale(s, s)
        rr(c, -220, -160, 440, 320, 26)
        col(c, "#0b1124", 0.95)
        c.fill_preserve()
        col(c, h_)
        c.set_line_width(6)
        c.stroke()
        text(c, lab, 0, 30, 110 if len(lab) < 6 else 64, h_, family=SANS)
        text(c, sub, 0, 105, 28, "#e8ecf5", family=SANS)
        c.restore()
    if p.get("cagri"):
        text(c, p["cagri"], CX, 760, 44, "#ffffff", family=SANS, a=seg(t, 1.2, 1.6))


# A5 Arşiv fiş kartları. p: kartlar [[baslik, not], ..4], damga
def kartlar(c, t, d, p):
    paint_img(c, _paper("#6b4a33", 55))
    rgrad(c, 1600, 100, 1100, "#ffd9a0", None, 0.35, 0)
    pos = [(500, 330, -0.08), (1000, 560, 0.06), (1420, 330, -0.03), (700, 640, 0.04)]
    tq = int(t * 18) / 18
    ks = p.get("kartlar", [])[:4]
    for i, (bas, nt) in enumerate(ks):
        x, y, rot = pos[i]
        u = seg(tq, 0.2 + i * 0.6, 0.8 + i * 0.6)
        if u <= 0:
            continue
        c.save()
        c.translate(lerp(x + 1100, x, u), y)
        c.rotate(rot + (1 - u) * 0.6)
        box(c, -316, -162, 660, 360, "#000000", 0.35)
        box(c, -330, -180, 660, 360, "#efe6d5")
        box(c, -330, -110, 660, 4, "#8c3b2b")
        for k_ in range(5):
            box(c, -330, -50 + k_ * 45, 660, 2, "#2f5d62", 0.4)
        text(c, bas, -300, -130, 38, "#3b2f2f", family=SERIF, align="l")
        text(c, nt, -300, -10, 30, "#3b2f2f", family=SERIF, italic=True, align="l", bold=False)
        circ(c, 0, -170, 14, "#c89d54")
        c.restore()
    if p.get("damga"):
        s = pop(t, 0.4 + len(ks) * 0.6, 0.2)
        if s > 0:
            c.save()
            c.translate(1150, 700)
            c.rotate(-0.2)
            c.scale(s, s)
            rr(c, -260, -70, 520, 140, 12)
            col(c, "#8c3b2b", 0.85)
            c.set_line_width(8)
            c.stroke()
            text(c, p["damga"], 0, 22, 56, "#8c3b2b", family=SANS, a=0.85)
            c.restore()


# B6 Mekanik para: dişliler + gösterge. p: gosterge, deger (0..1)
def mekanik(c, t, d, p):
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
        dd = ((t * 0.25 + i / 8) % 1) * 1100
        q = (1000 + dd, 300) if dd < 300 else ((1300, dd) if dd < 700 else (1300 + dd - 700, 700))
        circ(c, *q, 16, "#d9b96e")
    c.new_path()
    c.arc(1500, 300, 160, PI, 2 * PI)
    col(c, "#e6dfcb")
    c.set_line_width(12)
    c.stroke()
    a = PI + PI * lerp(0.1, p.get("deger", 0.85), seg(t, 0.3, d * 0.8))
    line(c, [(1500, 300), (1500 + 140 * math.cos(a), 300 + 140 * math.sin(a))], "#e05a47", 10)
    text(c, p.get("gosterge", ""), 1500, 380, 40, "#e6dfcb", family=SANS)


# B9 Katmanlı (patlatılmış) yapı. p: katmanlar [[ad, "#renk"], ...]
def katman(c, t, d, p):
    box(c, 0, 0, W, H, "#f5e7c8")
    rgrad(c, CX, 200, 900, "#ffffff", None, 0.6, 0)
    ks = p.get("katmanlar", [])
    sp = seg(t, 0.3, d * 0.35) * (1 - seg(t, d * 0.85, d))
    y = 520 - len(ks) * 40
    for k_, (ad, h_) in enumerate(ks):
        yy = y + k_ * 70 * sp
        c.save()
        c.translate(CX - 200, yy)
        c.rotate(0.05 * math.sin(t * 2 + k_) * sp)
        rr(c, -310, 0, 620, 50, 25)
        col(c, h_)
        c.fill()
        c.restore()
        if sp > 0.5:
            text(c, ad, CX + 180, yy + 36, 40, "#5a3a22", family=SANS, align="l", a=(sp - 0.5) * 2)
            line(c, [(CX + 110, yy + 24), (CX + 170, yy + 24)], "#5a3a22", 3, (sp - 0.5) * 2)
        y += 50


# B14 Topografik rölyef. p: etiket
def topo(c, t, d, p):
    if "_n14" not in _BG:
        _BG["_n14"] = noise(141, [300, 120, 40])
    rise = 0.15 + 0.85 * seg(t, 0, d * 0.5)
    sea = 0.35 + 0.15 * seg(t, d * 0.6, d)
    h_ = _BG["_n14"] * rise
    pal = [(0, "#7dafc0"), (sea, "#7dafc0"), (sea + 0.01, "#d1b978"), (0.55, "#73966d"), (0.75, "#264b3c"), (0.9, "#9c7958"), (1, "#f2eee6")]
    img = lut_map(cv2.cvtColor((h_ * 255).astype(np.uint8), cv2.COLOR_GRAY2BGR), pal)
    edge = cv2.morphologyEx((h_ * 14).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0
    img[edge] = (img[edge] * 0.55).astype(np.uint8)
    paint_img(c, img)
    if p.get("etiket"):
        text(c, p["etiket"], 1860, 80, 44, "#1d3a3d", family=SANS, align="r")


# C1 Camlı arayüz katmanları: madde listesi. p: maddeler [..4]
def cam(c, t, d, p):
    box(c, 0, 0, W, H, "#0a0a0f")
    rgrad(c, 1400, 300, 700, "#6b8aff", None, 0.35, 0)
    rgrad(c, 500, 800, 600, "#a8c5ff", None, 0.2, 0)
    for k_, m in enumerate(p.get("maddeler", [])[:4]):
        u = seg(t, 0.3 + k_ * 0.6, 0.9 + k_ * 0.6)
        x = 460 + k_ * 90 + (1 - u) * 900
        y = 140 + k_ * 190
        rr(c, x, y, 900, 160, 30)
        col(c, "#1c1c28", 0.8 * u)
        c.fill_preserve()
        col(c, "#a8c5ff", 0.6 * u)
        c.set_line_width(2)
        c.stroke()
        text(c, m, x + 40, y + 98, 48, "#e8f0ff", family="Inter", align="l", a=u)
        text(c, f"{k_ + 1:02d}", x + 860, y + 98, 34, "#6b8aff", family=MONO, align="r", a=u)


# C18 Kanıt panosu: notlar kırmızı iple merkeze bağlanır. p: merkez, notlar [..6]
def pano(c, t, d, p):
    paint_img(c, _paper("#b08a5e", 181))
    pos = [(300, 220), (700, 160), (1180, 200), (1560, 330), (420, 700), (1500, 720)]
    cx_, cy_ = 1000, 560
    ns = p.get("notlar", [])[:6]
    for k_ in range(len(ns)):
        x, y = pos[k_]
        u = seg(t, d * 0.35 + k_ * 0.3, d * 0.35 + 0.6 + k_ * 0.3)
        if u > 0:
            line(c, [(x, y), (lerp(x, cx_, u), lerp(y, cy_, u))], "#c41e3a", 5)
    rr(c, cx_ - 190, cy_ - 90, 380, 180, 8)
    col(c, "#f5f0e6")
    c.fill()
    text(c, p.get("merkez", ""), cx_, cy_ + 18, 52, "#c41e3a", family=SANS)
    for k_, lab in enumerate(ns):
        x, y = pos[k_]
        a = seg(t, 0.2 + k_ * 0.35, 0.6 + k_ * 0.35)
        if a <= 0:
            continue
        c.save()
        c.translate(x, y)
        c.rotate((k_ % 2 - 0.5) * 0.1)
        box(c, -160, -60, 320, 130, "#f5f0e6", a)
        text(c, lab, 0, 20, 36, "#2c2c2c", family=SERIF, italic=True, a=a)
        c.restore()
        circ(c, x, y - 50, 12, "#d4af37")


SABLON = {k: globals()[k] for k in ["kandil", "ayet", "diyalog", "secim", "kartlar", "mekanik", "katman", "topo", "cam", "pano"]}
POST = {
    "kandil": lambda im, t: vignette(grain(im, 5, int(t * 10)), 0.45),
    "ayet": lambda im, t: vignette(grain(im, 4, int(t * 10)), 0.5),
    "diyalog": lambda im, t: vignette(im, 0.3),
    "secim": lambda im, t: vignette(glow(grain(im, 6, int(t * 15)), 0.4, 30), 0.5),
    "kartlar": lambda im, t: vignette(grain(im, 6, int(t * 18)), 0.5),
    "mekanik": lambda im, t: grain(glow(im, 0.25, 20), 5, int(t * 20)),
    "katman": lambda im, t: grain(im, 4, 1),
    "topo": lambda im, t: im,
    "cam": lambda im, t: glow(im, 0.5, 30),
    "pano": lambda im, t: vignette(grain(im, 5, 2), 0.4),
}
STIL = {"kandil": "R2", "ayet": "R4", "diyalog": "R5", "secim": "B20", "kartlar": "A5", "mekanik": "B6", "katman": "B9", "topo": "B14", "cam": "C1", "pano": "C18"}
