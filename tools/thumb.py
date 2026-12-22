# Kullanım: python3 tools/thumb.py girdi.jpg cikti.jpg "SATIR 1|SATIR 2" [ust|sol|sag] [kirp x0,y0,x1,y1] ["ALT YAZI"]
# Yazı alana sığacak kadar küçültülür; "|" satır böler.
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
satirlar = yazi.split("|")
maxw = 860 if yer == "ust" else 640
boy = 150
while True:
    f = ImageFont.truetype(F + "Cardo-Bold.ttf", boy)
    d0 = ImageDraw.Draw(im)
    gen = [d0.textbbox((0, 0), t, font=f)[2] for t in satirlar]
    if max(gen) <= maxw or boy <= 60: break
    boy -= 4
fk = ImageFont.truetype(F + "Montserrat.ttf", 30); fk.set_variation_by_axes([700])
tw = max(gen); sh_y = int(boy * 1.05)
x0 = {"ust": (W - tw) // 2, "sol": 60, "sag": W - tw - 60}[yer]
y = 40; alt_y = y + sh_y * len(satirlar) + boy // 4
g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).rectangle([x0 - 60, 0, x0 + tw + 60, alt_y + 60], fill=150)
im = Image.composite(Image.new("RGB", (W, H), (8, 10, 20)), im, g.filter(ImageFilter.GaussianBlur(60)))
for i, t in enumerate(satirlar):
    x = x0 + (tw - gen[i]) // 2; yy = y + i * sh_y
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x + 6, yy + 8), t, font=f, fill=(0, 0, 0, 230))
    b = sh.filter(ImageFilter.GaussianBlur(8)); im.paste(b, (0, 0), b)
    ImageDraw.Draw(im).text((x, yy), t, font=f, fill=(246, 206, 120), stroke_width=max(3, boy // 30), stroke_fill=(40, 22, 6))
d = ImageDraw.Draw(im)
alt = sys.argv[6] if len(sys.argv) > 6 else "NUR YOLU"
aw = d.textbbox((0, 0), alt, font=fk)[2]
d.text((x0 + (tw - aw) // 2, alt_y), alt, font=fk, fill=(240, 232, 215), stroke_width=2, stroke_fill=(0, 0, 0))
im.save(cik, quality=94)
