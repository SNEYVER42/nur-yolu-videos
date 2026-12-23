"""Miraç özel plan.json + fon.mp3 üretir. Sahne sınırları seslendirmedeki kelime başlarına bağlanır.
Kullanım: python3 yatay/ozel-mirac/plan_yap.py"""
import json, os, re, subprocess, wave
import numpy as np
from scipy.signal import butter, sosfilt

K = os.path.dirname(os.path.abspath(__file__))
W = [w for w in json.load(open(os.path.join(K, "ses.json")))["words"] if w.get("type", "word") == "word"]
SURE = 406.7


def nrm(s):
    return re.sub(r"[^\wçğıöşüâîû]", "", s.lower().replace("'", "").replace("’", ""))


NW = [nrm(w["text"]) for w in W]
_pos = 0


def bul(cumle, ilerlet=True):
    global _pos
    toks = [nrm(x) for x in cumle.split()]
    for i in range(_pos, len(NW) - len(toks) + 1):
        if NW[i:i + len(toks)] == toks:
            if ilerlet:
                _pos = i + len(toks)
            return W[i]["start"]
    raise SystemExit(f"bulunamadı: {cumle}")


_n = 0


def _kb():
    """çok hafif hareket: zoom farkı 0,05, kaydırma 0,04; yön sahneden sahneye değişir"""
    global _n
    _n += 1
    z = [1.0, 1.05] if _n % 2 else [1.05, 1.0]
    f = [((.48, .5), (.52, .5)), ((.52, .5), (.48, .5)), ((.5, .52), (.5, .48)), ((.5, .48), (.5, .52))][_n % 4]
    return z, list(f[0]), list(f[1])


def g(n):
    z, a, b = _kb()
    return {"tip": "gorsel", "dosya": f"gorsel/gemini/m{n:02d}.png", "kb": z, "f0": a, "f1": b}


def k(n):
    return {"tip": "klip", "dosya": f"klip-30/k{n}.mp4", "ofset": 0}


def kart(**p):
    return {"tip": "kod", "fonk": "kart", "p": p}


def alinti(n, capa, satirlar, kaynak, ust=False):
    z, a, b = _kb()
    return {"tip": "kod", "fonk": "alinti", "_capa": capa,
            "p": {"dosya": f"gorsel/gemini/m{n:02d}.png", "kb": [*z, a, b], "satirlar": satirlar, "kaynak": kaynak, "ust": ust}}


def kod(fonk, **p):
    return {"tip": "kod", "fonk": fonk, "p": p}


def ayet(ar, meal, kaynak, **ek):
    return {"tip": "kod", "fonk": "ayet_kart", "p": {"arapca": ar, "meal": meal, "kaynak": kaynak, **ek}}


P = [
    ("O sabah", k("01"), "kes"),
    ("Kimi alayla", g(1), "kes"),
    ("Kimi hayretle", g(2), "kes"),
    ("Peygamber Efendimiz, bir gecede", kod("gece_haritasi", varis=3.6, yazi=2.2), None),
    ("Kervanların yaklaşık", g(3), None),
    ("Kureyş inanmadı", g(40), None),
    ("Madem gittin", kart(baslik="“Bize orayı anlat.”", alt="Kureyş", boyut=130, seed=3), None),
    ("Şimdi herkes", g(4), None),
    ("O gece gerçekten", g(48), "kes"),
    ("Peygamber Efendimiz kimlerle", g(49), "kes"),
    ("Ve o geceden", g(50), "kes"),
    ("Peygamber Efendimiz'in hayatını", kod("bolumler"), "karar"),
    ("Nur Yolu'na", kart(baslik="Nur Yolu", alt="abone olun, birlikte devam edelim", seed=17), None),
    ("Cevap için", k("02"), "karar"),
    ("Mekke yıllarının", k("03"), "karar"),
    ("Yirmi beş", g(5), "kes"),
    ("Onu Mekke'de", g(6), None),
    ("Kaynaklarda en", kart(ust="NUR YOLU · MİRAÇ ÖZEL", baslik="Miraç Gecesi", alt="hicretten yaklaşık bir yıl önce", seed=7), "karar"),
    ("Mekke'de kapılar", g(7), "karar"),
    ("İşte o günlerde", alinti(8, "başka bir", ["Başka bir kapı açıldı."], ""), None),
    ("Kur'an-ı Kerim bu", kart(baslik="İsrâ Sûresi", arapca="سُورَةُ الْإِسْرَاءِ", alt="ilk ayet", seed=9), "karar"),
    ("Bir gece, kendisine", kod("ayet_gece", dosya="gorsel/gemini/m09.png",
        arapca=["سُبْحَانَ الَّذِي أَسْرَىٰ بِعَبْدِهِ لَيْلًا مِنَ الْمَسْجِدِ الْحَرَامِ إِلَى الْمَسْجِدِ الْأَقْصَى", "الَّذِي بَارَكْنَا حَوْلَهُ لِنُرِيَهُ مِنْ آيَاتِنَا"],
        meal=[["Bir gece, kendisine bazı âyetlerimizi gösterelim diye", "Bir gece, kendisine"], ["kulunu Mescid-i Harâm'dan", "kulunu Mescid-i"],
              ["çevresini mübarek kıldığımız Mescid-i Aksâ'ya götüren", "çevresini mübarek"], ["Allah eksikliklerden münezzehtir.", "Allah eksikliklerden"]],
        kaynak="İsrâ Sûresi, 1 · Kur'an Yolu Meali"), None),
    ("O, gerçekten", ayet("إِنَّهُ هُوَ السَّمِيعُ الْبَصِيرُ", "O, gerçekten her şeyi işitmekte ve görmektedir.", "İsrâ Sûresi, 1 · Kur'an Yolu Meali"), None),
    ("Buhârî ve Müslim'deki", g(10), "karar"),
    ("Peygamber Efendimiz, Burak", k("04"), None),
    ("gözün görebildiği", g(11), None),
    ("Kudüs'e vardılar", k("05"), "karar"),
    ("iki rekât", g(12), None),
    ("Sabah olunca", g(13), None),
    ("Müslim'deki bir", alinti(14, "o gece peygamberlere", ["O gece peygamberlere imam oldu."], "Müslim, Îmân 278"), None),
    ("Sonra önüne", g(15), None),
    ("Sütü seçti", alinti(41, "yaratılışa uygun", ["“Yaratılışa uygun olanı seçtin.”"], "Müslim, Îmân 259"), "kes"),
    ("Yolculuğun ilk", {"tip": "kod", "fonk": "sozluk", "p": {"arapca": "إِسْرَاء", "kelime": "İsrâ", "anlam": "gece yürüyüşü"}}, "karar"),
    ("Şimdi asıl", g(16), None),
    ("uyanıkken, ruh", k("06"), None),
    ("Göğün ilk", kod("kapi_soru", satir=[["Kim o?", "Kim o", "Cebrâil", "Cebrâil, dedi"], ["Yanındaki kim?", "Yanındaki kim", "Muhammed (s.a.v.)", "Muhammed"],
                                          ["Davet gönderildi mi?", "Ona davet", "Evet", "Evet"]]), "karar"),
    ("Ve kapı", k("07"), "kes"),
    ("Her kapıda", g(17), None),
    ("Birinci gökte", kod("yedi_gok", kat=[["Hz. Âdem", "Birinci gökte", "Âdem"], ["Hz. Îsâ ile Hz. Yahyâ", "İkincisinde", "Îsâ ile"], ["Hz. Yûsuf", "Üçüncüsünde", "Yûsuf"],
        ["Hz. İdrîs", "Dördüncüsünde", "İdrîs"], ["Hz. Hârûn", "Beşincisinde", "Hârûn"], ["Hz. Mûsâ", "Altıncısında", "Mûsâ"], ["Hz. İbrâhim", "yedincisinde", "İbrâhim"]]), None),
    ("Mekke'de kavminin", g(19), "karar"),
    ("göklerde peygamberler", g(18), None),
    ("Yedinci gökte", kod("isimli", dosya="gorsel/gemini/m20.png", arapca="الْبَيْتُ الْمَعْمُورُ", baslik="Beytü'l-Ma'mûr", alt="her gün yetmiş bin meleğin girdiği ibadet evi", an="Her gün yetmiş"), None),
    ("Onun da ötesinde", kart(baslik="Sidretü'l-Müntehâ", arapca="سِدْرَةُ الْمُنْتَهَى", boyut=130, alt="Necm Sûresi, 14", alt2="yaratılmışların bilgisinin son bulduğu yer", an2=3.1, seed=13), "karar"),
    ("Hadiste, onun", k("08"), None),
    ("Peki, Peygamber", kart(baslik="Rabbini gördü mü?", alt="sahabeden Ebû Zer'in sorusu", boyut=130, seed=19), "karar"),
    ("Bunu ona", g(21), "karar"),
    ("Bir nur", alinti(22, "Bir nur", ["“Bir nur. O'nu nasıl görebilirim?”"], "Müslim, Îmân 291"), None),
    ("O gece bir", g(23), "karar"),
    ("Dönüşte Hz.", kart(baslik="“Rabbin neyi farz kıldı?”", alt="Hz. Mûsâ", alt2="“Elli vakit namaz.”", an2="Elli vakit namaz.", boyut=120, seed=29), None),
    ("Hz. Mûsâ insanları", g(24), None),
    ("Rabbine dön", alinti(25, "Rabbine dön", ["“Rabbine dön ve hafifletmesini iste.”"], "Buhârî, Salât 1"), None),
    ("Sayı azaldı", kod("kandil_sayac", adim=[["azaldı", 40], ["azaldı. Böylece", 30], ["Böylece gidip", 20], ["ta ki", 10], ["beş vakit kalana", 5]]), None),
    ("Ve o söz", alinti(26, "Onlar beştir", ["“Onlar beştir ve onlar ellidir.", "Benim katımda söz değişmez.”"], "Buhârî, Salât 1"), None),
    ("Sayısı beş", kart(baslik="Beş vakit", alt="sevabı elli", seed=29), "karar"),
    ("Hz. Mûsâ bir", g(43), None),
    ("Ama Peygamber", kart(baslik="“Artık Rabbimden utandım.”", alt="Buhârî, Salât 1", boyut=115, seed=29), None),
    ("Beş vakit namaz", alinti(27, "işte o", ["Beş vakit namaz, o gece farz kılındı."], ""), "karar"),
    ("Ve sabah", k("02r"), "karar"),
    ("Bekleyen kalabalık", k("09"), None),
    ("Bize mescidi", g(28), None),
    ("Kureyş, onun", g(29), None),
    ("Müslim'deki hadiste", g(44), None),
    ("Sonra olanı", alinti(30, "Kureyş beni", ["“Kureyş beni yalanlayınca", "Hicr'de ayağa kalktım…”"], "Müslim, Îmân 278"), None),
    ("Allah bana", alinti(31, "Allah bana", ["“…Allah bana Beytülmakdis'i gösterdi.", "Ona bakarak özelliklerini", "onlara anlatmaya başladım.”"], "Müslim, Îmân 278"), None),
    ("Mescidi görmüş", g(32), None),
    ("Ama inanmak", g(45), "kes"),
    ("Bazıları koşup", g(33), None),
    ("Arkadaşın bir", g(34), None),
    ("Siyer kaynaklarında", g(46), "kes"),
    ("O söylediyse", kart(baslik="“O söylediyse, doğrudur.”", alt="Hz. Ebû Bekir", boyut=120, seed=37), "kes"),
    ("Çünkü o", g(47), "karar"),
    ("Bu yüzden", kart(baslik="es-Sıddîk", arapca="الصِّدِّيقُ", alt="tereddütsüz doğrulayan", seed=37), None),
    ("O geceyi", alinti(35, "Görmeden inandı", ["Hz. Ebû Bekir, görmeden inandı."], ""), "karar"),
    ("Miraç'ın tam", kart(baslik="Receb ayı, 27. gece", arapca="رَجَب", alt="tam günü hakkında farklı rivayetler vardır", boyut=125, seed=23), "karar"),
    ("Birçok ülkede", g(36), None),
    ("Ama hediyesi", kod("vakitler"), None),
    ("Günde beş", k("10"), "karar"),
    ("milyonlarca insan", g(37), "kes"),
    ("En zor", g(51), "karar"),
    ("ona bir kapı", g(52), None),
    ("O geceden", alinti(38, "en büyük", ["O geceden kalan en büyük hediye:", "beş vakit namaz"], ""), None),
    ("Siz bu", g(39), "karar"),
    ("Miraç Kandiliniz", kart(ust="NUR YOLU", baslik="Miraç Kandiliniz", alt="mübarek olsun", boyut=140, seed=7), "karar"),
]

sahneler, T = [], {}
for i, (cap, s, gec) in enumerate(P):
    bas = round(max(bul(cap) - {"Ve kapı": 1.05}.get(cap, 0.15), 0), 2)  # kapı, cümleden önceki sessizlikte açılmaya başlar
    sonra = _pos; _pos -= len(cap.split())  # sahne içi çapalar sahnenin ilk kelimesinden aranır
    T[cap] = bas
    s = dict(s, bas=bas, altyazi=False)
    if gec:
        s["gecis"] = gec
    if s.get("fonk") == "alinti":
        s["p"]["an"] = round(bul(s.pop("_capa"), False) - bas - 0.1, 2)
    an = lambda x: round(bul(x, False) - bas - 0.1, 2)
    p = s.get("p", {})
    if s.get("fonk") == "ayet_gece":
        p["meal"] = [[m, max(an(x), 0.6)] if i else [m, 0.6] for i, (m, x) in enumerate(p["meal"])]
    if s.get("fonk") == "kapi_soru":
        p["satir"] = [[a, an(b), c_, an(e)] for a, b, c_, e in p["satir"]]
    if s.get("fonk") == "yedi_gok":
        p["kat"] = [[a, an(b) if j else 0.1, an(e)] for j, (a, b, e) in enumerate(p["kat"])]
    if s.get("fonk") == "kandil_sayac":
        p["adim"] = [[round(x + 0.45, 2), n_] for x, n_ in ((0.35, 40), (an("azaldı. Böylece"), 30), (an("Böylece gidip"), 20), (an("ta ki"), 10), (an("beş vakit kalana"), 5))]
    if s.get("fonk") == "isimli":
        p["an"] = an(p["an"])
    if isinstance(p.get("an2"), str):
        p["an2"] = an(p["an2"])
    _pos = sonra
    sahneler.append(s)
for a, b in zip(sahneler, sahneler[1:]):
    a["son"] = b["bas"]
sahneler[-1]["son"] = SURE

# denetim: süre, tekrar, yasaklı görsel, klip uzunluğu
kull = []
for s, (cap, *_x) in zip(sahneler, P):
    d = s["son"] - s["bas"]
    f = s.get("dosya") or s.get("p", {}).get("dosya")
    if f:
        assert os.path.exists(os.path.join(K, f)), f
        kull.append(f)
    if s["tip"] == "klip":
        kd = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", os.path.join(K, f)], capture_output=True, text=True).stdout.strip().strip(","))
        assert d + 0.3 <= kd + 0.12, (cap, d, kd)  # +0,3: geçiş sırasında son karede donmasın
    assert d > 1.7, (cap, d)
    if d > 10.5:
        print("uzun:", cap, round(d, 1))
assert len(kull) == len(set(kull)), [x for x in kull if kull.count(x) > 1]
no = {int(x[-6:-4]) for x in kull if "gemini" in x}
print("kullanılmayan:", sorted(set(range(1, 53)) - {42} - no))

# ---- fon + efekt, 44.1 kHz mono. Ayet/hadis kartlarında müzik yok.
SR = 44100
N = int(SURE * SR) + SR
tt = np.arange(N) / SR
KUT = os.path.join(K, "..", "..", "ses-kutuphanesi")
pad = np.zeros(N)  # Mi minör (B1 Re, B2 La)
for f, a in ((82.41, .45), (123.47, .4), (164.81, .3), (196.0, .18), (246.94, .13), (329.63, .07)):
    pad += a * np.sin(2 * np.pi * f * tt + 0.25 * np.sin(2 * np.pi * 0.06 * tt + f)) * (0.72 + 0.28 * np.sin(2 * np.pi * 0.04 * tt + f))
pad = sosfilt(butter(2, 800, "lp", fs=SR, output="sos"), pad)
pad /= np.abs(pad).max() + 1e-9
PENCERE = [("O sabah", "Bir gece, kendisine"), ("Buhârî ve Müslim'deki", "Yolculuğun ilk"), ("Şimdi asıl", "Göğün ilk"), ("Ve kapı", "Bir nur"),
           ("O gece bir", "Sayısı beş"), ("Hz. Mûsâ bir", "Sonra olanı"), ("Mescidi görmüş", "O söylediyse"), ("Çünkü o", "Miraç'ın tam"), ("Ama hediyesi", None)]
env = np.zeros(N)
for a, b in PENCERE:
    a_, b_ = T[a], T[b] if b else SURE - 1
    env = np.maximum(env, np.clip((tt - a_) / 3, 0, 1) * np.clip((b_ + 1 - tt) / 3, 0, 1))
fon = pad * 0.05 * env


def sfx(ad):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(KUT, ad + ".mp3"), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<i2").astype(np.float32) / 32768
    return x / (np.abs(x).max() + 1e-9)


HEDEF = fon


def ekle(t0, sig):
    i = int(max(t0, 0) * SR); n = min(len(sig), N - i)
    HEDEF[i:i + n] += sig[:n]


SEV = {"vurgu": -17, "olay": -18, "hafif": -20}  # dB; konuşma ≈ -12
yazi = np.zeros(N)  # efekt.mp3: konuşma altında kısılmaz


def seviye(x, db):
    """en yüksek 50 ms'lik RMS verilen dB'ye gelir"""
    n = int(.05 * SR); e = np.sqrt(np.convolve(x.astype(np.float64) ** 2, np.ones(n) / n, "same")[::200]).max()
    return x * 10 ** (db / 20) / (e + 1e-9)


def koy(ad, t0, sev="hafif", fade=0.4):
    x = seviye(sfx(ad), SEV[sev])
    n = int(fade * SR); x[-n:] *= np.linspace(1, 0, n)
    ekle(t0, x)


def ambiyans(ad, a, b, gen):
    a, b = T[a], T[b] if b else SURE - 2
    x = sfx(ad); f = int(1.0 * SR)
    # döngü ek yerinde tık olmasın: 1 sn çapraz geçişle uzat
    y = x.copy()
    while len(y) < (b - a) * SR:
        r = np.linspace(0, 1, f)
        y = np.concatenate([y[:-f], y[-f:] * (1 - r) + x[:f] * r, x[f:]])
    y = y[:int((b - a) * SR)] * gen
    f = min(int(2.5 * SR), len(y) // 2); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    ekle(a, y)


R, G, Q = "col_ruzgari", "gece_col", "kalabalik"
ambiyans(Q, "O sabah", "Peygamber Efendimiz, bir gecede", 0.05)
ambiyans(R, "Peygamber Efendimiz, bir gecede", "Kureyş inanmadı", 0.045)
ambiyans(Q, "Kureyş inanmadı", "O gece gerçekten", 0.04)
ambiyans(G, "Cevap için", "Kur'an-ı Kerim bu", 0.05)
ambiyans(G, "Buhârî ve Müslim'deki", "Peygamber Efendimiz, Burak", 0.05)
ambiyans(R, "Peygamber Efendimiz, Burak", "Kudüs'e vardılar", 0.06)
ambiyans(G, "Kudüs'e vardılar", "Yolculuğun ilk", 0.045)
ambiyans(G, "Mekke'de kavminin", "göklerde peygamberler", 0.04)
ambiyans(R, "Bunu ona", "Bir nur", 0.03)
ambiyans(R, "Hz. Mûsâ insanları", "Rabbine dön", 0.035)
ambiyans(R, "Beş vakit namaz", "Bekleyen kalabalık", 0.035)
ambiyans(Q, "Bekleyen kalabalık", "Sonra olanı", 0.045)
ambiyans(Q, "Mescidi görmüş", "Siyer kaynaklarında", 0.04)
ambiyans(G, "O geceyi", "Miraç'ın tam", 0.04)
ambiyans(G, "Siz bu", None, 0.035)

HEDEF = yazi
koy("vurgu_gizem", T["Madem gittin"])
koy("deve_suru", T["Kervanların yaklaşık"])
koy("vurgu_gizem", T["O gece gerçekten"])
koy("vurgu_huzun", T["Yirmi beş"])
koy("vurgu_yukselen_darbe", T["Kaynaklarda en"] - 2.6, "olay")
koy("vurgu_ilahi_isik", T["Buhârî ve Müslim'deki"] + 1.5)
koy("vurgu_ilahi_isik", T["Kudüs'e vardılar"])
koy("vurgu_ilahi_isik", T["Şimdi asıl"] + 1.0, "olay")
koy("vurgu_ilahi_isik", T["Ve kapı"] + 0.1, "vurgu")
koy("vurgu_huzun", T["Mekke'de kavminin"])
koy("vurgu_ilahi_isik", T["Yedinci gökte"] + 1.0)
koy("vurgu_ilahi_isik", T["Hadiste, onun"])
koy("vurgu_gizem", T["Peki, Peygamber"])
koy("mesale", T["O gece bir"])
koy("vurgu_darbe_uzun", T["Sayısı beş"], "olay")
koy("vurgu_ilahi_isik", T["Allah bana"], "olay")
koy("vurgu_gizem", T["Bekleyen kalabalık"])
koy("vurgu_darbe_uzun", T["O söylediyse"] + 2.2, "olay")
koy("vurgu_huzun", T["En zor"])
koy("vurgu_ilahi_isik", T["ona bir kapı"], "olay")

# ekrana yazı gelirken hafif efekt: kodla üretilen yumuşak çan ve kâğıt hışırtısı. Âyetlerde ve "Onlar beştir"de efekt yok.
AN = {cap: s.get("p", {}) for (cap, *_x), s in zip(P, sahneler)}


def can(t0, f=659.25, sev=-19):
    f *= 2  # bir oktav ince: konuşmanın arasından seçilsin
    n = int(2.2 * SR); t_ = np.arange(n) / SR
    x = sum(g_ * np.sin(2 * np.pi * f * k_ * t_) * np.exp(-t_ * z_) for k_, g_, z_ in ((1, 1, 2.2), (2, .14, 4), (3.01, .03, 6), (.5, .4, 1.8)))
    ekle(t0, seviye(x, sev) * np.clip(t_ / 0.06, 0, 1) * np.clip((2.2 - t_) / 0.4, 0, 1))


def hisirti(t0, sev=-20):
    n = int(0.7 * SR); x = sosfilt(butter(2, [1800, 7000], "bp", fs=SR, output="sos"), np.random.default_rng(int(t0 * 10)).normal(size=n))
    ekle(t0 - 0.15, seviye(x, sev) * np.sin(np.pi * np.linspace(0, 1, n)) ** 2)


for cap, dt in (("Peygamber Efendimiz'in hayatını", 0.3), ("Peygamber Efendimiz'in hayatını", 1.5), ("Dönüşte Hz.", 0.2), ("Dönüşte Hz.", AN["Dönüşte Hz."]["an2"]),
                ("Yolculuğun ilk", 0.3), ("Sonra olanı", AN["Sonra olanı"]["an"]), ("Miraç'ın tam", 0.3), ("Kaynaklarda en", 0.2)):
    hisirti(T[cap] + dt)
for cap in ("Nur Yolu'na", "Kur'an-ı Kerim bu", "Yolculuğun ilk", "Onun da ötesinde", "Bu yüzden", "Miraç'ın tam", "Miraç Kandiliniz"):
    can(T[cap] + 0.3)
for cap in ("Sütü seçti", "Rabbine dön", "O geceyi"):
    can(T[cap] + AN[cap]["an"])
for cap in ("İşte o günlerde", "Müslim'deki bir", "Bir nur", "Beş vakit namaz", "O geceden"):
    koy("vurgu_ilahi_isik", T[cap] + AN[cap]["an"], "olay")
koy("vurgu_huzun", T["Ama Peygamber"] + 0.2)
for _s, a, _c, b in AN["Göğün ilk"]["satir"]:
    hisirti(T["Göğün ilk"] + a); can(T["Göğün ilk"] + b, 493.88, -21)
for (_a, _n, x), f in zip(AN["Birinci gökte"]["kat"], (329.63, 392.0, 440.0, 493.88, 587.33, 659.25, 783.99)):
    can(T["Birinci gökte"] + x, f)  # her katta bir perde yükselir
for x, _k in AN["Sayı azaldı"]["adim"]:
    hisirti(T["Sayı azaldı"] + x)
_d = T["Günde beş"] - T["Ama hediyesi"]
for v_ in (0.0, 0.34, 0.58, 0.78, 0.95):
    can(T["Ama hediyesi"] + 0.15 + v_ * (_d - 0.95), 587.33, -20)

# üç sessizlik anı: gök kapısı, "Onlar beştir", "O söylediyse, doğrudur"
for a, b in (("Evet.", "Ve kapı"), ("bildirildi.", "Onlar beştir"), ("geçti.", "O söylediyse")):
    _pos = 0
    b_ = bul(b, False)
    a_ = max(w["end"] for w in W if w["text"] == a and w["end"] < b_)
    sus = 1 - np.clip((tt - a_) / 0.25, 0, 1) * np.clip((b_ + 0.1 - tt) / 0.25, 0, 1)
    fon *= sus; yazi *= sus


def duzey(x, sn=0.05):
    """kayan RMS (dB)"""
    n = int(sn * SR)
    c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64) ** 2]))
    o = np.sqrt(np.maximum(c[n:] - c[:-n], 0) / n)
    return 20 * np.log10(np.pad(o, (n // 2, len(x) - len(o) - n // 2), "edge") + 1e-6)


# anlatım her zaman baskın: konuşma varken fon + efekt en az 18 dB altında; konuşma arasında efekt duyulur
from scipy.ndimage import maximum_filter1d, uniform_filter1d
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(K, "ses.mp3"), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
ses = np.zeros(N); x = np.frombuffer(raw, "<i2") / 32768; ses[:min(N, len(x))] = x[:N]
adim = SR // 100
sv = maximum_filter1d(duzey(ses)[::adim], 45)  # ±0,22 sn
konusma = sv > -40
for iz, alt in ((fon, 18),):
    kaz = np.where(konusma, np.minimum(0, (sv - alt) - maximum_filter1d(duzey(iz)[::adim], 9)), 0)
    kaz = uniform_filter1d(np.minimum(kaz, uniform_filter1d(kaz, 25)), 13)
    iz *= np.interp(np.arange(N), np.arange(len(kaz)) * adim, 10 ** (kaz / 20))
fark = (sv - duzey(fon)[::adim])[konusma]
print("konuşma-fon farkı dB: en az", round(float(np.percentile(fark, 0.5)), 1), "medyan", round(float(np.median(fark)), 1))
yazi *= 10 ** (-13 / 20)  # kullanıcı seçimi: "Efekt 1 Az"
for ad, iz in (("fon", fon), ("efekt", yazi)):
    wav = os.path.join(K, ad + ".wav")
    with wave.open(wav, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((np.clip(iz, -1, 1) * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "160k", os.path.join(K, ad + ".mp3")], check=True)
    os.remove(wav)
json.dump({"ad": "nur_yolu_mirac", "ses": "ses.mp3", "kelimeler": "ses.json", "fon": "fon.mp3", "efekt": "efekt.mp3", "fon_db": 5, "ses_db": 11.5, "olcek": 4 / 3, "kamera": 2,
           "altyazi": {"acik": False}, "sure": SURE, "sahneler": sahneler}, open(os.path.join(K, "plan.json"), "w"), ensure_ascii=False, indent=1)
print(len(sahneler), "sahne;", len(no), "görsel;", sum(s["tip"] == "klip" for s in sahneler), "klip")
