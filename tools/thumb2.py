# Büyük, kalın yazılı kapak (1920x1080). Kullanım: thumb2.kapak(girdi, cikti, kirp=(x0,y0,x1,y1) 0-1, satirlar=[(yazi, boy, renk)], yer=(x,y), hiza, isik=[(x,y,yaricap,guc)], sutun=None)
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1920, 1080
F = "yatay/fontlar/"
SARI, BEYAZ = (255, 205, 60), (255, 255, 255)

def font(boy, w=900, ad="Montserrat"):
    f = ImageFont.truetype(F + ad + ".ttf", boy)
    e = {"Weight": w, "Width": 100, "Slant": 0}
    f.set_variation_by_axes([e[(a["name"].decode() if isinstance(a["name"], bytes) else a["name"])] for a in f.get_variation_axes()]); return f

def kapak(gir, cik, kirp, satirlar, yer, hiza="l", isik=(), sutun=None, karart=None, rozet="2. BÖLÜM", rozet_yer=(60, 60), yazitipi="Montserrat", en=None, aralik=1.08):
    im = Image.open(gir).convert("RGB"); w, h = im.size
    im = im.crop([int(kirp[0] * w), int(kirp[1] * h), int(kirp[2] * w), int(kirp[3] * h)]).resize((W, H), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255
    a = np.clip((a - .5) * 1.12 + .52, 0, 1); g = a.mean(2, keepdims=True); a = np.clip(g + (a - g) * 1.28, 0, 1)
    Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
    if karart:  # yazının altı koyulaşır: (x, y, rx, ry, güç)
        x, y, rx, ry, k = karart; a *= (1 - k * np.exp(-(((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2)))[..., None]
    L = np.zeros((H, W), np.float32)
    for x, y, r, k in isik: L += k * np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (2 * r * r))
    if sutun:  # göğe yükselen ışık: (x, y_alt, genişlik, güç)
        x, y, s, k = sutun; t = np.clip((y - Y) / y, 0, 1); gen = s * (1.1 + .7 * t)
        L += k * np.exp(-((X - x) / gen) ** 2) * (1 - t) ** .5 * np.clip((y - Y) / 90, 0, 1)
    a = 1 - (1 - a) * (1 - np.clip(L[..., None] * np.array([1., .86, .55], np.float32), 0, 1))
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)); y = yer[1]
    for t, boy, renk in satirlar:
        d = ImageDraw.Draw(im)
        while en and d.textlength(t, font=font(boy, ad=yazitipi)) > en: boy -= 4  # sığana kadar küçült
        f = font(boy, ad=yazitipi); b = d.textbbox((0, 0), t, font=f); x = yer[0] - {"l": b[0], "m": (b[0] + b[2]) // 2, "r": b[2]}[hiza]
        s = Image.new("L", (W, H), 0); ImageDraw.Draw(s).text((x + 8, y + 12), t, font=f, fill=255, stroke_width=14, stroke_fill=255)
        im.paste((0, 0, 0), (0, 0), s.filter(ImageFilter.GaussianBlur(16)))
        ImageDraw.Draw(im).text((x, y), t, font=f, fill=renk, stroke_width=max(8, boy // 18), stroke_fill=(12, 10, 14)); y += int(boy * aralik)
    if rozet:
        d = ImageDraw.Draw(im); f = font(50, 800, yazitipi); b = d.textbbox((0, 0), rozet, font=f); x, y = rozet_yer
        d.rounded_rectangle([x, y, x + b[2] - b[0] + 56, y + 84], 16, fill=SARI); d.text((x + 28 - b[0], y + 42), rozet, font=f, fill=(20, 16, 10), anchor="lm")
    im.save(cik, quality=92, subsampling=0)
