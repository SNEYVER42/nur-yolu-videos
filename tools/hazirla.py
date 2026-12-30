"""Hareketli Shorts hazırlığı (GitHub, CPU): bir görseli x4 netleştirir, derinlik haritasını ve bölge maskelerini çıkarır.
Kullanım: python3 tools/hazirla.py <görsel> <çıktı klasörü> <RealESRGAN_x4plus.pth>
Çıktı: <ad>.jpg (net), <ad>_d.png (derinlik, 16 bit, açık = yakın), <ad>_<bölge>.png (8 bit yumuşak maske)"""
import os, sys, time
import cv2, numpy as np, torch
from PIL import Image
from transformers import pipeline, CLIPSegForImageSegmentation, CLIPSegProcessor

BOLGE = {"kutuk": "a wooden log", "ates": "fire flames", "altin": "gold coins", "yaprak": "green leaves and plants",
         "yelken": "a white ship sail", "bulut": "clouds", "su": "sea water waves", "insan": "a person", "gok": "sky"}
f, cik, model = sys.argv[1:]
os.makedirs(cik, exist_ok=True); ad = os.path.splitext(os.path.basename(f))[0]
im = Image.open(f).convert("RGB"); BOY = (756, 1344)  # maskeler ve derinlik bu boyda yeter

d = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device="cpu")(im)["predicted_depth"].squeeze().numpy()
d = (d - d.min()) / (d.max() - d.min())
cv2.imwrite(f"{cik}/{ad}_d.png", (cv2.resize(d, BOY, interpolation=cv2.INTER_CUBIC).clip(0, 1) * 65535).astype(np.uint16))

p = CLIPSegProcessor.from_pretrained("CIDAS/clipseg-rd64-refined"); m = CLIPSegForImageSegmentation.from_pretrained("CIDAS/clipseg-rd64-refined")
g = p(text=list(BOLGE.values()), images=[im] * len(BOLGE), padding=True, return_tensors="pt")
with torch.no_grad(): o = torch.sigmoid(m(**g).logits).numpy()
for k, x in zip(BOLGE, o): cv2.imwrite(f"{cik}/{ad}_{k}.png", (cv2.resize(x, BOY, interpolation=cv2.INTER_CUBIC).clip(0, 1) * 255).astype(np.uint8))

# sınırları keskin bölgeler ADE20K bölütlemesinden (gök, deniz, insan, ağaç...): etiket haritası
s = pipeline("image-segmentation", model="nvidia/segformer-b4-finetuned-ade-512-512", device="cpu")(im)
for x in s: cv2.imwrite(f"{cik}/{ad}_ade-{x['label'].split(',')[0].split(';')[0].replace(' ', '_')}.png", cv2.resize(np.array(x["mask"]), BOY, interpolation=cv2.INTER_LINEAR))
print(ad, [x["label"] for x in s], flush=True)

a = cv2.imread(f)
if a.shape[1] < 1440:
    from spandrel import ModelLoader
    n = ModelLoader().load_from_file(model).model.eval(); t0 = time.time()
    t = torch.from_numpy(a[:, :, ::-1].copy()).permute(2, 0, 1).float().div(255)[None]; pay, adim = 16, 256
    sonuc = np.zeros((a.shape[0] * 4, a.shape[1] * 4, 3), np.uint8)  # karo karo: bellek taşmaz, 16 px pay ek yeri bırakmaz
    with torch.no_grad():
        for y in range(0, a.shape[0], adim):
            for x in range(0, a.shape[1], adim):
                y0, x0 = max(y - pay, 0), max(x - pay, 0); y1, x1 = min(y + adim + pay, a.shape[0]), min(x + adim + pay, a.shape[1])
                r = (n(t[:, :, y0:y1, x0:x1])[0].clamp(0, 1).permute(1, 2, 0).numpy() * 255).round().astype(np.uint8)
                h, w = min(adim, a.shape[0] - y) * 4, min(adim, a.shape[1] - x) * 4
                sonuc[y * 4:y * 4 + h, x * 4:x * 4 + w] = r[(y - y0) * 4:(y - y0) * 4 + h, (x - x0) * 4:(x - x0) * 4 + w]
    a = sonuc[:, :, ::-1]; print(f"net {time.time() - t0:.0f} sn", flush=True)
cv2.imwrite(f"{cik}/{ad}.jpg", a, [cv2.IMWRITE_JPEG_QUALITY, 95])
