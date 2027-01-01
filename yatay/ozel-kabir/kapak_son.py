"""Gemini değerlendirmesinden sonra son kapaklar (3840x2160). Depo kökünden: python3 yatay/ozel-kabir/kapak_son.py <x2 görsel klasörü> <çıktı klasörü>"""
import os, sys
sys.path.insert(0, "tools")
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import thumb2 as t
X, C = sys.argv[1:]; os.makedirs(C, exist_ok=True)
S, B, W, H = t.SARI, t.BEYAZ, 3840, 2160
anton = lambda b: ImageFont.truetype(t.F + "Anton-Regular.ttf", b)


def ac(ad, kutu, boy=(W, H), isik=1.0, gama=1.0):
    im = Image.open(f"{X}/{ad}.jpg").convert("RGB"); w, h = im.size
    im = im.crop([round(k * s) for k, s in zip(kutu, (w, h, w, h))]).resize(boy, Image.LANCZOS).filter(ImageFilter.UnsharpMask(5, 60, 2))
    a = np.asarray(im, np.float32) / 255; a = np.clip(a * isik, 0, 1) ** gama
    a = np.clip((a - .5) * 1.1 + .52, 0, 1); g = a.mean(2, keepdims=True)
    return np.clip(g + (a - g) * 1.25, 0, 1)


def leke(a, x, y, r, k, renk=(1., .8, .48)):
    """k > 0: sıcak ışık, k < 0: karartma. x, y, r piksel"""
    Y, Z = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32); rx, ry = r if isinstance(r, tuple) else (r, r)
    m = np.exp(-(((Z - x) / rx) ** 2 + ((Y - y) / ry) ** 2))[..., None]
    return a * (1 + k * m) if k < 0 else 1 - (1 - a) * (1 - k * m * np.array(renk, np.float32))


def yaz(im, s, f, x, y, renk, hiza="mm"):
    g = Image.new("L", im.size, 0); ImageDraw.Draw(g).text((x + 14, y + 22), s, font=f, fill=255, stroke_width=26, stroke_fill=255, anchor=hiza)
    im.paste((0, 0, 0), (0, 0), g.filter(ImageFilter.GaussianBlur(30)))
    ImageDraw.Draw(im).text((x, y), s, font=f, fill=renk, stroke_width=f.size // 18, stroke_fill=(12, 10, 14), anchor=hiza)


def bitir(im, ad):
    im.save(f"{C}/{ad}.jpg", quality=90, subsampling=0)


res = lambda a: Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
# 11: daralır / genişler. Sol geçit açıldı, çizgi kalınlaştı, yazı büyüdü
sol = leke(ac("k64", (.25, 0, .75, 1), (W // 2, H), 1.35, .80), 960, 1500, 900, .20); sag = ac("k55", (.22, 0, .72, 1), (W // 2, H), 1.05)
a = np.concatenate([leke(sol, 960, 520, (1000, 420), -.35), leke(sag, 960, 520, (1000, 420), -.25)], 1); im = res(a)
ImageDraw.Draw(im).rectangle([W // 2 - 16, 0, W // 2 + 16, H], fill=(255, 255, 255))
yaz(im, "DARALIR", anton(490), W // 4, 540, B); yaz(im, "GENİŞLER", anton(490), 3 * W // 4, 540, S); bitir(im, "11-daralir-genisler")
# 7: herkes gitti. Yazı ayaklardan çekildi, ufuk ısındı
a = ac("k02", (0, 0, 1, 1), isik=1.12); a = leke(leke(leke(a, 1900, 1120, (1500, 260), .42), 1900, 2100, (2400, 420), -.35), 1920, 400, (2200, 420), -.35); im = res(a)
yaz(im, "HERKES", anton(560), 1060, 470, B); yaz(im, "GİTTİ", anton(560), 2830, 470, S); bitir(im, "07-herkes-gitti")
# 10: yakın kırpma, yeni yazı
a = leke(ac("k07", (.435, .045, .835, .445)), 2900, 1000, (1100, 900), -.5); im = res(a)
yaz(im, "O AKŞAMI", anton(560), 3700, 640, B, "rm"); yaz(im, "GÖREMEDİ", anton(560), 3700, 1300, S, "rm"); bitir(im, "10-o-aksami-goremedi")
# 21: erteleme ve kabir
sol = ac("k90", (.36, .03, .86, 1), (W // 2, H), 1.1); sag = leke(ac("k01", (.20, 0, .70, 1), (W // 2, H), 1.1), 1000, 560, 420, .25)
a = np.concatenate([sol, sag], 1); a = leke(a, 1920, 1750, (2300, 480), -.6); im = res(a)
ImageDraw.Draw(im).rectangle([W // 2 - 14, 0, W // 2 + 14, 1400], fill=(255, 255, 255))
yaz(im, "YARIN YOKTU", anton(600), 1760, 1710, S); bitir(im, "21-yarin-yoktu")
