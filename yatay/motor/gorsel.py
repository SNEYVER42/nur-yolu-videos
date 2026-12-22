"""Hazır görsel (Gemini vb.) sahnesi: kapla-kırp + Ken Burns. Görsel stili işlemleri sonra eklenecek (bkz. SKILL.md)."""
import cv2, numpy as np
import k
from k import W, H, lerp, ease

PAD = 1.22  # Ken Burns payı


def yukle(yol):
    img = cv2.imread(yol, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(yol)
    tw, th = int(W * PAD * k.OLCEK), int(H * PAD * k.OLCEK)
    s = max(tw / img.shape[1], th / img.shape[0])
    img = cv2.resize(img, (int(img.shape[1] * s + 0.5), int(img.shape[0] * s + 0.5)), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4)
    y0, x0 = (img.shape[0] - th) // 2, (img.shape[1] - tw) // 2
    return img[y0:y0 + th, x0:x0 + tw].copy()


def kb(src, u, z0=1.0, z1=1.12, f0=(0.5, 0.5), f1=(0.5, 0.5)):
    """u: 0..1 sahne ilerlemesi. Alt-piksel warpAffine: titreme yok."""
    u = ease(u)
    gw, gh = round(W * k.OLCEK), round(H * k.OLCEK)
    z = lerp(z0, z1, u) * (gw / src.shape[1]) * PAD
    fx, fy = lerp(f0[0], f1[0], u), lerp(f0[1], f1[1], u)
    sw, sh = gw / z, gh / z
    cx = min(max(fx * src.shape[1], sw / 2), src.shape[1] - sw / 2)
    cy = min(max(fy * src.shape[0], sh / 2), src.shape[0] - sh / 2)
    M = np.float32([[z, 0, gw / 2 - cx * z], [0, z, gh / 2 - cy * z]])
    return cv2.warpAffine(src, M, (gw, gh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
