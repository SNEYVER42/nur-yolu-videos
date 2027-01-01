"""Telefon ekranlarına yazı basar (perspektifle). Kullanım: python3 ekran_yaz.py <x2 görsel klasörü> -> gorsel/gemini/k10y.jpg, k76y.jpg
klip_hazirla.py de f3 klibindeki "Annem arıyor" için ekrana_bas ve duz'u kullanır."""
import os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
K = os.path.dirname(os.path.abspath(__file__))


def font(b, w=700):
    f = ImageFont.truetype(os.path.join(K, "..", "fontlar", "Montserrat.ttf"), b); f.set_variation_by_axes([w]); return f


def duz(en, boy, yazilar, daireler=()):
    """Saydam düz ekran. yazilar: (metin, x, y, boyut, kalınlık, renk, hiza)"""
    im = Image.new("RGBA", (en, boy), (40, 50, 60, 0)); d = ImageDraw.Draw(im)
    for x, y, r, renk in daireler:
        d.ellipse([x - r, y - r, x + r, y + r], fill=renk)
    for m, x, y, b, w, renk, h in yazilar:
        d.text((x, y), m, font=font(b, w), fill=renk, anchor=h)
    return np.asarray(im).copy()


def ekrana_bas(im, kat, koseler, guc=1.0):
    """kat: RGBA, koseler: sol üst, sağ üst, sağ alt, sol alt (im pikseli)"""
    h, w = kat.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(koseler))
    y = cv2.warpPerspective(kat, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA if h > 1000 else cv2.INTER_LINEAR)
    a = y[..., 3:].astype(np.float32) / 255 * guc
    return (im * (1 - a) + y[..., 2::-1] * a).astype(np.uint8)


def gorsel_yaz(kaynak, cikti, balonlar):
    im = cv2.imread(kaynak); s = im.shape[1] / 1920
    for q, satir, b in balonlar:
        q = np.float32(q) * s; en = int(np.linalg.norm(q[1] - q[0]) * 2); boy = int(np.linalg.norm(q[3] - q[0]) * 2); b = int(b * s * 2); n = len(satir)
        y = [(m, int(.07 * en), boy / 2 + (i - (n - 1) / 2) * b * 1.28, b, w, (38, 50, 60, 255), "lm") for i, (m, w) in enumerate(satir)]
        for m, *_r in y:
            assert font(b, _r[3]).getlength(m) < .9 * en, (m, font(b, _r[3]).getlength(m) / en)
        im = ekrana_bas(im, duz(en, boy, y), q)
    cv2.imwrite(cikti, im, [1, 95])


if __name__ == "__main__":
    X = sys.argv[1]; G = os.path.join(K, "gorsel", "gemini"); N, B = 560, 800
    gorsel_yaz(f"{X}/k10.jpg", f"{G}/k10y.jpg", [
        ([[1000, 315], [1245, 395], [1200, 485], [952, 397]], [("İş grubu", B), ("Toplantı saat kaçta?", N)], 21),
        ([[935, 420], [1172, 510], [1130, 582], [893, 490]], [("Ahmet", B), ("Abi müsait misin?", N)], 21),
        ([[822, 587], [1055, 685], [1018, 755], [785, 650]], [("Selim", B), ("Haber bekliyorum", N)], 19)])
    gorsel_yaz(f"{X}/k76.jpg", f"{G}/k76y.jpg", [
        ([[697, 262], [893, 222], [898, 262], [704, 304]], [("Bunu gördün mü?", N)], 19),
        ([[718, 320], [943, 272], [960, 375], [742, 425]], [("Senin için", N), ("neler yazmış, bak", N)], 23),
        ([[757, 432], [985, 380], [1005, 465], [780, 535]], [("Ekran görüntüsünü", N), ("atıyorum", N)], 20),
        ([[795, 545], [1010, 490], [1022, 545], [810, 605]], [("Kimseye söyleme", N)], 22),
        ([[820, 625], [1015, 575], [1030, 625], [836, 680]], [("Benden duyma", N)], 22),
        ([[850, 703], [1055, 642], [1072, 690], [866, 752]], [("Herkese yolladım", N)], 20)])
