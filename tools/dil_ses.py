#!/usr/bin/env python3
"""YouTube 'Diller > Ses' için dublaj parçası: çeviri sesini Türkçe parçaların başına oturtur + aynı fon/efekt.
Kullanım: python3 tools/dil_ses.py shorts/<ad> <dil> <video.mp4>  (önce tts/<ad>-<dil>.json ile ses üretilmiş olmalı)
Çıktı: shorts/<ad>/dil-<dil>/<ad>.<dil>.mp3, süresi videoyla aynı."""
import glob, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dikey
kl, dil, vid = sys.argv[1:4]
ad = os.path.basename(os.path.normpath(kl)); dk = os.path.join(kl, f"dil-{dil}")
sn = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True, check=True).stdout)
plan = json.load(open(os.path.join(kl, "sahneler.json"), encoding="utf-8"))
_, pbas = dikey.zamanla(kl, plan); sure = sn(vid)
mp = sorted(glob.glob(os.path.join(dk, "ses_parca", "*.mp3")))
assert len(mp) == len(pbas), (len(mp), len(pbas))
hizlar, ws = [], []
for i, f in enumerate(mp):
    yer = (pbas[i + 1] if i + 1 < len(pbas) else sure) - pbas[i] - 0.15
    d = sn(f); hiz = max(1.0, d / yer); hizlar.append(hiz)
    ws.append({"start": pbas[i], "end": pbas[i] + d / hiz})  # fon bu aralıkta kısılır
    print(f"{i:2d} ses {d:5.2f} yer {yer:5.2f} hız {hiz:.2f}")
    assert hiz <= 1.25, f"parça {i} sığmıyor: metni kısalt"
fon = os.path.join(dk, "fon.wav"); dikey.fon_yap(plan, pbas, sure, fon, ws)
gir, fl = ["-i", fon], []
for i, f in enumerate(mp):
    hiz = hizlar[i]
    gir += ["-i", f]
    fl.append(f"[{i+1}:a]aresample=44100,atempo={hiz:.4f},adelay={int(pbas[i]*1000)}:all=1[p{i}]")
fl.append("".join(f"[p{i}]" for i in range(len(mp))) + f"[0:a]amix=inputs={len(mp)+1}:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,apad[a]")
out = os.path.join(dk, f"{ad}.{dil}.mp3")
subprocess.run(["ffmpeg", "-v", "error", "-y", *gir, "-filter_complex", ";".join(fl), "-map", "[a]", "-ac", "2", "-ar", "48000", "-b:a", "192k", "-t", f"{sure:.3f}", out], check=True)
os.remove(fon); assert abs(sn(out) - sure) < 0.1; print("tamam", out, sn(out))
