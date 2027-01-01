"""plan.json + ses_kurgu.mp3 + fon.mp3 üretir. Kullanım: python3 yatay/ozel-kabir/plan_yap.py
Sahne zamanları sahneler.json'dan (numaralar yapım planındaki sahne numaraları), yazıların çıkışı seslendirmedeki kelimelerden."""
import json, os, re, subprocess, wave
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, sosfilt

K = os.path.dirname(os.path.abspath(__file__)); os.chdir(K)
SR, ON, SON = 44100, 1.84, 8.0  # ON: sessiz açılış; f1 (4,00 sn) tam "atıldı."da biter. SON: bitiş ekranı payı
W = json.load(open("ses.json"))["words"]
Z = {s["no"]: (s["bas"], s["bas"] + s["sure"]) for s in json.load(open("sahneler.json"))}
SURE = round(Z[96][1] + ON + SON, 2); N = int(SURE * SR)
KREM, AMBER, GRI = "#F2EAD3", "#F0A93A", "#8C949C"
DERIN = {"k20", "k28", "k44", "k47", "k52", "k59", "k64", "k94"}


def sade(x):
    return re.sub(r"[^\w]", "", x.lower())


def z(no, soz):
    """`soz`ün söylendiği an, sahne başına göre (sn)"""
    a = Z[no][0]; k = [sade(x) for x in soz.split()]
    for i in range(len(W)):
        if W[i]["start"] >= a - .02 and [sade(w["text"]) for w in W[i:i + len(k)]] == k:
            return round(W[i]["start"] - a, 3)
    raise SystemExit(f"{no}: bulunamadı: {soz}")


n_ = 0


def kb_():
    global n_
    n_ += 1
    return [1.0, 1.05] if n_ % 2 else [1.05, 1.0]


def g(ad, **p):
    if ad in DERIN:
        p["derin"] = True
    return {"tip": "kod", "fonk": "gor", "p": {"ad": ad, "kb": p.pop("kb", None) or kb_(), **p}}


def f(n):
    return {"tip": "klip", "dosya": f"klip-30/f{n}.mp4"}


def kart(ad, satir, kaynak=None, kaynak_an=.6, aralik=1.5, orta=500, sol=None, **p):
    """satir: [(metin, çıkış sn, boyut, renk, geri çekilme sn ya da None)]; alt alta ortalanır"""
    satir = [(*s, *(66, KREM, None)[len(s) - 2:]) for s in satir]
    y = orta - sum(s[2] * aralik for s in satir) / 2; L = []
    for m, an, b, r, son in satir:
        y += b * aralik
        L.append({"m": m, "an": round(an, 3), "b": b, "r": r, "y": round(y - b * (aralik - 1) / 2 - b * .14), **({"son": round(son, 3)} if son is not None else {}), **({"sol": sol} if sol else {})})
    return {"tip": "kod", "fonk": "kart", "p": {"ad": ad, "kb": p.pop("kb", [1.02, 1.06]), "satir": L, **({"kaynak": kaynak, "kaynak_an": round(kaynak_an, 3)} if kaynak else {}), **p}}


def soru(no, sira, metin, cevap, capa, ad, aydin):
    """Önce kısa görüntü (ad), soru neredeyse siyah ekranda; cevapla birlikte arkada aydın bir görüntü açılır"""
    c = Z[no + 1][0] - Z[no][0] + z(no + 1, cevap[0])
    return kart(ad, [(f"{sira}. SORU", .05, 44, AMBER), (metin, z(no, capa), 104 if len(metin) < 20 else 84, KREM, c), (cevap[1], c, 84, KREM)], koyular=[[0, .42], [z(no, capa) - .55, .9], [c - .3, .66]], zemin=[[aydin, c]], aralik=1.75, orta=540)


TIK, YAS = "“", "”"
S = {
    1: (f(1), "kes"), 2: (f(2), "kes"), 3: (g("k03", toz=True), "kes"), "3b": (g("kapak-b", toz=True), "yumusak"), 4: (g("k04", toz=True, kb=[1.0, 1.05]), "kes"),
    5: ({"tip": "kod", "fonk": "sorular", "p": {"ad": "k04", "uc": z(5, "Üç"), "dort": Z[6][0] - Z[5][0] + .9}}, "kes"),
    7: (g("k07", yazi="Temsilî karakter"), "karar"), 8: (g("k08"), "kes"), 9: (g("k09"), "kes"), 10: (g("k10y", rozet=[1385, 170, 62, "17", z(10, "on yedi")]), "kes"),
    11: (f(3), "kes"), 12: (g("k12"), "kes"), 13: (g("k13"), "kes"), 14: (f(4), "kes"),
    15: (g("k15"), "karar"), 16: (f(9), "kes"),
    17: (g("k17", isik=[960, 560, 330, "#FF9A3C", .5, "alev"], kaynak="Ahmed bin Hanbel, 18534", kaynak_an=1.0), "karar"), 18: (g("k18", sis=[.35, 760]), "erit"), 19: (g("k19"), "kes"), 20: (g("k20", toz=True), "kes"), 21: (f(5), "kes"), 22: (g("k22"), "erit"),
    23: (f(10), "karar"),
    24: (kart("k23", [("Ölünün ardından üç şey gider", z(24, "Ölünün"), 62), ("ailesi", z(24, "ailesi, malı"), 84, KREM, z(24, "Ailesi ve")), ("malı", z(24, "malı ve ameli. İkisi"), 84, KREM, z(24, "Ailesi ve") + .5), ("ameli", z(24, "ameli. İkisi"), 84),
                     ("Biri onunla kalır: ameli", z(24, "biri onunla"), 62, AMBER)], "Buhârî, Rikāk 42 · Müslim, Zühd 5", 1.0, koyu=.7,
              zemin=[["k25", z(24, "ailesi, malı")], ["k26", z(24, "malı ve ameli. İkisi")], ["k27", z(24, "ameli. İkisi") + .5]]), "erit"),
    25: (g("k25"), "karar"), 26: (g("k26"), "kes"), 27: (g("k27", toz=True), "kes"), 28: (g("k28"), "kes"), 29: (g("k29", toz=True), "kes"),
    30: ({"tip": "kod", "fonk": "cizelge", "p": {"ad": "k29", "kb": [1.02, 1.06], "dirilis": z(30, "Diriltilecekleri"), "engel": z(30, "önlerinde"), "berzah": z(30, "berzah"), "kaynak": "Mü'minûn Sûresi, 99-100"}}, "erit"),
    31: (g("k31", toz=True), "karar"), 32: (g("k32"), "kes"),
    33: (kart("k32", [("“Kabir, ahiret", z(33, "Kabir"), 84), ("duraklarının ilkidir.", z(33, "duraklarının"), 84), ("Kişi ondan kurtulursa", z(33, "Kişi"), 62), ("sonrası daha kolaydır.”", z(33, "sonrası"), 62)], "Tirmizî, Zühd 5", 1.0), "erit"),
    34: (g("k34"), "karar"),
    35: (kart("k03", [("“Kul kabrine konulup", z(35, "Kul"), 64), ("yakınları dönüp gittiğinde", z(35, "yakınları"), 64), ("onların ayak seslerini işitir.", z(35, "onların"), 76, AMBER), ("O sırada yanına iki melek gelir", z(35, "O sırada"), 64), ("ve onu oturturlar.”", z(35, "ve onu"), 64)],
                     "Buhârî, Cenâiz 67 · Müslim, Cennet 70", 1.2, koyu=.7, zemin=[["k04", z(35, "O sırada")]]), "erit"),
    36: (f(6), "karar"),
    37: (soru(37, 1, "Rabbin kim?", ("Rabbim", "“Rabbim Allah'tır.”"), "Rabbin", "k36", "k18"), "erit"), 39: (soru(39, 2, "Dinin ne?", ("Dinim", "“Dinim İslam'dır.”"), "Dinin", "k34", "k85"), "erit"),
    41: (soru(41, 3, "Size gönderilen bu zat kimdir?", ("O", "“O, Allah'ın elçisidir.”"), "Size", "k22", "k77"), "erit"),
    43: (kart("k36", [("1   Rabbin kim?", .05, 66), ("2   Dinin ne?", .35, 66), ("3   Size gönderilen bu zat kimdir?", .65, 66)], koyu=.9, aralik=1.9, orta=540, sol=430, kapan=z(43, "Bitmez")), "erit"),
    44: (g("k44"), "karar"),
    45: (kart("k44", [("BUNU NEREDEN", .05, 124, AMBER), ("BİLİYORSUN?", z(45, "biliyorsun"), 124, AMBER)], koyu=.9, aralik=1.3, orta=540), "kes"),
    46: (g("k46", isik=[640, 330, 900, "#FFB45A", .13, "alev"], alt=[["“Allah'ın kitabını okudum.", z(46, "Allah'ın")], ["Ona inandım ve onu doğruladım.”", z(46, "Ona")]], kaynak="Ebû Dâvûd, Sünnet 27 · Ahmed bin Hanbel, 18534"), "karar"),
    47: (g("k47"), "karar"), 48: (f(11), "kes"), "48b": (g("k44", kaynak="Buhârî, Cenâiz 67", kaynak_an=.2), "karar"),
    49: (kart("k47", [("“Bilmiyorum.", z(49, "Bilmiyorum"), 120, GRI), ("İnsanların söylediğini", z(49, "İnsanların"), 66, GRI), ("ben de söylüyordum.”", z(49, "ben de"), 66, GRI)], "Buhârî, Cenâiz 67", 3.2, koyu=.88), "erit"),
    50: (f(12), "kes"), 51: (g("k51"), "kes"), 52: (g("k52", kaynak="Ebû Dâvûd, Sünnet 27"), "karar"),
    53: (kart("k54", [("“Kulum doğru söyledi.”", .05, 104, AMBER)], koyu=.72, orta=540), "erit"), 54: (f(13), "erit"), 55: (f(7), "erit"), 56: (g("k56"), "kes"),
    57: (kart("k56", [("Allah, iman edenleri", z(57, "Allah"), 62), ("hem dünya hayatında hem de ahirette", z(57, "hem dünya"), 62), ("sabit bir sözle sağlamlaştırır.", z(57, "sabit"), 62, AMBER)], "İbrâhim Sûresi, 27 · Diyanet meali", 1.0, orta=690,
              arapca={"m": "يُثَبِّتُ اللَّهُ الَّذِينَ آمَنُوا بِالْقَوْلِ الثَّابِتِ فِي الْحَيَاةِ الدُّنْيَا وَفِي الْآخِرَةِ", "y": 330, "an": .15}), "erit"),
    58: (g("k58", isik=[795, 860, 420, "#FFB45A", .42, "alev"]), "erit"), 59: (g("k59", sis=[.3, 470], kaynak="Ahmed bin Hanbel, 18534", kaynak_an=1.0), "erit"), 60: (g("k60", toz=True), "kes"),
    61: (kart("k60", [("“Ben senin", .05, 108, AMBER), ("salih amelinim.”", z(61, "salih"), 108, AMBER)], koyu=.74, aralik=1.3, orta=540), "erit"), 62: (g("k62"), "erit"), 63: (g("k63"), "kes"), 64: (g("k64"), "karar"),
    65: (kart("k64", [], koyu=.5), "erit"),
    "65b": (kart("k64", [("“Ben senin kötü amelinim.”", .1, 92, KREM)], "Ahmed bin Hanbel, 18534", .5, koyu=.74, orta=540, kb=[1.06, 1.08]), "erit"),
    66: (g("k66", isik=[960, 520, 560, "#FFF0C8", .22, "nefes"]), "karar"), 67: (kart("k66", [("“Kabir azabından", .05, 92), ("Allah'a sığının.”", z(67, "Allah'a"), 92, AMBER)], "Ebû Dâvûd, Sünnet 27", .3, koyu=.86, aralik=1.35), "erit"),
    68: ({"tip": "kod", "fonk": "ikili", "p": {"sol": "k96", "sag": "k81", "aksam": z(68, "her akşam"), "yazi_an": z(68, "kişiye"), "yazi": "Kıyamette gideceği yer gösterilir.", "kaynak": "Buhârî, Cenâiz 89 · Müslim, Cennet 65"}}, "karar"),
    69: (g("k69", sis=[.25, 560]), "karar"), 70: (g("k70", isik=[940, 590, 560, "#FFF0C8", .22, "nefes"], kaynak="Buhârî, Vudû 55", kaynak_an=1.0), "kes"),
    71: (kart("k70", [("“Büyük bir şey yüzünden", z(71, "Büyük"), 66, KREM, Z[72][0] - Z[71][0] + z(72, "Evet")), ("azap görmüyorlar.”", z(71, "azap"), 66, KREM, Z[72][0] - Z[71][0] + z(72, "Evet")), ("“EVET, ASLINDA BÜYÜKTÜR.”", Z[72][0] - Z[71][0] + z(72, "Evet"), 92, AMBER)],
                     "Buhârî, Vudû 55", .6, koyu=.86), "erit"),
    73: (f(14), "karar"), 74: (f(15), "kes"), 75: (g("k75", toz=True), "kes"), 76: (g("k76y"), "kes"), 77: (g("k77", isik=[1310, 850, 480, "#FFF0C8", .22, "nefes"]), "karar"), 78: (f(8), "kes"),
    79: (kart("k80", [("“Bunlar kurumadıkça,", z(79, "Bunlar"), 72), ("azaplarının hafifletilmesi", z(79, "azaplarının"), 72), ("umulur.”", z(79, "umulur"), 72, AMBER)], "Buhârî, Vudû 55", .5), "erit"), 80: (g("k80", sis=[.25, 620]), "erit"),
    81: (g("k81", isik=[1280, 680, 230, "#FFC46A", .4, "nefes"]), "karar"),
    82: (kart("k81", [("“İnsan ölünce ameli kesilir.", z(82, "İnsan"), 60), ("Üç şey bundan ayrıdır:", z(82, "Üç şey"), 60), ("devam eden sadaka,", z(82, "devam"), 78, AMBER), ("faydalanılan ilim", z(82, "faydalanılan"), 78, AMBER), ("ve kendisine dua eden hayırlı evlat.”", z(82, "ve kendisine"), 78, AMBER)], "Müslim, Vasiyyet 14", 1.0, koyu=.72, zemin=[["k62", z(82, "devam")], ["k58", z(82, "faydalanılan")], ["k87", z(82, "ve kendisine")]]), "erit"),
    83: (g("k83", isik=[960, 560, 560, "#FFF0C8", .22, "nefes"]), "karar"),
    84: (kart("k83", [("“Kardeşiniz için", z(84, "Kardeşiniz"), 66), ("bağışlanma dileyin.", z(84, "bağışlanma"), 66), ("Allah'tan ona sebat isteyin.", z(84, "Allah'tan"), 66), ("Çünkü o şu anda sorguya çekiliyor.”", z(84, "Çünkü"), 66, AMBER)], "Ebû Dâvûd, Cenâiz 69", 1.0, koyu=.78, zemin=[["k34", z(84, "Çünkü")]]), "erit"),
    85: (g("k85", toz=True), "karar"),
    86: (kart("k85", [("Allah'ım!", z(86, "Allah'ım"), 84, AMBER), ("Cehennem azabından, kabir azabından,", z(86, "Cehennem"), 62), ("hayatın ve ölümün fitnesinden,", z(86, "hayatın"), 62), ("Mesih Deccâl'in fitnesinden", z(86, "Mesih"), 62), ("sana sığınırım.", z(86, "sana"), 84, AMBER)], "Müslim, Mesâcid 128", 1.0, koyu=.72, zemin=[["k94", z(86, "hayatın")], ["k22", z(86, "Mesih")], ["k18", z(86, "sana")]]), "erit"),
    87: (g("k87", toz=True), "erit"), 88: (g("k88"), "karar"), 89: (g("k89"), "karar"), 90: (f(16), "kes"), 91: (g("k91"), "kes"), 92: (g("k92"), "kes"), 93: (g("k93"), "kes"), 94: (g("k94", toz=True), "erit"),
    95: (kart("k90", [("Bugün ertelediğin", z(95, "Bugün"), 92, AMBER), ("hangi işi yapacaksın?", z(95, "hangi"), 92, AMBER), ("Yorumlara yaz.", z(95, "Yorumlara"), 62)], koyu=.8, orta=520), "erit"),
    96: (kart("k96", [("En doğrusunu Allah (c.c.) bilir.", .1, 72, KREM), ("Nur Yolu'na abone olun, birlikte devam edelim.", 4.3, 46, KREM)], koyu=.42, orta=250), "erit"),
}
ARA = {"3b": (3, "uzaklaşan"), "65b": (65, "Ben senin"), "48b": (48, "Ona")}  # sahne içinden ayrılan ek sahneler: (sahne no, başladığı söz)
no = list(S); bas = [0.0 if n == 1 else round((Z[ARA[n][0]][0] + z(*ARA[n]) if n in ARA else Z[n][0]) + ON, 3) for n in no] + [SURE]
assert bas == sorted(bas)
B = dict(zip(no, bas)); BITIS = dict(zip(no, bas[1:]))
sahneler = [{"no": n, "bas": B[n], "son": BITIS[n], "gecis": S[n][1], **S[n][0]} for n in no]
for s in sahneler:  # her yazı, sahnesi bitmeden çıkmış olmalı
    for x in s.get("p", {}).get("satir", []) or []:
        assert x["an"] < s["son"] - s["bas"] - .5, (s["no"], x)

for w in W:
    w["start"] = round(w["start"] + ON, 3); w["end"] = round(w["end"] + ON, 3)
json.dump({"words": W}, open("ses_kurgu.json", "w"), ensure_ascii=False)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "ses.mp3", "-af", f"adelay={int(ON * 1000)}:all=1", "-b:a", "192k", "ses_kurgu.mp3"], check=True)


def oku(yol):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", yol, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, "<i2").astype(np.float32) / 32768


MUZ_KAT, MUZ_PAY = .06, 1


# müzik (CC0, Andrewkn; muzik-adaylari.json 4 ve 5): "ferah" günlük hayat, ferahlık ve kapanışta, "derin" ağır bölümlerde. Sorularda, âyet ve hadis kartlarında yok
MUZ = {}
for ad in ("ferah", "derin"):
    x = oku(f"../../ses-kutuphanesi/muzik_{ad}.mp3"); x = x[int(20 * SR):]  # sessiz giriş atlanır
    MUZ[ad] = x / np.sqrt(np.mean(x ** 2)); YER = {"ferah": 0, "derin": 0}
muzik, fon = np.zeros(N), np.zeros(N)
for ad, a, b, kat in (("ferah", 7, 14, 1), ("derin", 15, 17, .8), ("derin", 20, 23, .9), ("derin", 25, 30, .9), ("derin", 31, 33, .8), ("derin", 50, 53, .8), ("ferah", 54, 57, 1.1), ("ferah", 58, 61, 1), ("ferah", 62, 64, 1),
                      ("derin", 69, 71, .7), ("derin", 73, 79, .8), ("derin", 80, 82, .9), ("ferah", 87, 88, .9), ("ferah", 89, None, 1.1)):
    i, j = int(B[a] * SR), int(((B[b] + .6) if b else SURE - .2) * SR); m = j - i; x = MUZ[ad]; k = YER[ad]
    if k + m > len(x):
        k = 0
    y = x[k:k + m] * kat * np.clip(np.arange(m) / SR / 1.5, 0, 1) * np.clip((m - np.arange(m)) / SR / (1.4 if b else 4.5), 0, 1); YER[ad] = k + m
    muzik[i:j] += y * MUZ_KAT


def ekle(t0, x, kat):
    x = x * kat / (np.abs(x).max() + 1e-9); i = int(t0 * SR); m = min(len(x), N - i)
    fon[i:i + m] += x[:m]


def sonum(x, a=.02, b=.4):
    x = x.copy(); a, b = int(a * SR), min(int(b * SR), len(x) // 2)
    x[:a] *= np.linspace(0, 1, a); x[-b:] *= np.linspace(1, 0, b)
    return x


def klip(n, s, kat, en=None):
    x = oku(f"klip-ses/f{n}.wav")
    if n in (1, 2):  # toprak ve adım sesi tek tek tıkırtı: sıkıştırılmazsa duyulmuyor
        x = np.tanh(x / np.percentile(np.abs(x[np.abs(x) > 0]), 98) * .6)
    if n == 1:  # duran ilk karede ses boşluğu kalmasın: klibin kendi ortam sesi başa da yayılır
        b = int(.8 * SR); x[:b] = x[b:2 * b][::-1] * np.linspace(0, .7, b)
    ekle(B[s], sonum(x[:int((BITIS[s] - B[s]) * SR)], b=.1), kat)


def kut(ad, t0, kat, en=None):
    x = oku(f"../../ses-kutuphanesi/{ad}.mp3")
    ekle(t0, sonum(x[:int(en * SR)] if en else x), kat)


def ortam(ad, a, b, kat, bogik=None):
    """a sahnesinin başından b sahnesinin sonuna kadar kesintisiz ortam sesi"""
    x = oku(f"../../ses-kutuphanesi/{ad}.mp3"); m = int((BITIS[b] - B[a]) * SR); g_ = int(1.0 * SR); y = x.copy()
    while len(y) < m:
        r = np.linspace(0, 1, g_); y = np.concatenate([y[:-g_], y[-g_:] * (1 - r) + x[:g_] * r, x[g_:]])
    y = sonum(y[:m], .5, .5)
    ekle(B[a], sosfilt(butter(2, bogik, "lp", fs=SR, output="sos"), y) if bogik else y, kat)


for n, s, kat in ((1, 1, .30), (2, 2, .30), (3, 11, .16), (4, 14, .24), (5, 21, .22), (6, 36, .03), (7, 55, .10), (8, 78, .16),
                  (9, 16, .07), (10, 23, .12), (11, 48, .05), (12, 50, .12), (14, 73, .12), (15, 74, .12)):
    klip(n, s, kat)
adim_ = oku("klip-ses/f2.wav")[int(.9 * SR):int(2.35 * SR)]
adim_ = sonum(np.tanh(adim_ / np.percentile(np.abs(adim_), 98) * .6), b=.1)
for i, kat in enumerate((.17, .09, .045)):  # boş yolda uzaklaşan adımlar
    ekle(B[3] + i * 1.45, sosfilt(butter(2, 2600 - 700 * i, "lp", fs=SR, output="sos"), adim_), kat)
for i, kat in enumerate((.26, .2, .14, .09, .05)):  # 35: aynı adımlar geri döner, uzaklaşır; 36'da kesilmiş olur
    ekle(B[35] + 2.2 + i * 1.5, sosfilt(butter(2, 2600 - 420 * i, "lp", fs=SR, output="sos"), adim_), kat)
for a, b, kat in ((17, 19, .05), (27, 29, .05), (31, 32, .06), (66, 66, .05), (69, 70, .05), (77, 77, .05), (80, 80, .05), (83, 83, .05)):
    ortam("col_ruzgari", a, b, kat)
for a, b, kat in ((34, 34, .05), (62, 62, .05), (81, 81, .05)):
    ortam("gece_col", a, b, kat)
ortam("gece_col", 37, 43, .08, 420)  # sorular: müzik yok, yalnız çok hafif boğuk ortam
ortam("sehir_uzak", 7, 13, .05); ortam("sehir_uzak", 25, 26, .05); ortam("sehir_uzak", 91, 91, .03)
ortam("sabah_kuslari", 89, 89, .09); ortam("sabah_kuslari", 94, 96, .042)
kut("kagit_zarf", B[12] + .3, .14); kut("kagit_zarf", B[92] + .2, .12, 1.2); kut("ahsap_kapi", B[28] + .1, .16); kut("telefon_calma", B[91] + .1, .07)
d4 = B[5] + S[5][0]["p"]["dort"]
kut("vurgu_gizem", d4, .12, 2.2); kut("vurgu_gizem", B[44] + .3, .12, 2.4); kut("vurgu_ilahi_isik", B[52] + .6, .08, 3.6)
e = np.arange(int(.5 * SR)) / SR
bip = (np.sin(2 * np.pi * 880 * e) + .5 * np.sin(2 * np.pi * 1318.5 * e)) * np.exp(-e * 9) * np.clip(e * 200, 0, 1)
for i in range(3):
    ekle(B[10] + .25 + i * .42, bip, .05)
tik = np.random.default_rng(3).normal(size=int(.09 * SR)) * np.exp(-np.arange(int(.09 * SR)) / SR * 60)  # ekran görüntüsü: iki kısa tık
for i in (0, .11):
    ekle(B[76] + z(76, "ekran") - ON + i, sosfilt(butter(2, [900, 5000], "bp", fs=SR, output="sos"), tik), .10)


def duzey(x, sn=.05):
    m = int(sn * SR); c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64) ** 2])); o = np.sqrt(np.maximum(c[m:] - c[:-m], 0) / m)
    return 20 * np.log10(np.pad(o, (m // 2, len(x) - len(o) - m // 2), "edge") + 1e-6)


# anlatım baskın: konuşma varken fon + efekt belirgin altında
ses = np.zeros(N); x = oku("ses_kurgu.mp3"); ses[:min(N, len(x))] = x[:N]; adim = SR // 100
sv = maximum_filter1d(duzey(ses)[::adim], 45); kon = sv > -40


def kis(x, pay):
    """x'i konuşma sürerken sesin en az `pay` dB altına indirir"""
    k = np.where(kon, np.minimum(0, (sv - pay) - maximum_filter1d(duzey(x)[::adim], 9)), 0)
    k = uniform_filter1d(np.minimum(k, uniform_filter1d(k, 25)), 13)
    return x * np.interp(np.arange(N), np.arange(len(k)) * adim, 10 ** (k / 20))


fon = kis(fon, 20) + kis(muzik, MUZ_PAY)  # MUZ_PAY: bitmiş karışımda konuşmanın ~15 dB altı (yan zincir ayrıca indirir)
fark = (sv - duzey(fon)[::adim])[kon]
print("konuşma-fon farkı dB: en az", round(float(np.percentile(fark, .5)), 1), "medyan", round(float(np.median(fark)), 1))
with wave.open("/tmp/fon.wav", "wb") as h:
    h.setnchannels(1); h.setsampwidth(2); h.setframerate(SR); h.writeframes((np.clip(fon, -1, 1) * 32767).astype("<i2").tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/fon.wav", "-b:a", "160k", "fon.mp3"], check=True)
json.dump({"ad": "nur_yolu_kabir", "ses": "ses_kurgu.mp3", "kelimeler": "ses_kurgu.json", "fon": "fon.mp3", "fon_db": 5, "ses_db": 11.5, "doygunluk": 1.1, "olcek": 4 / 3, "kamera": 2,
           "altyazi": {"acik": False}, "sure": SURE, "sahneler": sahneler}, open("plan.json", "w"), ensure_ascii=False, indent=1)
kod = [s for s in sahneler if s["tip"] == "kod"]
print(len(sahneler), "sahne;", sum(s["tip"] == "klip" for s in sahneler), "klip; süre", SURE)
