#!/usr/bin/env python3
"""Colab'da 10 sabah Shorts'u: görselleri GPU'da x2 netleştir, ses üret, render et, sesleri dala, videoları Release'e gönder.
Çalıştırma (Colab, depo kökünde): python3 colab/sabah.py   (ortam: GH_TOKEN, ELEVEN_API_KEY)"""
import glob, os, subprocess, sys, json, urllib.request
import cv2, numpy as np, torch
from spandrel import ModelLoader

ADLAR = sorted(os.path.basename(d) for d in glob.glob("shorts/sabah-s[0-9][0-9]-*"))
assert len(ADLAR) == 10, ADLAR
TOK = os.environ["GH_TOKEN"]
DEPO = "SNEYVER42/nur-yolu-videos"
sh = lambda c: subprocess.run(c, shell=True, check=True)

# 1) Netleştir: 756x1344 -> 1512x2688 (render 1440x2560), aynı adla PNG üstüne yazılır
if not os.path.exists("/tmp/esrgan.pth"):
    sh("curl -sSfL -o /tmp/esrgan.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth")
dev = "cuda" if torch.cuda.is_available() else "cpu"
m = ModelLoader().load_from_file("/tmp/esrgan.pth").model.eval().to(dev)
for f in sorted(glob.glob("shorts/sabah-s*/gorsel/s*.png")):
    img = cv2.imread(f)
    if img.shape[1] >= 1440: continue
    t = torch.from_numpy(img[:, :, ::-1].copy()).permute(2, 0, 1).float().div(255).unsqueeze(0).to(dev)
    with torch.no_grad(): o = m(t)
    cv2.imwrite(f, (o[0].clamp(0, 1).permute(1, 2, 0).cpu().numpy()[:, :, ::-1] * 255).round().astype(np.uint8))
    print("net", f, flush=True)

# 2) Ses + 3) render
for ad in ADLAR:
    if not os.path.exists(f"shorts/{ad}/ses.mp3"): sh(f"python3 tools/tts.py tts/{ad}.json")
    sh(f"python3 tools/dikey.py shorts/{ad}")

# 4) Sesleri dala gönder (yeniden üretilmesin, kredi gitmesin) [skip ci]: GitHub işleri tetiklenmez
sh('git config user.name colab-bot; git config user.email colab-bot@users.noreply.github.com')
sh('git add shorts/sabah-s*/ses* shorts/sabah-s*/ses_parca && git commit -qm "sabah ses (Colab) [skip ci]" && git push -q origin colab-sabah || true')

# 5) Videoları Release'e yükle: shorts-<ad>/<ad>.mp4
def api(url, data=None, ctype="application/json", method=None):
    r = urllib.request.Request(url, data=data, method=method, headers={"Authorization": f"token {TOK}", "Content-Type": ctype, "Accept": "application/vnd.github+json"})
    try: b = urllib.request.urlopen(r).read(); return json.loads(b) if b else {}
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
for ad in ADLAR:
    tag = f"shorts-{ad}"
    rel = api(f"https://api.github.com/repos/{DEPO}/releases/tags/{tag}") or api(f"https://api.github.com/repos/{DEPO}/releases", json.dumps({"tag_name": tag, "name": tag, "body": "sabah shorts (Colab)", "target_commitish": "colab-sabah"}).encode())
    for a in rel.get("assets", []):
        if a["name"] == f"{ad}.mp4": api(a["url"], method="DELETE")
    mp4 = f"shorts/{ad}/cikti/{ad}.mp4"
    api(rel["upload_url"].split("{")[0] + f"?name={ad}.mp4", open(mp4, "rb").read(), "video/mp4")
    print("yüklendi", tag, flush=True)
print("BİTTİ")
