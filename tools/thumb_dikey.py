# Shorts kapağı (1080x1920). Kullanım: python3 tools/thumb_dikey.py girdi.png cikti.jpg "SATIR 1|SATIR 2" "ALT YAZI" [y=0.12]
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
gir, cik, yazi, alt = sys.argv[1:5]
W, H = 1080, 1920
y = int(H * float(sys.argv[5] if len(sys.argv) > 5 else 0.12))
im = Image.open(gir).convert("RGB").resize((W, H), Image.LANCZOS)
F = "yatay/fontlar/"
L = yazi.split("|")
RTL = any("\u0600" <= c <= "\u06ff" for c in yazi)  # Arapça/Urduca: Amiri + sağdan sola
BF = "Amiri-Regular.ttf" if RTL else "Cardo-Bold.ttf"
YON = {"direction": "rtl"} if RTL else {}
d = ImageDraw.Draw(im)
boy = 180 if RTL else 210
while max(d.textlength(t, font=ImageFont.truetype(F + BF, boy), **YON) for t in L) > 940: boy -= 4
f = ImageFont.truetype(F + BF, boy)
fk = ImageFont.truetype(F + (BF if RTL else "Montserrat.ttf"), 64 if RTL else 46)
if not RTL: fk.set_variation_by_axes([700])
sat = int(boy * (0.98 if RTL else 1.12)); son = y + sat * len(L)
g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).rectangle([0, y - 40, W, son + 110], fill=135)
im = Image.composite(Image.new("RGB", (W, H), (8, 10, 20)), im, g.filter(ImageFilter.GaussianBlur(80)))
d = ImageDraw.Draw(im)
for i, t in enumerate(L):
    d.text((W / 2, y + i * sat), t, font=f, anchor="ma", **YON, fill=(246, 206, 120), stroke_width=7, stroke_fill=(30, 16, 4))
d.text((W / 2, son + (70 if RTL else 34)), alt, font=fk, anchor="ma", **YON, fill=(245, 238, 222), stroke_width=3, stroke_fill=(0, 0, 0))
im.save(cik, quality=94)
