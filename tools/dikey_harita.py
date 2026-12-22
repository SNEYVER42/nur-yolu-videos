"""Dikey (1440x2560) kabartmalı eski harita: Hicaz – Yemen. Zemin ve yazılar sabit, yalnız yol çizilir (titreme yok)."""
import numpy as np, cv2

W, H = 1440, 2560
YER = {"MEKKE": (39.83, 21.42), "SAN'A": (44.2, 15.35), "YEMEN": (44.2, 15.35)}
YOL = [(44.2, 15.35), (43.75, 16.95), (42.9, 18.2), (41.75, 19.7), (40.6, 21.1), (39.83, 21.42)]  # San'a – Sa'de – Asîr – Tâif – Mekke
_ARABISTAN = [(34.9, 29.5), (35.6, 27.6), (36.5, 26.0), (37.2, 24.8), (38.05, 24.05), (38.5, 23.4), (39.0, 22.7), (39.1, 21.6), (39.35, 20.9), (40.2, 20.15), (40.75, 19.6),
              (41.05, 19.0), (41.5, 18.1), (42.2, 17.3), (42.55, 16.8), (42.75, 15.8), (42.95, 14.8), (43.25, 13.8), (43.3, 13.2), (43.5, 12.65), (44.2, 12.65),
              (45.0, 12.8), (45.7, 13.35), (46.7, 13.5), (48.2, 14.0), (49.1, 14.5), (56, 17.5), (56, 34), (34.9, 34)]
_AFRIKA = [(33.6, 27.8), (34.6, 25.6), (35.5, 23.9), (36.7, 22.2), (37.2, 21.0), (37.2, 19.6), (37.5, 18.8), (38.5, 18.0), (39.0, 16.9), (39.5, 15.6), (40.2, 14.9),
           (41.2, 14.6), (42.2, 13.5), (42.75, 13.0), (43.2, 12.4), (43.4, 11.9), (43.1, 11.5), (43.4, 11.35), (44.0, 10.45), (45.0, 10.5), (47, 11.15), (50, 11.4), (50, 6), (28, 6), (28, 27.8)]


def pj(lon, lat):
    return 430 + (lon - 39.83) * 150, 560 + (21.42 - lat) * 155


def _gurultu(r, o):
    return cv2.resize(r.normal(0, 1, (H // o + 3, W // o + 3)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)


def zemin():
    r = np.random.default_rng(4)
    m = np.zeros((H, W), np.uint8)
    for p in (_ARABISTAN, _AFRIKA):
        cv2.fillPoly(m, [np.int32([pj(*q) for q in p])], 255, cv2.LINE_AA)
    # kıyı düz çizgi durmasın: iki ölçekli hafif girinti
    dx, dy = (cv2.GaussianBlur(_gurultu(r, 46), (0, 0), 4) * 15 + cv2.GaussianBlur(_gurultu(r, 14), (0, 0), 3) * 5 for _ in range(2))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    m = cv2.remap(m, xx + dx, yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    k = m.astype(np.float32)[:, :, None] / 255
    # kabartma: Hicaz – Asîr – Yemen dağ sırası, sol üstten ışık
    n = sum(_gurultu(r, o) * a for o, a in ((190, 1.0), (80, .7), (34, .5), (14, .22)))
    dag = np.zeros((H, W), np.float32)
    for sira in ([(37.6, 26.5), (39.0, 24.3), (40.3, 21.4), (41.6, 19.6), (42.9, 18.0), (43.8, 16.4), (44.3, 14.9), (44.6, 13.8)], [(36.3, 19.5), (38.6, 16.8), (39.4, 14.4), (41, 12.2)]):
        cv2.polylines(dag, [np.int32([pj(*q) for q in sira])], False, 1.0, 190)
    dag = cv2.GaussianBlur(cv2.resize(dag, (W // 4, H // 4)), (0, 0), 17); dag = cv2.resize(dag, (W, H))
    z = n * (0.22 + 1.0 * dag)
    isik = np.clip((cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=5) + cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=5)) * -0.045, -0.45, 0.36)[:, :, None]
    leke = (_gurultu(r, 420) * .06 + _gurultu(r, 90) * .035 + cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.1) * .05)[:, :, None]
    kara = np.array([107, 165, 201], np.float32) * (1 + isik + leke)
    deniz = np.array([75, 68, 39], np.float32) * (1 + leke)
    ic = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5)[:, :, None]
    dis = cv2.distanceTransform((m <= 127).astype(np.uint8), cv2.DIST_L2, 5)[:, :, None]
    kara *= 1 - 0.45 * np.exp(-ic / 16)
    deniz *= 1 + 0.55 * np.exp(-dis / 30) + 0.10 * (np.sin(dis / 6.5) > .55) * np.exp(-dis / 60)
    im = deniz * (1 - k) + kara * k
    d = ((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * .45) / (H / 2)) ** 2
    return np.clip(im * (1 - 0.42 * np.clip(d, 0, 1.5))[:, :, None], 0, 255).astype(np.uint8)


def tepeler_zemini():
    """kuşbakışı boz toprak ve iki tepe: Merve (üstte, kuzeyde), Safa (altta)"""
    r = np.random.default_rng(9)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    z = sum(_gurultu(r, o) * a for o, a in ((190, .5), (80, .4), (34, .3), (14, .16)))
    for x, y in (MERVE, SAFA):
        d = np.sqrt(((xx - x) / 330) ** 2 + ((yy - y) / 215) ** 2)
        t = np.exp(-d ** 2 * 1.3); z = z * (1 + 1.4 * t) + 26 * t + sum(_gurultu(r, o) * a for o, a in ((60, .9), (24, .5))) * t
    isik = 0.5 * np.tanh((cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=5) + cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=5)) * 0.045)[:, :, None]  # ışık sol üstten: tepeler kabarık görünür
    leke = (_gurultu(r, 420) * .06 + _gurultu(r, 90) * .035 + cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.1) * .05)[:, :, None]
    im = np.array([92, 144, 180], np.float32) * (1 + isik + leke)
    d = ((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * .42) / (H / 2)) ** 2
    return np.clip(im * (1 - 0.5 * np.clip(d, 0, 1.5))[:, :, None], 0, 255).astype(np.uint8)


MERVE, SAFA = (560, 520), (560, 1420)


def yol_noktalari(n=240):
    P = np.array([pj(*q) for q in YOL])
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])  # Catmull-Rom eğrisi
    out = []
    for v in np.linspace(0, len(P) - 1.0001, n):
        i, f = int(v), v % 1
        a, b, c, d = Q[i:i + 4]
        out.append(0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3))
    return np.array(out)


def yol_ciz(im, pts, u, bas=True):
    """kesikli kırmızı yol, u: 0..1; alt-piksel çizim; bas: uçtaki nokta"""
    uz = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    son = uz[-1] * u
    q = lambda s: (round(np.interp(s, uz, pts[:, 0]) * 16), round(np.interp(s, uz, pts[:, 1]) * 16))
    for renk, kal in (((12, 20, 42), 20), ((28, 41, 178), 12)):
        s = 0.0
        while s < son:
            cv2.polylines(im, [np.int32([q(v) for v in np.linspace(s, min(s + 34, son), 5)])], False, renk, kal, cv2.LINE_AA, 4); s += 58
    if bas:
        nokta(im, *(v / 16 for v in q(son)), 22, (28, 41, 178))


def nokta(im, x, y, r=20, ic=(122, 207, 241)):
    c = (round(x * 16), round(y * 16))
    cv2.circle(im, c, round((r + 9) * 16), (11, 19, 30), -1, cv2.LINE_AA, 4)
    cv2.circle(im, c, round(r * 16), ic, -1, cv2.LINE_AA, 4)
