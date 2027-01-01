"""20 kapak denemesi + 10'arlı numaralı iki pano. Depo kökünden: python3 yatay/ozel-kabir/kapak20_yap.py <x2 görsel klasörü> <çıktı klasörü>"""
import os, sys
sys.path.insert(0, "tools")
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import thumb2 as t
_f = t.font
t.font = lambda boy, w=900, ad="Montserrat": ImageFont.truetype(t.F + "Anton-Regular.ttf", boy) if ad == "Anton" else _f(boy, w, ad)  # Anton tek kalınlıkta
X, C = sys.argv[1:]; os.makedirs(C, exist_ok=True)
S, B, K = t.SARI, t.BEYAZ, (255, 96, 74)
# iki görselden yan yana zemin (11)
a, b = (Image.open(f"{X}/{n}.jpg").convert("RGB").resize((1920, 1072)) for n in ("k64", "k55"))
m = Image.new("RGB", (1920, 1072)); m.paste(a.crop((480, 0, 1440, 1072)), (0, 0)); m.paste(b.crop((420, 0, 1380, 1072)), (960, 0)); ImageDraw.Draw(m).rectangle([955, 0, 965, 1072], fill=(255, 255, 255)); m.save("/tmp/ikili.jpg", quality=95)
T = (0, 0, 1, 1)
# görsel, kırpma, satırlar, yer, hiza, karart, ışık, yazı tipi
L = [
    ("k01", (.10, 0, 1, .90), [("BİR SORU", 210, S), ("DAHA", 210, B)], (70, 560), "l", (450, 800, 900, 420, .6), [(1010, 270, 190, .22)], "Montserrat"),
    ("kapak-b", T, [("AYAK", 230, S), ("SESLERİ", 230, B)], (70, 50), "l", (500, 250, 900, 380, .45), [(1420, 365, 170, .5)], "Montserrat"),
    ("k14", (.14, .16, .98, 1), [("AKŞAM", 220, S), ("OLMADI", 220, B)], (70, 40), "l", (520, 260, 900, 380, .6), [(900, 820, 260, .25)], "Montserrat"),
    ("k01", T, [("İLK GECE", 330, B)], (960, 640), "m", (960, 850, 1300, 330, .7), [(960, 280, 220, .25)], "Anton"),
    ("k04", T, [("SORULAR", 300, B), ("BAŞLAR", 300, S)], (960, 130), "m", (960, 460, 1100, 520, .5), [], "Anton"),
    ("k47", T, [("İLK", 260, B), ("DURAK", 260, S)], (80, 420), "l", (450, 700, 800, 420, .55), [(960, 260, 200, .12)], "Montserrat"),
    ("k02", T, [("HERKES", 230, B), ("GİTTİ", 290, S)], (1850, 300), "r", (1500, 570, 700, 420, .55), [(960, 560, 380, .22)], "Montserrat"),
    ("k34", (.08, .10, .92, .94), [("O GECE", 320, S)], (960, 40), "m", (960, 220, 1200, 330, .5), [(960, 620, 380, .18)], "Anton"),
    ("k54", (.08, 0, .92, .84), [("KAPI", 240, B), ("AÇILIR", 240, S)], (70, 480), "l", (420, 740, 700, 420, .5), [(930, 420, 240, .22)], "Montserrat"),
    ("k07", (.34, .02, .86, .54), [("SON", 250, B), ("SABAHI", 250, S)], (1880, 300), "r", (1500, 560, 700, 420, .6), [], "Montserrat"),
    ("/tmp/ikili", T, [("DARALIR  GENİŞLER", 180, S)], (985, 560), "m", (960, 680, 1400, 240, .6), [], "Montserrat"),
    ("k78", (.08, .16, .92, 1), [("İKİ KABİR", 300, S)], (960, 660), "m", (960, 860, 1300, 300, .6), [], "Anton"),
    ("k19", (.06, .02, .96, .92), [("NE", 250, B), ("KALIR?", 250, S)], (70, 30), "l", (420, 280, 760, 400, .6), [], "Montserrat"),
    ("k60", T, [("BİRİ", 260, B), ("GELİR", 260, S)], (1850, 260), "r", (1450, 540, 760, 460, .5), [(700, 420, 230, .3)], "Montserrat"),
    ("k10", (.12, 0, .90, .78), [("17", 430, K), ("MESAJ", 210, B)], (70, 60), "l", (360, 360, 560, 480, .55), [], "Montserrat"),
    ("k36", T, [("BUNU", 210, B), ("NEREDEN", 210, B), ("BİLİYORSUN?", 210, S)], (960, 170), "m", None, [(960, 540, 700, .16)], "Montserrat"),
    ("k52", T, [("RABBİN", 290, B), ("KİM?", 330, S)], (90, 180), "l", (620, 560, 900, 560, .5), [(1650, 200, 420, .25)], "Montserrat"),
    ("k28", (.06, .04, .94, .92), [("DÖNÜŞ", 300, B), ("YOK", 340, K)], (960, 180), "m", (960, 560, 900, 520, .5), [(960, 1000, 300, .2)], "Anton"),
    ("k23", T, [("ÜÇ ŞEY", 230, S), ("GİDER", 230, B)], (960, 30), "m", (960, 290, 1100, 380, .6), [(900, 380, 300, .2)], "Montserrat"),
    ("k51", T, [("HAZIR", 240, B), ("MISIN?", 240, S)], (1860, 50), "r", (1400, 300, 800, 420, .5), [(1400, 800, 380, .15)], "Montserrat"),
]
for i, (g, kr, sat, yer, hz, ka, isik, yt) in enumerate(L, 1):
    t.kapak(g + ".jpg" if g[0] == "/" else f"{X}/{g}.jpg", f"{C}/{i:02d}.jpg", kr, sat, yer, hiza=hz, karart=ka, isik=isik, rozet=None, yazitipi=yt, en=1780)
for p in (0, 1):
    P = Image.new("RGB", (2400, 3560), (24, 24, 28)); d = ImageDraw.Draw(P)
    for j in range(10):
        n = p * 10 + j + 1; x, y = 20 + (j % 2) * 1190, 20 + (j // 2) * 708
        P.paste(Image.open(f"{C}/{n:02d}.jpg").resize((1170, 658), Image.LANCZOS), (x, y))
        d.rounded_rectangle([x + 1040, y + 548, x + 1160, y + 648], 18, fill=(255, 255, 255)); d.text((x + 1100, y + 598), str(n), font=t.font(70), fill=(0, 0, 0), anchor="mm")
    P.save(f"{C}/pano-{p + 1}.jpg", quality=92)
