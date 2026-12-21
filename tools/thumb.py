# Kullanım: python3 tools/thumb.py girdi.jpg cikti.jpg "FİL YILI" [ust|sol|sag] [kirp x0,y0,x1,y1]
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
gir, cik, yazi = sys.argv[1:4]
yer = sys.argv[4] if len(sys.argv) > 4 else "ust"
im = Image.open(gir).convert("RGB")
if len(sys.argv) > 5:
    im = im.crop(tuple(int(v) for v in sys.argv[5].split(",")))
W, H = 1280, 720
im = im.resize((W, H), Image.LANCZOS)
F = "yatay/fontlar/"
f = ImageFont.truetype(F + "Cardo-Bold.ttf", 150)
fk = ImageFont.truetype(F + "Montserrat.ttf", 30)
fk.set_variation_by_axes([700]) if hasattr(fk, "set_variation_by_axes") else None
d0 = ImageDraw.Draw(im)
tw = d0.textbbox((0, 0), yazi, font=f)[2]
x = {"ust": (W - tw) // 2, "sol": 60, "sag": W - tw - 60}[yer]
y = 40
# arka plan karartma (yazı okunurluğu)
g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).rectangle([x - 60, 0, x + tw + 60, y + 230], fill=150)
im = Image.composite(Image.new("RGB", (W, H), (8, 10, 20)), im, g.filter(ImageFilter.GaussianBlur(60)))
# gölge
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x + 6, y + 8), yazi, font=f, fill=(0, 0, 0, 230))
im.paste(sh.filter(ImageFilter.GaussianBlur(8)), (0, 0), sh.filter(ImageFilter.GaussianBlur(8)))
d = ImageDraw.Draw(im)
d.text((x, y), yazi, font=f, fill=(246, 206, 120), stroke_width=5, stroke_fill=(40, 22, 6))
alt = "NUR YOLU · 1. BÖLÜM"
aw = d.textbbox((0, 0), alt, font=fk)[2]
d.text((x + (tw - aw) // 2, y + 178), alt, font=fk, fill=(240, 232, 215), stroke_width=2, stroke_fill=(0, 0, 0))
im.save(cik, quality=94)
