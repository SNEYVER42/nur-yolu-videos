#!/usr/bin/env python3
"""Var olan bölüm anlatımından Shorts sesi keser (yeni seslendirme yok, kredi harcamaz).
Kullanım: python3 tools/kes.py shorts/<ad>
Girdi: shorts/<ad>/kesim.json {"kaynak": "yatay/b01", "ara": 0.35, "kesimler": [[bas_sn, son_sn], ...], "parcalar": ["metin", ...]}
       kesim öğesi {"kaynak": "shorts/ek-b1", "metin": "cümle"} de olabilir: başka klasördeki sesten o cümle alınır, ses düzeyi ana kaynağa eşitlenir.
Çıktı: ses.mp3, ses.json (kaydırılmış kelime zamanları), parcalar.json (dikey.py'nin "tts" girdisi)."""
import json, os, subprocess, sys
import numpy as np

SR, PAY = 44100, 0.04  # kesimin iki yanında bırakılan sessizlik (kelime ucu kırpılmasın)
kl = sys.argv[1]
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
k = json.load(open(os.path.join(kl, "kesim.json"), encoding="utf-8"))


def oku(kaynak):
    kay = os.path.join(KOK, kaynak)
    ham = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(kay, "ses.mp3"), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(ham, "<i2").astype(np.float32)
    ws = [w for w in json.load(open(os.path.join(kay, "ses.json"), encoding="utf-8"))["words"] if w.get("type", "word") == "word"]
    d = np.concatenate([x[int(w["start"] * SR):int(w["end"] * SR)] for w in ws])
    return x, ws, float(np.sqrt((d ** 2).mean()))


KAY = {k["kaynak"]: oku(k["kaynak"])}
ses, kelime, t = [], [], float(k.get("bas", 0))  # "bas": anlatımdan önce görüntü + ortam sesi (sn)
if t:
    ses.append(np.zeros(int(t * SR), np.float32))
for n, ks in enumerate(k["kesimler"]):
    if isinstance(ks, dict):
        if ks["kaynak"] not in KAY:
            KAY[ks["kaynak"]] = oku(ks["kaynak"])
        x, ws, duz = KAY[ks["kaynak"]]
        m = ks["metin"].split(); tx = [w["text"] for w in ws]
        i = next(i for i in range(len(tx)) if tx[i:i + len(m)] == m)
        a, b, kz = ws[i]["start"], ws[i + len(m) - 1]["end"], KAY[k["kaynak"]][2] / duz
    else:
        (a, b), (x, ws, _), kz = ks, KAY[k["kaynak"]], 1.0
    a0, b0 = max(a - PAY, 0), b + PAY
    p = x[int(a0 * SR):int(b0 * SR)] * kz
    f = int(0.012 * SR); p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f)
    ses.append(p)
    kelime += [{**w, "start": round(w["start"] - a0 + t, 3), "end": round(w["end"] - a0 + t, 3)} for w in ws if a - .02 <= w["start"] and w["end"] <= b + .02]
    t += len(p) / SR
    if n < len(k["kesimler"]) - 1:
        g = int((k.get("ara", 0.35) - 2 * PAY) * SR); ses.append(np.zeros(g, np.float32)); t += g / SR
assert " ".join(w["text"] for w in kelime) == " ".join(k["parcalar"]), "parça metinleri kesilen kelimelerle aynı değil:\n" + " ".join(w["text"] for w in kelime)
# parçalar arası düzey farkı (alıntı sesi anlatıcıdan ~5 dB yüksek): 2 dB'den çok sapan parça ortancaya çekilir
y = np.concatenate(ses); i, kz = 0, np.ones(len(y), np.float32); ar = []
for m in k["parcalar"]:
    g = kelime[i:i + len(m.split())]; i += len(g); a, b = int(g[0]["start"] * SR), int(g[-1]["end"] * SR)
    ar.append((a, b, 20 * np.log10(np.sqrt((y[a:b] ** 2).mean()))))
ort = float(np.median([d for *_, d in ar]))
for n, (a, b, d) in enumerate(ar):
    son = ar[n + 1][0] if n + 1 < len(ar) else len(y)
    kz[a if n else 0:son] = 10 ** (np.clip(ort - d, -7, 4) / 20) if abs(d - ort) > 2 else 1.0
kr = int(0.03 * SR); c = np.cumsum(np.r_[np.full(kr, kz[0]), kz, np.full(kr, kz[-1])]); y = y * ((c[2 * kr:] - c[:-2 * kr]) / (2 * kr))[:len(y)]
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "192k", os.path.join(kl, "ses.mp3")],
               input=np.clip(y, -32767, 32767).astype("<i2").tobytes(), check=True)
json.dump({"words": kelime}, open(os.path.join(kl, "ses.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
json.dump({"parcalar": [{"metin": m} for m in k["parcalar"]]}, open(os.path.join(kl, "parcalar.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"ses {t:.2f} sn, {len(kelime)} kelime, {len(k['parcalar'])} parça")
