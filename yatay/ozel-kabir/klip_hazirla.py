"""Flow kliplerini kurguya hazırlar: klip/f*.mp4 -> klip-30/f*.mp4 (24 kare birebir 30'da oynar, 1,25 kat hızlı) + klip-ses/f*.wav (aynı hız)."""
import os, subprocess
import cv2, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs("klip-30", exist_ok=True); os.makedirs("klip-ses", exist_ok=True)
E = ["-an", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-x264-params", "bframes=0:ipratio=1.0:mbtree=0"]
BAS = {1: 24}  # f1: ilk kare 0,8 sn durur (kapakla aynı kadraj), sonra toprak dökülür


def kareler(n):
    cap, F = cv2.VideoCapture(f"klip/f{n}.mp4"), []
    while True:
        ok, f = cap.read()
        if not ok:
            return F
        F.append(f)


def yakinlas(f, z):
    h, w = f.shape[:2]
    return cv2.warpAffine(f, np.float32([[z, 0, (1 - z) * w / 2], [0, z, (1 - z) * h / 2]]), (w, h), flags=cv2.INTER_LANCZOS4)


def ekran_karart(f, a):
    """f3: kararan ekrandaki yüz yansımasını siler (ekranın içi, parmaklara değmeden)"""
    m = np.zeros(f.shape[:2], np.float32)
    cv2.fillConvexPoly(m, np.int32([[418, 134], [548, 122], [706, 480], [562, 536]]), 1)
    m = cv2.GaussianBlur(m, (0, 0), 7)[:, :, None] * a
    return (f * (1 - m) + np.minimum(f, np.array([20, 17, 15])) * m).astype(np.uint8)


for n in (1, 2, 3, 4):
    F = kareler(n); h, w = F[0].shape[:2]
    if n == 1:  # kamera geri çekilince kenarda çıkan çerçeve kadraj dışında kalır
        F = [F[0]] * BAS[1] + [yakinlas(f, 1 + .28 * min(i / 70, 1)) for i, f in enumerate(F)]
    if n == 3:
        kara = next(i for i, f in enumerate(F) if f[200:400, 480:600].mean() < 60)
        F = [ekran_karart(f, min(1, (i - kara + 1) / 2)) if i >= kara else f for i, f in enumerate(F)]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", *E, f"klip-30/f{n}.mp4"], stdin=subprocess.PIPE)
    for f in F:
        p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait() == 0
    sz = "atempo=1.25" + (",lowpass=f=1500" if n == 4 else "") + f",adelay={round(BAS.get(n, 0) / 30 * 1000)}:all=1"  # f4: 2,5 kHz'lik sabit çınlama kesilir
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"klip/f{n}.mp4", "-vn", "-af", sz, "-ac", "1", "-ar", "44100", f"klip-ses/f{n}.wav"], check=True)
    print(n, len(F), "kare")
