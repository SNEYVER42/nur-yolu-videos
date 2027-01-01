"""Flow kliplerini kurguya hazırlar: klip/f*.mp4 -> klip-30/f*.mp4 (24 kare birebir 30'da oynar, 1,25 kat hızlı) + klip-ses/f*.wav (aynı hız)."""
import os, shutil, subprocess
import cv2, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs("klip-30", exist_ok=True); os.makedirs("klip-ses", exist_ok=True)
E = ["-an", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-x264-params", "bframes=0:ipratio=1.0:mbtree=0"]
BAS = {1: 24}  # f1: ilk kare 0,8 sn durur (kapakla aynı kadraj), sonra toprak dökülür


def kareler(yol):
    cap, F = cv2.VideoCapture(yol), []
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


def esnet(n, son, sure):
    """f7, f8: klibin ilk `son` saniyesini `sure` saniyeye yayar (ara kare optik akışla), 30 kare/sn"""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"klip/f{n}.mp4", "-vf", f"trim=0:{son},setpts=(PTS-STARTPTS)*{sure / son:.4f},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=none",
                    *E, f"klip-30/f{n}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"klip/f{n}.mp4", "-vn", "-ac", "1", "-ar", "44100", f"klip-ses/f{n}.wav"], check=True)


def esitle(n):
    """Ara kareler yumuşak kalıp netlik titriyordu: her kare komşularının ortalama netliğine getirilir (tools/klip30.py yöntemi)"""
    F = kareler(f"klip-30/f{n}.mp4"); h, w = F[0].shape[:2]
    net = lambda f: cv2.Laplacian(cv2.cvtColor(f, 6), cv2.CV_32F).var()
    hedef = np.convolve(np.pad([net(f) for f in F], 7, "edge"), np.ones(15) / 15, "valid")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", *E, "/tmp/esit.mp4"], stdin=subprocess.PIPE)
    for f, hd in zip(F, hedef):
        b = cv2.GaussianBlur(f, (0, 0), 1.0); lo, hi = -1., 2.
        for _ in range(8):
            a = (lo + hi) / 2; g = cv2.addWeighted(f, 1 + a, b, -a, 0)
            lo, hi = (a, hi) if net(g) < hd else (lo, a)
        p.stdin.write(g.tobytes())
    p.stdin.close(); assert p.wait() == 0
    shutil.move("/tmp/esit.mp4", f"klip-30/f{n}.mp4")


esnet(7, 3.95, 3.95); esitle(7)
esnet(8, 3.25, 4.6)  # 3,3. sn'den sonra sol dalda parlama var
for n in (1, 2, 3, 4, 5, 6):
    F = kareler(f"klip/f{n}.mp4"); h, w = F[0].shape[:2]
    if n == 1:  # kamera geri çekilince kenarda çıkan çerçeve kadraj dışında kalır
        F = [F[0]] * BAS[1] + [yakinlas(f, 1 + .28 * min(i / 70, 1)) for i, f in enumerate(F)]
    if n == 3:
        kara = next(i for i, f in enumerate(F) if f[200:400, 480:600].mean() < 60)
        F = [ekran_karart(f, min(1, (i - kara + 1) / 2)) if i >= kara else f for i, f in enumerate(F)]
    if n == 6:  # Flow duvar dokusunu 32 karede bir sıçratıyordu: doku net görselden, yalnız ışık değişimi klipten alınır
        D = cv2.resize(cv2.imread("gorsel/gemini/k36.jpg"), (2560, 1440), interpolation=cv2.INTER_AREA).astype(np.float32); h, w = 1440, 2560
        yum = lambda f: cv2.GaussianBlur(cv2.resize(f, (320, 180), interpolation=cv2.INTER_AREA).astype(np.float32), (0, 0), 14) + 2
        ilk = np.mean([yum(f) for f in F[:6]], 0); kat = cv2.resize(np.mean([yum(f) for f in F[-20:]], 0) / ilk, (w, h), interpolation=cv2.INTER_CUBIC)
        u = np.clip((np.arange(165) - 15) / 120, 0, 1); u = u * u * (3 - 2 * u)
        r = np.random.default_rng(1).random((h, w, 1), np.float32)  # sabit serpme: koyu geçişte bant olmaz
        F = [np.clip(D * (1 + (kat - 1) * x) + r, 0, 255).astype(np.uint8) for x in u]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", *E, f"klip-30/f{n}.mp4"], stdin=subprocess.PIPE)
    for f in F:
        p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait() == 0
    sz = "atempo=1.25" + (",lowpass=f=1500" if n == 4 else "") + f",adelay={round(BAS.get(n, 0) / 30 * 1000)}:all=1"  # f4: 2,5 kHz'lik sabit çınlama kesilir
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"klip/f{n}.mp4", "-vn", "-af", sz, "-ac", "1", "-ar", "44100", f"klip-ses/f{n}.wav"], check=True)
    print(n, len(F), "kare")
