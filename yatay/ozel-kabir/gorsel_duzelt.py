"""Gemini 2. tur raporu: k29'daki iri ayak izlerini küçültür, k76y'deki boş baloncuğu siler. Kaynak: gorsel/yedek/*-eski.jpg (yoksa şimdiki görsel yedeklenir).
ekran_yaz.py yeniden çalışırsa k76y'nin yedeği silinip bu dosya da yeniden çalıştırılır."""
import os, shutil, sys, cv2, numpy as np
K = os.path.dirname(os.path.abspath(__file__)); G, Y = f"{K}/gorsel/gemini", f"{K}/gorsel/yedek"


def oku(ad):
    if not os.path.exists(f"{Y}/{ad}-eski.jpg"):
        shutil.copy(f"{G}/{ad}.jpg", f"{Y}/{ad}-eski.jpg")
    return cv2.imread(f"{Y}/{ad}-eski.jpg")


def sil(im, kutular, olcek):
    """Kutuları çevresindeki dokuyla doldurur (yarı boyda inpaint + komşu bölgenin greni)"""
    m = np.zeros(im.shape[:2], np.uint8)
    for x, y, rx, ry in kutular:
        cv2.ellipse(m, (int(x * olcek), int(y * olcek)), (int(rx * olcek), int(ry * olcek)), 0, 0, 360, 255, -1)
    k = 4; a = cv2.inpaint(cv2.resize(im, None, fx=1 / k, fy=1 / k, interpolation=3), cv2.resize(m, (im.shape[1] // k, im.shape[0] // k), interpolation=0), 9, cv2.INPAINT_TELEA)
    a = cv2.resize(a, im.shape[1::-1], interpolation=cv2.INTER_CUBIC).astype(np.float32)
    f = im.astype(np.float32); gren = f - cv2.GaussianBlur(f, (0, 0), 6); gren = np.roll(gren, int(150 * olcek), 1)
    q = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 5 * olcek)[..., None]
    return f * (1 - q) + (a + gren) * q


# k29 izleri: kırpımda okunan merkez ve yarıçap (kırpım: x 780-1140, y 520-1080 -> 1080x1680, yani 3 kat)
IZ = [(570, 106, 38, 26), (482, 142, 40, 26), (585, 182, 42, 28), (477, 221, 46, 30), (608, 263, 50, 34), (470, 320, 54, 37), (620, 372, 58, 42), (455, 440, 66, 48), (635, 512, 74, 56),
      (430, 607, 84, 66), (666, 711, 94, 78), (400, 850, 108, 98), (688, 1010, 124, 118), (342, 1236, 142, 154), (740, 1484, 164, 184)]

if __name__ == "__main__":
    k29 = f"{Y}/k29-eski.jpg"
    if not os.path.exists(k29):
        shutil.copy(sys.argv[1] + "/k29.jpg", k29)  # Release gorsel_x2.zip klasörü
    im = cv2.imread(k29); s = im.shape[1] / 1920; L = [(780 + x / 3, 520 + y / 3, rx / 3, ry / 3) for x, y, rx, ry in IZ]
    temiz = sil(im, L, s); kabart = (im.astype(np.float32) + 4) / (cv2.GaussianBlur(temiz, (0, 0), 3) + 4); son = temiz.copy(); KUC = .5
    for x, y, rx, ry in L:  # her iz kendi yerinde yarı boya iner: kabartma (ışık-gölge oranı) küçültülüp temiz zemine çarpılır
        a, b = int(rx * s * 1.15), int(ry * s * 1.15); cx, cy = int(x * s), int(y * s); b = min(b, im.shape[0] - cy - 1)
        p = cv2.resize(kabart[cy - b:cy + b, cx - a:cx + a], None, fx=KUC, fy=KUC, interpolation=cv2.INTER_AREA); h, w = p.shape[:2]
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); m = np.clip((1 - ((xx - w / 2) / (w / 2)) ** 2 - ((yy - h / 2) / (h / 2)) ** 2) * 5, 0, 1)[..., None]
        k = son[cy - h // 2:cy - h // 2 + h, cx - w // 2:cx - w // 2 + w]; k[:] = k * (1 + (p - 1) * m)
    cv2.imwrite(f"{G}/k29.jpg", np.clip(son, 0, 255).astype(np.uint8), [1, 95])
    im = oku("k76y"); s = im.shape[1] / 1920; m = np.zeros(im.shape[:2], np.uint8)
    cv2.fillConvexPoly(m, np.int32(np.float32([[866, 786], [950, 758], [972, 768], [974, 794], [966, 804], [892, 826], [872, 832]]) * s), 255); m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    cv2.imwrite(f"{G}/k76y.jpg", cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA), [1, 95])
