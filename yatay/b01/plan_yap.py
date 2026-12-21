"""B1 plan.json + fon.wav üretir. Sahne sınırları seslendirmedeki kelime başlarına bağlanır.
Kullanım: python3 yatay/b01/plan_yap.py  (yatay/b01/plan.json ve fon.wav yazar)"""
import json, os, re, wave
import numpy as np

K = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(K, "ses.json")))["words"]
W = [w for w in W if w.get("type", "word") == "word"]
SURE = 611.63


def nrm(s):
    return re.sub(r"[^\wçğıöşüâîû]", "", s.lower().replace("'", "").replace("’", ""))


NW = [nrm(w["text"]) for w in W]
_pos = 0


def bul(cumle):
    """cümle başını kelime akışında sırayla bul, başlangıç zamanını ver"""
    global _pos
    toks = [nrm(x) for x in cumle.split()]
    for i in range(_pos, len(NW) - len(toks) + 1):
        if NW[i:i + len(toks)] == toks:
            _pos = i + len(toks)
            return W[i]["start"]
    raise SystemExit(f"bulunamadı: {cumle}")


def g(n, z0=1.0, z1=1.12, f0=(.5, .5), f1=(.5, .5)):
    d = n if "/" in n else f"gorsel/gemini/{n}.png"
    # B1 geri bildirimi: yakınlaşma az ve yavaş, kaydırma küçük
    z0 = min(max(z0, 1.0), 1.12)
    dz = max(-0.06, min(0.06, z1 - z0))
    z1 = z0 + (dz if abs(dz) >= 0.03 else 0.04)
    f1 = tuple(a + max(-0.05, min(0.05, b - a)) for a, b in zip(f0, f1))
    return {"tip": "gorsel", "dosya": d, "kb": [z0, z1], "f0": list(f0), "f1": list(f1)}


def kod(fonk, **p):
    return {"tip": "kod", "fonk": fonk, "p": p}


def hz(stil, ofset=2):
    return {"tip": "hazir", "stil": stil, "ofset": ofset}


def pr(sablon, **p):
    return {"tip": "param", "sablon": sablon, "p": p}


def ayet(ar, meal, kaynak):
    return {"tip": "param", "sablon": "ayet", "p": {"arapca": ar, "meal": meal, "kaynak": kaynak}}


S10, S11, S09 = "gorsel/s10.jpg", "gorsel/s11.jpg", "gorsel/s09.jpg"
# (kelime çapası, sahne, geçiş)
P = [
    ("Bir ordu", g("g01", 1.0, 1.18, (.45, .6), (.55, .5)), "kes"),
    ("Önünde dev bir fil", g("g25", 1.12, 1.0), None),
    ("Arkasında büyük", g("g07", 1.0, 1.15, (.3, .5), (.6, .5)), None),
    ("Ama o orduyu", g("g38", 1.0, 1.2, (.5, .4), (.5, .55)), "karar"),
    ("Ve bütün bunlar", g("g10", 1.15, 1.0), None),
    ("Babasını hiç", g("g40", 1.0, 1.25), None),
    ("Bu bölümde", kod("kart", ust="NUR YOLU · 1. BÖLÜM", baslik="Doğmadan Önce", alt="Fil Yılı"), "karar"),
    ("çölde doğan", g("g12", 1.0, 1.2), None),
    ("bir dedenin", g("g18", 1.15, 1.0), None),
    ("ve filli bir", g(S10, 1.0, 1.12, (.4, .5), (.55, .5)), None),
    ("Ama bu hikâyeyi", g("g03", 1.2, 1.0), None),
    ("Altıncı yüzyıl", kod("kart", baslik="VI. Yüzyıl", alt="Arabistan", seed=3), "karar"),
    ("kabile bağları", g("g41", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("ve zaman zaman", g("g13", 1.1, 1.0), None),
    ("Kayalık dağlarla", g("g02", 1.0, 1.15), None),
    ("Şehir, hac ve", g("g09", 1.1, 1.0, (.4, .5), (.55, .55)), None),
    ("Kalbinde ise", g("g31", 1.3, 1.5, (.52, .55), (.52, .55)), None),
    ("Fakat zamanla", g("g11", 1.0, 1.15, (.35, .55), (.6, .5)), None),
    ("Tarihî rivayetlere", kod("sayi", a=0, b=360, etiket="PUT · tarihî rivayetlere göre"), "flas"),
    ("Peki, bu ev", g("g42", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), None),
    ("Ve bu ıssız", g("g43", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), None),
    ("Çok eski zamanlarda", g("g44", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), "karar"),
    ("O sırada burada", g("g45", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("Küçük İsmail", g("g46", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), None),
    ("Hacer önce Safa", g("g26", 1.0, 1.15, (.35, .5), (.6, .5)), None),
    ("Su bulmak umuduyla", kod("kart", baslik="Safa ↔ Merve", alt="yedi kez", seed=5), None),
    ("Bugün hac ve", g("g47", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), None),
    ("Hacer Merve'deyken", g("g48", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), None),
    ("Bebeğinin yanına", g("g49", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), "flas"),
    ("Bu su, Zemzem'di", kod("kart", baslik="Zemzem", arapca="زَمْزَم", seed=9), None),
    ("Peygamber Efendimiz yıllar", g("g50", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), None),
    ("Allah, İsmail'in", ayet("يَرْحَمُ اللَّهُ أُمَّ إِسْمَاعِيلَ", "“Allah, İsmail'in annesine rahmet etsin…”", "Buhârî, Enbiyâ 9"), "karar"),
    ("Suyun etrafına", g("g51", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), None),
    ("Çölün ortasında", g(S09, 1.12, 1.0), None),
    ("Yıllar sonra Hz. İbrahim", g("g52", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), "karar"),
    ("Kâbe'nin temellerini", g("g04", 1.15, 1.0), None),
    ("Baba ve oğul", g("g53", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("Ve çalışırken", g("g27", 1.0, 1.15), None),
    ("Ey Rabbimiz", ayet("رَبَّنَا تَقَبَّلْ مِنَّا إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ",
                         "Ey Rabbimiz! Bizden kabul buyur. Şüphesiz Sen hakkıyla işitensin, hakkıyla bilensin.",
                         "Bakara Sûresi, 127"), "karar"),
    ("Yüzyıllar geçti", g("g54", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), "karar"),
    ("Ama zamanla Mekke'de", g("g55", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), None),
    ("Rivayete göre Cürhümlüler", g("g14", 1.0, 1.15), None),
    ("Peki bu kayıp", g("g56", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), None),
    ("Mekke'nin en saygın", g("g24", 1.0, 1.15), "karar"),
    ("Hacılara su", g("g28", 1.0, 1.15, (.3, .5), (.5, .5)), None),
    ("Ve ileride", g("g57", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("Siyer kaynaklarının anlattığına", g("g29", 1.0, 1.15), None),
    ("O sırada tek oğlu", g("g15", 1.0, 1.15), None),
    ("Kureyşliler kazıya", g("g19", 1.1, 1.0), None),
    ("Ama Abdülmuttalib kararlılığından", g("g58", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), None),
    ("Ve bir gün kazmanın", g("g16", 1.0, 1.2), "flas"),
    ("Zemzem kuyusu, yüzyıllar", g("g30", 1.0, 1.15), None),
    ("Ama o kuyuyu", g("g59", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), "karar"),
    ("Siyer rivayetine göre o gün", g("g60", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), None),
    ("Yıllar geçti. Oğulları", g("g17", 1.0, 1.15, (.6, .5), (.5, .5)), "karar"),
    ("Abdülmuttalib verdiği", g("g61", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("Oğullar arasında", g("g62", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), None),
    ("Kura, Abdullah'a", pr("kartlar", kartlar=[["Kura", "Abdullah'a çıktı"]], damga="ABDULLAH"), "flas"),
    ("Ailesi ve Kureyş'in", g("g63", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), None),
    ("Ve başka bir yol", g("g64", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), None),
    ("O dönemde diyet", kod("sayac", a=10, b=10, **{"not": "o dönemin diyeti"}), "karar"),
    ("Deve sayısı onar", kod("sayac", a=10, b=90, adim=0.9), "kes"),
    ("Peki yüz deve", g("g65", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), "karar"),
    ("Sayı yüze ulaştığında", kod("sayac", a=90, b=100, adim=0.6), "kes"),
    ("Rivayete göre Abdülmuttalib emin", pr("kartlar", kartlar=[["100 deve", "kura: develer"], ["Yeniden kura", "yine develer"]], damga="KESİN"), None),
    ("Abdullah kurtulmuştu", g("g66", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), "karar"),
    ("Nur Yolu'nda Peygamber", kod("kart", baslik="Nur Yolu", alt="abone olun, yeni bölümleri kaçırmayın", seed=17), "karar"),
    ("Abdülmuttalib, oğlu Abdullah'ı", g("g32", 1.0, 1.15), "karar"),
    ("Bu evlilik", g("g33", 1.0, 1.15), None),
    ("Ama bu küçük", g("g67", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), None),
    ("Abdullah, Şam", g("g20", 1.15, 1.0, (.6, .5), (.4, .5)), "karar"),
    ("Medine'de, akrabaları", kod("harita", rota=["Şam", "Medine"], noktalar=["Şam", "Medine", "Mekke"], odak="Medine",
                                   etiket="Medine · Neccâroğulları"), None),
    ("Ve orada vefat", g("g21", 1.0, 1.15), "karar"),
    ("Haber Mekke'ye", g("g06", 1.0, 1.15), None),
    ("Ama o çocuk", g("g68", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), None),
    ("Güneyde, Yemen'de", kod("harita", noktalar=["San'a", "Mekke"], odak="San'a", etiket="Yemen · San'a"), "karar"),
    ("San'a'da büyük", g("g22", 1.0, 1.15), None),
    ("Ama Araplar Kâbe'den", g("g69", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("Ebrehe kararını", g("g70", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), "flas"),
    ("Büyük bir ordu", g("g71", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), None),
    ("Ordunun önünde", g("g72", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), None),
    ("Yol boyunca", kod("harita", rota=["San'a", "Mekke"], noktalar=["San'a", "Mekke", "Medine"], odak="Mekke",
                        etiket="San'a → Mekke"), None),
    ("Ve ordu, Mekke'nin", g("g73", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("Mekkeliler, bu büyük", g("g35", 1.0, 1.15), "karar"),
    ("Peki, şehrin", g("g74", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), "karar"),
    ("Ebrehe'nin askerleri", g("g36", 1.0, 1.15, (.3, .5), (.6, .5)), None),
    ("Bunların arasında", kod("sayi", a=0, b=200, etiket="DEVE · Abdülmuttalib'in"), "flas"),
    ("Siyer kaynaklarına göre Abdülmuttalib, Ebrehe'nin", g("g34", 1.0, 1.15, (.5, .5), (.6, .5)), "karar"),
    ("Ebrehe, Kâbe hakkında", g("g75", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), None),
    ("Ama o yalnızca", g("g76", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), None),
    ("Ebrehe şaşırdı", g("g77", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("Abdülmuttalib'in cevabı", g("g78", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), None),
    ("Ben develerin", kod("kart", baslik="“O evin bir sahibi var”", alt="Abdülmuttalib", boyut=110, seed=19), "karar"),
    ("Abdülmuttalib develerini", g("g79", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), None),
    ("Sonra Kâbe'ye", g("g80", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), None),
    ("Mekkeliler dağlara çekildi", g("g23", 1.0, 1.15), "karar"),
    ("Şehir, yaklaşan", g("g37", 1.0, 1.15), None),
    ("Sabah oldu", g("g08", 1.0, 1.12, (.4, .5), (.5, .5)), "karar"),
    ("Siyer kaynaklarına göre Mahmud", g("g81", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("Yemen yönüne", g("g82", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), None),
    ("Mekke'ye çevirdiler", g("g83", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), "kes"),
    ("Ordunun en büyük", g("g84", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), None),
    ("Ve tam o anda", g("g85", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), "flas"),
    ("Kur'an-ı Kerim bu", g(S11, 1.0, 1.15), None),
    ("Rabbinin fil", ayet(["أَلَمْ تَرَ كَيْفَ فَعَلَ رَبُّكَ بِأَصْحَابِ الْفِيلِ", "أَلَمْ يَجْعَلْ كَيْدَهُمْ فِي تَضْلِيلٍ"],
                          "Rabbinin fil sahiplerine neler yaptığını görmedin mi? Onların tuzaklarını boşa çıkarmadı mı?",
                          "Fîl Sûresi, 1–2"), "karar"),
    ("Üzerlerine sürü sürü", ayet(["وَأَرْسَلَ عَلَيْهِمْ طَيْرًا أَبَابِيلَ", "تَرْمِيهِمْ بِحِجَارَةٍ مِنْ سِجِّيلٍ"],
                                  "Üzerlerine sürü sürü kuşlar gönderdi. Onlara siccîlden taşlar atıyorlardı.",
                                  "Fîl Sûresi, 3–4"), "erit"),
    ("Siccîl, müfessirlerin", kod("sozluk", arapca="سِجِّيل", kelime="Siccîl", anlam="pişmiş ya da taşlaşmış çamur"), None),
    ("Böylece onları", ayet("فَجَعَلَهُمْ كَعَصْفٍ مَأْكُولٍ", "Böylece onları yenilip çiğnenmiş ekin yaprakları gibi yaptı.",
                            "Fîl Sûresi, 5"), None),
    ("Kâbe'yi yıkmaya gelen", g("g39", 1.0, 1.15), "karar"),
    ("Allah, kutsal evini", g("g86", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), None),
    ("Kureyş, bu olayın", kod("kart", baslik="Fil Yılı", arapca="عَامُ الْفِيلِ", seed=29), "karar"),
    ("Miladi karşılığı", kod("kart", baslik="570 / 571", alt="Miladi karşılığı · farklı rivayetler", seed=29), "kes"),
    ("Mekkeliler dağlardan", g("g87", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), "karar"),
    ("Zemzem kuyusu yeniden", g("g88", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), None),
    ("Abdullah ise", g("g89", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("Ama şehrin bilmediği", g("g90", 1.05, 1.0, (0.55, 0.5), (0.45, 0.5)), "karar"),
    ("Küçük bir evde", g("g91", 1.0, 1.05, (0.5, 0.55), (0.5, 0.45)), None),
    ("Bütün bu olaylar", g("g92", 1.05, 1.0, (0.5, 0.45), (0.5, 0.55)), "karar"),
    ("Bir sonraki bölümde", g("g93", 1.0, 1.05, (0.45, 0.5), (0.55, 0.5)), None),
    ("Nur Yolu'nda buluşmak", kod("kart", ust="2. BÖLÜM", baslik="Nur Yolu", alt="Doğum Gecesi", seed=37), "karar"),
]

sahneler = []
for i, (cap, s, gec) in enumerate(P):
    bas = 0.0 if i == 0 else round(bul(cap) - 0.15, 2)
    if i == 0:
        bul(cap)
    s = dict(s, bas=bas)
    if gec:
        s["gecis"] = gec
    if s.get("sablon") == "ayet" or s.get("fonk") in ("sozluk",):
        s["altyazi"] = False
    sahneler.append(s)
for a, b in zip(sahneler, sahneler[1:]):
    a["son"] = b["bas"]
sahneler[-1]["son"] = SURE
for s in sahneler:
    assert s["son"] - s["bas"] > 1.0, s

# ---- fon + efekt (prosedürel, 44.1 kHz mono). Ayet/hadis sahnelerinde müzik yok.
SR = 44100
N = int(SURE * SR) + SR
tt = np.arange(N) / SR
rng = np.random.default_rng(1)


def tz(cap):  # sahne başlangıcı çapadan
    for (c_, s_, _), sc in zip(P, sahneler):
        if c_ == cap:
            return sc["bas"]
    raise KeyError(cap)


def zarf(a, b, fade=2.5):
    e = np.clip((tt - a) / fade, 0, 1) * np.clip((b - tt) / fade, 0, 1)
    return e


from scipy.signal import butter, sosfilt

# pad: Re minör, yavaş nefes alan akorlar
pad = np.zeros(N)
for f, a in ((73.42, .5), (110.0, .35), (146.83, .3), (174.61, .18), (220.0, .12)):
    pad += a * np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 0.07 * tt + f)) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.05 * tt + f))
pad = sosfilt(butter(2, 900, "lp", fs=SR, output="sos"), pad)
ruzgar = sosfilt(butter(2, [250, 900], "bp", fs=SR, output="sos"), rng.standard_normal(N)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.09 * tt))
ruzgar *= 0.5 / (np.abs(ruzgar).max() + 1e-9)
pad *= 1 / (np.abs(pad).max() + 1e-9)

PENCERE = [(0, tz("Bu bölümde")), (tz("Altıncı yüzyıl"), tz("Hacer önce Safa")), (tz("Suyun etrafına"), tz("Ey Rabbimiz")),
           (tz("Mekke'nin en saygın"), tz("Siyer rivayetine göre o gün")), (tz("Oğullar arasında"), tz("Abdullah kurtulmuştu")),
           (tz("Güneyde, Yemen'de"), tz("Mekkeliler, bu büyük")), (tz("Mekkeliler dağlara çekildi"), tz("Kur'an-ı Kerim bu")),
           (tz("Mekkeliler dağlardan"), SURE)]
env = np.zeros(N)
for a, b in PENCERE:
    env = np.maximum(env, zarf(a, b + 1.0, 3.0))
fon = (pad * 0.032 + ruzgar * 0.02) * env


def ekle(t0, sig):
    i = int(t0 * SR); n = min(len(sig), N - i)
    fon[i:i + n] += sig[:n]


def adim(t0, n=4, ara=1.1):  # fil adımı: alçak gümbürtü
    for k in range(n):
        x = np.arange(int(0.6 * SR)) / SR
        ekle(t0 + k * ara, 0.16 * np.sin(2 * np.pi * (45 - 20 * x) * x) * np.exp(-x * 7))


def su(t0, d=3.0):
    x = rng.standard_normal(int(d * SR))
    x = sosfilt(butter(2, [600, 4000], "bp", fs=SR, output="sos"), x)
    m = (rng.random(len(x)) < 0.002).astype(float)
    bub = np.convolve(m, np.exp(-np.arange(400) / 60) * np.sin(np.arange(400) * 0.25), "same")
    e = np.minimum(1, np.arange(len(x)) / SR / 0.4) * np.exp(-np.arange(len(x)) / SR / d * 1.2)
    ekle(t0, (0.05 * x / np.abs(x).max() + 0.05 * bub / (np.abs(bub).max() + 1e-9)) * e)


def kazma(t0, n=3, ara=0.7):
    for k in range(n):
        x = np.arange(int(0.5 * SR)) / SR
        s = sum(np.sin(2 * np.pi * f * x) * np.exp(-x * dd) for f, dd in ((1850, 14), (2760, 18), (4100, 25)))
        s += 0.6 * rng.standard_normal(len(x)) * np.exp(-x * 60)
        ekle(t0 + k * ara, 0.05 * s)


def kanat(t0, d=5.0):
    x = np.arange(int(d * SR)) / SR
    n_ = sosfilt(butter(2, [300, 2500], "bp", fs=SR, output="sos"), rng.standard_normal(len(x)))
    am = np.clip(np.sin(2 * np.pi * 7 * x + 2 * np.sin(2 * np.pi * 0.7 * x)), 0, 1) ** 2
    e = np.minimum(1, x / 1.5) * np.minimum(1, (d - x) / 1.5)
    ekle(t0, 0.09 * n_ / np.abs(n_).max() * am * e)


def tik(t0, n=5, ara=0.18):  # kura okları
    for k in range(n):
        x = np.arange(int(0.08 * SR)) / SR
        ekle(t0 + k * ara + rng.random() * 0.05, 0.06 * rng.standard_normal(len(x)) * np.exp(-x * 90))


def gum(t0):
    x = np.arange(int(1.5 * SR)) / SR
    ekle(t0, 0.18 * np.sin(2 * np.pi * (60 - 25 * x) * x) * np.exp(-x * 3))


adim(0.3, 6, 1.3)
su(tz("Bebeğinin yanına") + 1.0, 4.0)
kazma(tz("Ve bir gün kazmanın") + 0.6)
tik(tz("Oğullar arasında") + 0.3)
gum(tz("Kura, Abdullah'a"))
adim(tz("Sabah oldu") + 0.5, 4, 1.2)
gum(tz("Mekke'ye çevirdiler") + 0.3)
kanat(tz("Ve tam o anda") + 1.0, 5.5)
gum(tz("Ebrehe kararını"))
fon = np.clip(fon, -1, 1)
with wave.open(os.path.join(K, "fon.wav"), "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((fon * 32767).astype("<i2").tobytes())

import subprocess
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(K, "fon.wav"), "-b:a", "160k", os.path.join(K, "fon.mp3")], check=True)
os.remove(os.path.join(K, "fon.wav"))
plan = {"ad": "nur_yolu_b01", "ses": "ses.mp3", "kelimeler": "ses.json", "fon": "fon.mp3", "fon_db": 0,
        "altyazi": {"acik": False}, "sure": SURE, "sahneler": sahneler}
json.dump(plan, open(os.path.join(K, "plan.json"), "w"), ensure_ascii=False, indent=1)
print(len(sahneler), "sahne;", sum(s["tip"] == "gorsel" for s in sahneler), "görsel")
