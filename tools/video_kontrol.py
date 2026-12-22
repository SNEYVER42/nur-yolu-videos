#!/usr/bin/env python3
"""Render sonrası otomatik kontrol: teknik ölçümler + sahne ortası kareleri.
Kullanım: python3 tools/video_kontrol.py <video.mp4> <klasör> <çıktı_dizini>
Çıktı: kontrol.txt (rapor) ve kontrol.jpg (her sahnenin ortasından bir kare, numaralı).
Ciddi hata varsa çıkış kodu 1 (iş kırmızı görünür)."""
import json, os, re, subprocess, sys
import cv2, numpy as np

vid, klasor, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
plan = json.load(open(os.path.join(klasor, "plan.json"), encoding="utf-8"))
rap, hata = [], []


def ff(args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *args], capture_output=True, text=True).stderr


pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", vid],
                               capture_output=True, text=True).stdout)
v = next(s for s in pr["streams"] if s["codec_type"] == "video")
a = [s for s in pr["streams"] if s["codec_type"] == "audio"]
sure = float(pr["format"]["duration"])
rap.append(f"Görüntü: {v['width']}x{v['height']} {v['r_frame_rate']} fps, {v['codec_name']}; süre {sure:.1f} sn (plan {plan['sure']:.1f}); boyut {int(pr['format']['size']) / 1e9:.2f} GB")
if (v["width"], v["height"]) != (2560, 1440):
    hata.append("çözünürlük 2560x1440 değil")
if abs(float(v.get("duration", sure)) - plan["sure"]) > 1.5:  # ses tam olsa da görüntü kısa kalabilir
    hata.append(f"görüntü akışı {float(v['duration']):.1f} sn, plan {plan['sure']:.1f}")
if abs(sure - plan["sure"]) > 1.5:
    hata.append(f"süre plandan farklı ({sure:.1f} / {plan['sure']:.1f})")
if not a:
    hata.append("ses yok")

e = ff(["-i", vid, "-vf", "scale=640:-2,blackdetect=d=0.7:pix_th=0.06", "-an", "-f", "null", "-"])
siyah = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)
rap.append(f"Siyah ekran (≥0,7 sn): {len(siyah)} " + " ".join(f"{float(x):.1f}-{float(y):.1f}" for x, y in siyah))
if any(float(y) - float(x) > 1.5 for x, y in siyah):
    hata.append("1,5 sn'den uzun siyah ekran")

e = ff(["-i", vid, "-vf", "scale=640:-2,freezedetect=n=0.0008:d=6", "-an", "-f", "null", "-"])
don = re.findall(r"freeze_start: ([\d.]+)", e)
rap.append(f"Donmuş görüntü (≥6 sn hareketsiz): {len(don)} " + " ".join(f"{float(x):.1f}" for x in don))

if a:
    e = ff(["-i", vid, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"])
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)
    rap.append(f"Ses yüksekliği: {I[-1] if I else '?'} LUFS (YouTube hedefi ≈ -14), tepe {tp[-1] if tp else '?'} dBFS")
    if tp and float(tp[-1]) > -0.3:
        hata.append("ses tepesi 0 dB'ye dayanıyor (patlama riski)")
    e = ff(["-i", vid, "-vn", "-af", "silencedetect=n=-45dB:d=2.5", "-f", "null", "-"])
    ses = re.findall(r"silence_start: ([\d.]+)", e)
    rap.append(f"Sessizlik (≥2,5 sn): {len(ses)} " + " ".join(f"{float(x):.1f}" for x in ses))

# her sahnenin ortasından kare
sh = plan["sahneler"]
ims = []
cap = cv2.VideoCapture(vid)
for i, s in enumerate(sh):
    t = (s["bas"] + s["son"]) / 2
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, im = cap.read()
    im = cv2.resize(im, (384, 216)) if ok else np.zeros((216, 384, 3), np.uint8)
    ad = os.path.basename(s.get("dosya", "")).split(".")[0] or s.get("fonk") or s.get("sablon") or s.get("stil", "")
    cv2.rectangle(im, (0, 0), (384, 26), (0, 0, 0), -1)
    cv2.putText(im, f"{i} {t:.0f}s {ad}", (6, 19), 0, 0.55, (0, 255, 255), 1, cv2.LINE_AA)
    ims.append(im)
while len(ims) % 10:
    ims.append(np.zeros_like(ims[0]))
cv2.imwrite(os.path.join(out, "kontrol.jpg"), np.vstack([np.hstack(ims[i:i + 10]) for i in range(0, len(ims), 10)]),
            [cv2.IMWRITE_JPEG_QUALITY, 80])

rap.append("SONUÇ: " + ("SORUN YOK" if not hata else "HATA: " + "; ".join(hata)))
open(os.path.join(out, "kontrol.txt"), "w", encoding="utf-8").write("\n".join(rap) + "\n")
print("\n".join(rap))
sys.exit(1 if hata else 0)
