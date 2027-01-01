#!/usr/bin/env python3
"""Düşük çözünürlüklü Gemini görsellerini Real-ESRGAN ile netleştirir (CPU). Büyütme oranı modelden gelir: yatay için x2, dikeye kırpılmış Shorts görselleri için x4.
Kullanım: python3 tools/netlestir.py <klasör/gorsel/gemini> <çıktı klasörü> <model.pth> [parça i/m] [klip_model.pth]
Genişliği 2000 pikselden küçük c*.png, g*.png, h*.png, m*.png ve k*.png (klip karesi) dosyaları işlenir; çıktı JPEG q95, aynı adla (.jpg).
Çıktı git'e konmaz: Release'e zip olarak yüklenir, render sırasında görsellerin üstüne açılır."""
import glob, os, sys, time
import numpy as np, cv2, torch
from spandrel import ModelLoader

src, out, mp = sys.argv[1:4]
i_, m_ = map(int, (sys.argv[4] if len(sys.argv) > 4 else "0/1").split("/"))
os.makedirs(out, exist_ok=True)
torch.set_num_threads(os.cpu_count() or 2)
MODEL = {}
for tur, yol in (("g", mp), ("k", sys.argv[5] if len(sys.argv) > 5 else mp)):  # "k": klip kareleri x2 modelle, x4'ten ~2 kat hızlı ve kaynaktan daha çok ayrıntı alır
    m = ModelLoader().load_from_file(yol); MODEL[tur] = (m.model.eval(), m.scale)
TILE, PAD = 320, 16


def buyut(img, model, S):
    """Kenar izi olmasın diye kaplamalar PAD kadar taşırılarak işlenir."""
    h, w = img.shape[:2]
    t = torch.from_numpy(img[:, :, ::-1].copy()).permute(2, 0, 1).float().div(255).unsqueeze(0)
    res = torch.zeros(1, 3, h * S, w * S)
    with torch.no_grad():
        for y in range(0, h, TILE):
            for x in range(0, w, TILE):
                y0, x0, y1, x1 = max(y - PAD, 0), max(x - PAD, 0), min(y + TILE + PAD, h), min(x + TILE + PAD, w)
                o = model(t[:, :, y0:y1, x0:x1])
                ty, tx = (y - y0) * S, (x - x0) * S
                hh, ww = min(TILE, h - y) * S, min(TILE, w - x) * S
                res[:, :, y * S:y * S + hh, x * S:x * S + ww] = o[:, :, ty:ty + hh, tx:tx + ww]
    return (res[0].clamp(0, 1).permute(1, 2, 0).numpy()[:, :, ::-1] * 255).round().astype(np.uint8)


fs = [f for f in sorted(glob.glob(os.path.join(src, "[cghkm]*.png")) + glob.glob(os.path.join(src, "[cghkm]*.jpg"))) if cv2.imread(f).shape[1] < 2000]
fs = fs[i_::m_]
print(len(fs), "görsel", flush=True)
for f in fs:
    t0 = time.time()
    img = cv2.imread(f)
    model, S = MODEL["k" if os.path.basename(f)[0] == "k" else "g"]
    o = buyut(img, model, S)
    assert o.shape[:2] == (img.shape[0] * S, img.shape[1] * S)
    cv2.imwrite(os.path.join(out, os.path.basename(f)[:-4] + ".jpg"), o, [cv2.IMWRITE_JPEG_QUALITY, 95])
    print("tamam", os.path.basename(f), o.shape[1], "x", o.shape[0], f"{time.time() - t0:.0f} sn", flush=True)
