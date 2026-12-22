"""UYGULANDI (22.12.2026), yeniden çalıştırma. Yüz kuralı: ailenin kenardan görünen yanak/sakalını, sarıktan (ya da başörtüsünden) sarkan kumaşla kapatır.
Kumaş dokusu aynı görselin sırt kısmından alınır. Koordinatlar baş çevresindeki karede, 380 birim üzerinden.
Kullanım: python3 yatay/b02/yuz_rotus.py <girdi klasörü> <çıktı klasörü> [no ..]"""
import cv2, numpy as np, sys
R = {119: ((.46, .42, .08), [(212, 234), (228, 224), (238, 212), (247, 222), (250, 300), (243, 305), (226, 298), (214, 291)], (170, 318, 225, 376)),
     66: ((.335, .25, .08), [(233, 201), (247, 193), (259, 179), (264, 189), (264, 240), (261, 268), (255, 268), (245, 258), (232, 239)], (140, 280, 195, 350)),
     63: ((.29, .55, .09), [(225, 188), (250, 171), (268, 148), (277, 148), (278, 190), (275, 232), (267, 253), (250, 244), (237, 215)], (185, 262, 250, 340)),
     64: ((.39, .13, .09), [(205, 256), (225, 251), (240, 239), (247, 225), (253, 232), (251, 290), (245, 319), (228, 307), (212, 301), (205, 292)], (150, 312, 205, 376)),
     65: ((.43, .38, .08), [(245, 216), (262, 207), (272, 187), (277, 191), (277, 230), (275, 263), (268, 263), (256, 241), (246, 228)], (185, 280, 240, 350)),
     67: ((.47, .4, .07), [(206, 200), (222, 195), (234, 179), (238, 186), (239, 237), (232, 239), (214, 233), (207, 224)], (150, 255, 200, 325)),
     68: ((.48, .3, .09), [(207, 208), (226, 203), (240, 191), (249, 178), (249, 206), (247, 257), (238, 257), (220, 247), (209, 241)], (150, 262, 215, 330)),
     16: ((.28, .45, .12), [(232, 186), (246, 172), (251, 176), (250, 200), (245, 224), (236, 236), (232, 215)], (195, 160, 228, 230)),
     89: ((.6, .5, .1), [(102, 165), (116, 158), (119, 212), (109, 208), (101, 186)], (125, 165, 155, 225))}
gir, cik = sys.argv[1:3]
secim = [int(v) for v in sys.argv[3:]] or list(R)
rng = np.random.default_rng(2)
for n, ((x, y, r), pol, (sx0, sy0, sx1, sy1)) in R.items():
    if n not in secim:
        continue
    f = f"{gir}/h{n:03d}.png"; im = cv2.imread(f); h, w = im.shape[:2]
    q = int(r * w); X = min(max(int(x * w), q), w - q); Y = min(max(int(y * h), q), h - q); k = 2 * q / 380
    ox, oy = X - q, Y - q
    P = np.array([(ox + a * k, oy + b * k) for a, b in pol])
    x0, y0 = np.floor(P.min(0)).astype(int); x1, y1 = np.ceil(P.max(0)).astype(int) + 1
    doku = im[int(oy + sy0 * k):int(oy + sy1 * k), int(ox + sx0 * k):int(ox + sx1 * k)]
    yama = cv2.resize(doku, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32)
    u = np.linspace(0, 1, x1 - x0)[None, :, None]
    if n not in (16, 89):  # sarık ucu: içte gölge, iki kıvrım, dışta ışık
        yama *= np.float32([0.95, 1.0, 1.04])  # hafif sıcak
        yama *= 0.88 + 0.28 * u - 0.16 * np.exp(-((u - .38) / .05) ** 2) - 0.12 * np.exp(-((u - .68) / .045) ** 2)
    SS = 8
    m = np.zeros(((y1 - y0) * SS, (x1 - x0) * SS), np.uint8)
    cv2.fillPoly(m, [np.int32((P - (x0, y0)) * SS)], 255)
    m = cv2.GaussianBlur(cv2.resize(m, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA), (3, 3), 0).astype(np.float32)[:, :, None] / 255
    b = im[y0:y1, x0:x1].astype(np.float32)
    im[y0:y1, x0:x1] = np.clip(b * (1 - m) + yama * m, 0, 255).astype(np.uint8)
    cv2.imwrite(f"{cik}/h{n:03d}.png", im)
