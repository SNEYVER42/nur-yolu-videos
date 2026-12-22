# Shorts kapağı (1080x1920). Kullanım: python3 tools/thumb_dikey.py girdi.png cikti.jpg "SATIR 1|SATIR 2" "ALT YAZI" [y=0.12]
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
gir, cik, yazi, alt = sys.argv[1:5]
W, H = 1080, 1920
y = int(H * float(sys.argv[5] if len(sys.argv) > 5 else 0.12))
im = Image.open(gir).convert("RGB").resize((W, H), Image.LANCZOS)
F = "yatay/fontlar/"
L = yazi.split("|")
d = ImageDraw.Draw(im)
boy = 210
while max(d.textlength(t, font=ImageFont.truetype(F + "Cardo-Bold.ttf", boy)) for t in L) > 940: boy -= 4
f, fk = ImageFont.truetype(F + "Cardo-Bold.ttf", boy), ImageFont.truetype(F + "Montserrat.ttf", 46)
fk.set_variation_by_axes([700])
sat = int(boy * 1.12); son = y + sat * len(L)
g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).rectangle([0, y - 40, W, son + 110], fill=135)
im = Image.composite(Image.new("RGB", (W, H), (8, 10, 20)), im, g.filter(ImageFilter.GaussianBlur(80)))
d = ImageDraw.Draw(im)
for i, t in enumerate(L):
    d.text((W / 2, y + i * sat), t, font=f, anchor="ma", fill=(246, 206, 120), stroke_width=7, stroke_fill=(30, 16, 4))
d.text((W / 2, son + 34), alt, font=fk, anchor="ma", fill=(245, 238, 222), stroke_width=3, stroke_fill=(0, 0, 0))
im.save(cik, quality=94)
