"""k50-yeni: kameraya dönük küçük yüzü ve iki açık saçı başörtüsüyle kapatır. Kullanım: k50_duzelt.py GİRİŞ ÇIKIŞ (koordinatlar 2576 genişlikte)"""
import sys
import cv2, numpy as np
im = cv2.imread(sys.argv[1]); s = im.shape[1] / 2576; rng = np.random.default_rng(5)


def ortu(maske, renk, ton=(.55, 1.15)):
    """Maskeyi kumaş gibi boyar: eski gölgenin yumuşatılmışı + dikey kıvrım + hafif boya dokusu"""
    global im
    h, w = im.shape[:2]; m = cv2.GaussianBlur(maske.astype(np.float32), (0, 0), 1.3 * s)[..., None]
    ys, xs = np.nonzero(maske); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max(); cx, gen, boy = (x0 + x1) / 2, (x1 - x0) / 2, y1 - y0
    Y, Z = np.mgrid[0:h, 0:w].astype(np.float32); u = (Z - cx) / gen; v = (Y - y0) / boy
    isik = .92 - .34 * np.abs(u) ** 2.2 - .16 * v + .05 * np.sin(u * 7 + v * 2.4) + .03 * np.sin(u * 15 - v * 3)
    doku = cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(np.float32), (0, 0), .9) * .05
    im = (im * (1 - m) + np.clip(np.array(renk, np.float32) * (isik + doku)[..., None], 0, 255) * m).astype(np.uint8)


def sac(kutu, cekirdek):
    x0, y0, x1, y1 = [round(v * s) for v in kutu]; M = np.full(im.shape[:2], cv2.GC_BGD, np.uint8)
    M[y0:y1, x0:x1] = cv2.GC_PR_BGD; cv2.fillConvexPoly(M, np.int32(np.array(cekirdek) * s), cv2.GC_FGD)
    pay = round(40 * s); k = (slice(y0 - pay, y1 + pay), slice(x0 - pay, x1 + pay)); m = M[k].copy()
    cv2.grabCut(im[k], m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    f = np.zeros(im.shape[:2], np.uint8); f[k] = np.isin(m, (1, 3)); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (round(9 * s), round(9 * s)))
    f = cv2.morphologyEx(cv2.morphologyEx(f, cv2.MORPH_CLOSE, e), cv2.MORPH_OPEN, e); n, et, ist, _ = cv2.connectedComponentsWithStats(f)
    return et == 1 + np.argmax(ist[1:, 4])


y = np.zeros(im.shape[:2], np.uint8); cv2.ellipse(y, tuple(int(v * s) for v in (1667, 589)), (int(13.5 * s), int(18 * s)), 0, 0, 360, 1, -1)
ortu(y > 0, (128, 132, 136))
ortu(sac((604, 603, 703, 681), [(655, 612), (680, 630), (690, 664), (655, 668), (620, 664), (632, 630)]), (74, 62, 128))
ortu(sac((2230, 578, 2272, 622), [(2251, 584), (2263, 602), (2264, 612), (2250, 612), (2238, 610), (2240, 596)]), (122, 108, 92))
cv2.imwrite(sys.argv[2], im, [1, 96])
