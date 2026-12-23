"""Abone çağrısını ("Peygamber Efendimiz'in hayatını … edelim.") sondan alıp girişteki "Cevap için"den önceye taşır. Bir kez çalışır (ses.mp3 + ses.json yerinde değişir)."""
import json, os, subprocess
import numpy as np
K = os.path.dirname(os.path.abspath(__file__)); SR = 44100
d = json.load(open(f"{K}/ses.json")); W = d["words"]
i = next(n for n, w in enumerate(W) if w["text"] == "Cevap"); a = next(n for n, w in enumerate(W) if w["text"] == "hayatını" and n > 600) - 2; b = next(n for n, w in enumerate(W) if w["text"] == "edelim.") + 1
assert i < a, "zaten taşınmış"
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{K}/ses.mp3", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, "<i2"); orta = lambda n: (W[n - 1]["end"] + W[n]["start"]) / 2
sinir = [0, orta(i), orta(a), orta(b), len(x) / SR]  # giriş | gövde | abone | son
par = [(sinir[0], sinir[1], W[:i]), (sinir[2], sinir[3], W[a:b]), (sinir[1], sinir[2], W[i:a]), (sinir[3], sinir[4], W[b:])]
out, yeni, t = [], [], 0.0
for n, (s, e, ww) in enumerate(par):
    y = x[int(s * SR):int(e * SR)].astype(np.float32); f = 220
    if n: y[:f] *= np.linspace(0, 1, f); out.append(np.zeros(int(.3 * SR), np.float32)); t += int(.3 * SR) / SR
    if n < 3: y[-f:] *= np.linspace(1, 0, f)
    yeni += [dict(w, start=round(w["start"] - s + t, 3), end=round(w["end"] - s + t, 3)) for w in ww]
    out.append(y); t += len(y) / SR
assert len(yeni) == len(W) and all(p["end"] <= q["start"] + .02 for p, q in zip(yeni, yeni[1:]))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "192k", f"{K}/ses.mp3"], input=np.concatenate(out).astype("<i2").tobytes(), check=True)
d["words"] = yeni; json.dump(d, open(f"{K}/ses.json", "w"), ensure_ascii=False)
print("yeni süre", round(t, 2))
