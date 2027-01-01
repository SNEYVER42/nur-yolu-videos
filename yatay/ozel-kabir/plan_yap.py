"""plan.json + ses_kurgu.mp3 + fon.mp3 üretir. Kullanım: python3 yatay/ozel-kabir/plan_yap.py
shortcut: yalnız ilk 46 sn (açılış onayı için); onaydan sonra P listesi videonun sonuna kadar uzatılır."""
import json, os, subprocess, wave
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, sosfilt

K = os.path.dirname(os.path.abspath(__file__)); os.chdir(K)
SR, ON, BIT = 44100, 1.84, 45.9  # ON: sessiz açılış; f1 (4,00 sn) tam "atıldı."da biter
W = [dict(w) for w in json.load(open("ses.json"))["words"] if w["start"] < BIT]
SURE = round(BIT + ON, 2); N = int(SURE * SR)


def zaman(soz):
    k = soz.split()
    for i in range(len(W)):
        if [w["text"] for w in W[i:i + len(k)]] == k:
            return W[i]["start"]
    raise SystemExit("bulunamadı: " + soz)


n_ = 0


def g(ad, **p):
    global n_
    n_ += 1
    return {"tip": "kod", "fonk": "gor", "p": {"dosya": f"gorsel/gemini/{ad}.jpg", "kb": [1.0, 1.05] if n_ % 2 else [1.05, 1.0], **p}}


def f(n):
    return {"tip": "klip", "dosya": f"klip-30/f{n}.mp4"}


t5 = zaman("Kabirde ilk")
P = [("Son", f(1), "kes"), ("Yakınları geri", f(2), "kes"), ("Efendimiz haber", g("k03", toz=True), "kes"), ("uzaklaşan o", g("kapak-b", toz=True), "kes"),
     ("Sonra iki", g("k04", toz=True, kb=[1.0, 1.05]), "kes"),
     ("Kabirde ilk", {"tip": "kod", "fonk": "sorular", "p": {"dosya": "gorsel/gemini/k04.jpg", "uc": zaman("Üç") - t5, "dort": zaman("Ama hadiste") - t5 + .9}}, "kes"),
     ("Kerem gerçek", g("k07", yazi="Temsilî karakter"), "karar"), ("Ama sabahı", g("k08"), "kes"), ("İşe geç", g("k09"), "kes"),
     ("Telefonunda", g("k10", rozet=[1385, 170, 62, "17", zaman("on yedi") - zaman("Telefonunda")]), "kes"),
     ("Annesi", f(3), "kes"), ("Bir borcu", g("k12"), "kes"), ("Ezan", g("k13"), "kes"), ("Akşam olmadı.", f(4), "kes")]
bas = [0.0] + [round(zaman(s) + ON, 3) for s, _, _ in P[1:]] + [SURE]
assert bas == sorted(bas)
sahneler = [{"bas": a, "son": b, "gecis": gc, **s} for (_, s, gc), a, b in zip(P, bas, bas[1:])]

for w in W:
    w["start"] = round(w["start"] + ON, 3); w["end"] = round(w["end"] + ON, 3)
json.dump({"words": W}, open("ses_kurgu.json", "w"), ensure_ascii=False)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", str(BIT - .05), "-i", "ses.mp3", "-af", f"adelay={int(ON * 1000)}:all=1", "-b:a", "192k", "ses_kurgu.mp3"], check=True)


def oku(yol):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", yol, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, "<i2").astype(np.float32) / 32768


tt = np.arange(N) / SR
pad = sum(a * np.sin(2 * np.pi * h * tt + .25 * np.sin(2 * np.pi * .06 * tt + h)) * (.72 + .28 * np.sin(2 * np.pi * .04 * tt + h))
          for h, a in ((110, .4), (164.81, .35), (220, .25), (261.63, .14), (329.63, .07)))
pad = sosfilt(butter(2, 800, "lp", fs=SR, output="sos"), pad); pad /= np.abs(pad).max()
ker, son = zaman("Kerem gerçek") + ON, zaman("Akşam olmadı.") + ON
fon = pad * .028 * np.clip((tt - ker) / 2.5, 0, 1) * np.clip((son + .2 - tt) / 1.2, 0, 1)  # müzik yalnız Kerem'in gününde; "Akşam olmadı"da kesilir


def ekle(t0, x, kat):
    x = x * kat / (np.abs(x).max() + 1e-9); i = int(t0 * SR); m = min(len(x), N - i)
    fon[i:i + m] += x[:m]


for n, s, kat in ((1, 0, .30), (2, 1, .30), (3, 10, .16), (4, 13, .24)):
    x = oku(f"klip-ses/f{n}.wav")
    if n in (1, 2):  # toprak ve adım sesi tek tek tıkırtı: sıkıştırılmazsa duyulmuyor
        x = np.tanh(x / np.percentile(np.abs(x[np.abs(x) > 0]), 98) * .6)
    if n == 1:  # duran ilk karede ses boşluğu kalmasın: klibin kendi ortam sesi başa da yayılır
        b = int(.8 * SR); o = x[b:2 * b][::-1].copy(); x[:b] = o * np.linspace(0, .7, b)
    if s:
        x = x[:int((bas[s + 1] - bas[s]) * SR)].copy()
        x[-4000:] *= np.linspace(1, 0, 4000)
    ekle(bas[s], x, kat)
adim_ = oku("klip-ses/f2.wav")  # adımlar boş yolda uzaklaşarak sürer
for i, kat in enumerate((.17, .09, .045)):
    ekle(bas[2] + i * 1.45, sosfilt(butter(2, 2600 - 700 * i, "lp", fs=SR, output="sos"), adim_)[int(.9 * SR):int(2.35 * SR)], kat)
d4 = sahneler[5]["bas"] + sahneler[5]["p"]["dort"]
ekle(d4, oku("../../ses-kutuphanesi/vurgu_gizem.mp3")[:int(2.2 * SR)] * np.linspace(1, 0, int(2.2 * SR)), .12)
e = np.arange(int(.5 * SR)) / SR
bip = (np.sin(2 * np.pi * 880 * e) + .5 * np.sin(2 * np.pi * 1318.5 * e)) * np.exp(-e * 9) * np.clip(e * 200, 0, 1)
for i in range(3):
    ekle(bas[9] + .25 + i * .42, bip, .05)


def duzey(x, sn=.05):
    m = int(sn * SR); c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64) ** 2])); o = np.sqrt(np.maximum(c[m:] - c[:-m], 0) / m)
    return 20 * np.log10(np.pad(o, (m // 2, len(x) - len(o) - m // 2), "edge") + 1e-6)


# anlatım baskın: konuşma varken fon + efekt en az 20 dB altında (3. bölümdeki kural)
ses = np.zeros(N); x = oku("ses_kurgu.mp3"); ses[:min(N, len(x))] = x[:N]; adim = SR // 100
sv = maximum_filter1d(duzey(ses)[::adim], 45); kon = sv > -40
kaz = np.where(kon, np.minimum(0, (sv - 20) - maximum_filter1d(duzey(fon)[::adim], 9)), 0)
kaz = uniform_filter1d(np.minimum(kaz, uniform_filter1d(kaz, 25)), 13)
fon *= np.interp(np.arange(N), np.arange(len(kaz)) * adim, 10 ** (kaz / 20))
fark = (sv - duzey(fon)[::adim])[kon]
print("konuşma-fon farkı dB: en az", round(float(np.percentile(fark, .5)), 1), "medyan", round(float(np.median(fark)), 1))
with wave.open("/tmp/fon.wav", "wb") as h:
    h.setnchannels(1); h.setsampwidth(2); h.setframerate(SR); h.writeframes((np.clip(fon, -1, 1) * 32767).astype("<i2").tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/fon.wav", "-b:a", "160k", "fon.mp3"], check=True)
json.dump({"ad": "kabir_acilis", "ses": "ses_kurgu.mp3", "kelimeler": "ses_kurgu.json", "fon": "fon.mp3", "fon_db": 5, "ses_db": 11.5, "doygunluk": 1.1, "olcek": 4 / 3, "kamera": 2,
           "altyazi": {"acik": False}, "sure": SURE, "sahneler": sahneler}, open("plan.json", "w"), ensure_ascii=False, indent=1)
for s in sahneler:
    print(f"{s['bas']:6.2f} {s['son'] - s['bas']:5.2f}", s.get("dosya") or s["p"].get("dosya", s["fonk"]))
