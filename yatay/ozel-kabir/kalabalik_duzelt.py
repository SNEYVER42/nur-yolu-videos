"""f12 (kalabalık): iki açık saçı ve kameraya dönük uzak yüzü başörtüsü rengine boyar. Konumlar elle okundu (kare: x, y), arası doğrusal. klip_hazirla.py kullanır."""
import cv2, numpy as np
# ad: konumlar, yarıçap x/y (baş, son), alt sınır (y'den aşağı px), renk BGR, seçilecek tonlar
HEDEF = [
    ({0: (321, 318), 18: (342, 319), 36: (357, 314), 54: (383, 313), 74: (398, 313), 95: (415, 314)}, (25, 25), (20, 20), (19, 13), (70, 60, 122), "sac"),
    ({0: (1115, 297), 18: (1111, 297), 36: (1106, 295), 54: (1102, 294), 74: (1092, 294), 95: (1090, 293)}, (10, 11), (9, 10), (9, 8), (112, 98, 84), "sac"),
    ({0: (828, 300), 18: (824, 299), 36: (826, 296), 54: (822, 294), 74: (822, 294), 95: (820, 293)}, (10, 11), (9, 10), (9, 9), (120, 124, 128), "ten"),
]


def duzelt(F):
    h, w = F[0].shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); S = []
    for i, f in enumerate(F):
        g = f.astype(np.float32); u = i / (len(F) - 1); hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); H, Sa, V = [hsv[..., k].astype(int) for k in range(3)]
        for kon, r0, r1, alt, renk, tur in HEDEF:
            k = sorted(kon); cx, cy = (np.interp(i, k, [kon[a][e] for a in k]) for e in (0, 1)); rx, ry = (r0[e] + (r1[e] - r0[e]) * u for e in (0, 1))
            bolge = (((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 < 1) & (Y < cy + alt[0] + (alt[1] - alt[0]) * u)
            ton = ((H < 20) | (H > 172)) & (Sa > 45) & (V < 175) if tur == "sac" else (f[..., 2].astype(int) - f[..., 0] > 22) & (V > 70)
            m = (bolge & ton).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)) * bolge
            m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.1)[..., None]
            isik = 1.02 - .30 * np.abs((X - cx) / rx) ** 2 - .14 * (Y - cy) / ry + .0016 * (cv2.GaussianBlur(f, (0, 0), 2).mean(2) - 60)
            g = g * (1 - m) + np.array(renk, np.float32) * np.clip(isik, .45, 1.2)[..., None] * m
        S.append(np.clip(g, 0, 255).astype(np.uint8))
    return S
