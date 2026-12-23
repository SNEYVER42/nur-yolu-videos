"""Deneme: onaylı görsellerden derinlik haritası (Depth Anything V2 Small, Apache-2.0, CPU)."""
import time, numpy as np, cv2
from PIL import Image
from transformers import pipeline
p = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device="cpu")
for f in ("h002", "h047", "h111", "h027", "h054"):
    im = Image.open(f"yatay/b02/gorsel/gemini/{f}.png").convert("RGB")
    t = time.time(); d = p(im)["predicted_depth"].squeeze().numpy(); s = time.time() - t
    d = (d - d.min()) / (d.max() - d.min())
    cv2.imwrite(f"deneme/{f}_d.png", (cv2.resize(d, im.size, interpolation=cv2.INTER_CUBIC).clip(0, 1) * 65535).astype(np.uint16))
    print(f, im.size, f"{s:.1f} sn", flush=True)
