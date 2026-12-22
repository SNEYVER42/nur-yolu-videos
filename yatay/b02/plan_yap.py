"""B2 plan.json + fon.mp3 üretir. Sahne sınırları seslendirmedeki kelime başlarına bağlanır.
Kullanım: python3 yatay/b02/plan_yap.py"""
import json, os, re, subprocess, wave
import numpy as np
from scipy.signal import butter, sosfilt

K = os.path.dirname(os.path.abspath(__file__))
W = [w for w in json.load(open(os.path.join(K, "ses.json")))["words"] if w.get("type", "word") == "word"]
SURE = 759.5
YASAK = {1, 17, 29, 34, 40, 41, 42, 63, 64, 65, 66, 67, 68, 96, 100, 103, 119,  # 22.12 geri bildirimi: tekrar, yüz
         7, 8, 48, 49, 50, 51, 52, 57, 60, 69, 70, 71, 73, 74, 75, 76, 77, 78, 81}  # sahnesi metinden çıktı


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
    return {"tip": "gorsel", "dosya": f"gorsel/gemini/h{n:03d}.png", "kb": z, "f0": a, "f1": b}


def k(n):
    return {"tip": "klip", "dosya": f"klip-30/k{n}.mp4", "ofset": 0}


def kart(**p):
    return {"tip": "kod", "fonk": "kart", "p": p}


def alinti(n, capa, satirlar, kaynak, ust=False):
    z, a, b = _kb()
    return {"tip": "kod", "fonk": "alinti", "_capa": capa,
            "p": {"dosya": f"gorsel/gemini/h{n:03d}.png", "kb": [*z, a, b], "satirlar": satirlar, "kaynak": kaynak, "ust": ust}}


def ayet(ar, meal, kaynak, **ek):
    return {"tip": "param", "sablon": "ayet", "p": {"arapca": ar, "meal": meal, "kaynak": kaynak, **ek}}


P = [
    ("Bu evin", k(1), "kes"),
    ("Abdullah, bir ticaret", g(2), None),
    ("bugün Medine dediğimiz", g(3), None),
    ("Geride genç", g(5), None),
    ("Peygamber Efendimiz'in doğumu hakkında", g(53), None),
    ("Biz bu bölümde", g(54), None),
    ("Annesi gerçekten", g(32), None),
    ("Gördüğü ışık", g(6), None),
    ("Ve Peygamber Efendimiz, küçük", g(95), None),
    ("Mekke, büyük", kart(ust="NUR YOLU · 2. BÖLÜM", baslik="Doğum Gecesi", alt="Fil Yılı, Mekke"), "karar"),
    ("Kâbe'yi yıkmaya", g(10), "karar"),
    ("dağlara sığınan", g(9), None),
    ("Vadide hayat", g(11), None),
    ("Kervanlar yola", g(12), None),
    ("Kâbe, sade", g(13), None),
    ("Kureyş, o günlerden", g(14), None),
    ("Birinin yaşı", g(19), None),
    ("Şehir, kurtuluşunu", g(27), None),
    ("Alçak taş evlerin", g(15), None),
    ("Kaynaklar, Hz. Âmine'nin", g(16), None),
    ("Eşini kaybetmişti", g(4), None),
    ("Siyer kaynaklarında yaygın", g(18), None),
    ("Fil Vakası'nın üzerinden", k(2), None),
    ("Bugün bir çocuğun", g(21), "karar"),
    ("O günün Mekke'sinde", g(132), None),
    ("Bu yüzden doğum", g(23), None),
    ("Miladi karşılığı", kart(baslik="570 / 571", alt="Miladi karşılığı · 569 diyenler de vardır", seed=3), "karar"),
    ("Ay için", kart(baslik="Rebîülevvel", arapca="رَبِيعُ الْأَوَّلِ", alt="en meşhur gün: 12", seed=3), None),
    ("Ama sekizi", g(22), "karar"),
    ("Doğumun saati", g(24), None),
    ("Fakat bütün", g(58), None),
    ("Bir gün ona", g(26), None),
    ("O gün, benim", ayet("فِيهِ وُلِدْتُ وَفِيهِ أُنْزِلَ عَلَيَّ", "“O gün, benim doğduğum ve bana vahyin indirildiği gündür.”", "Müslim, Sıyâm 198"), "karar"),
    ("Ama gün bellidir", kart(baslik="Pazartesi", alt="doğduğu gün · ilk vahyin geldiği gün", seed=9), None),
    ("Aradan yaklaşık", g(28), "karar"),
    ("Ama henüz", g(31), None),
    ("Mekke'de Peygamber Efendimiz dünyaya", k(3), "karar"),
    ("Peki, annesi", g(37), "karar"),
    ("Yıllar sonra, kendisinden", alinti(33, "Ben, atam", ["“Ben, atam İbrahim'in duası, İsa'nın müjdesi", "ve annemin gördüğü rüyayım…”"], "Ahmed b. Hanbel, Müsned"), None),
    ("Annem, kendisinden", k(4), None),
    ("Şam, o çağda", {"tip": "kod", "fonk": "yol_haritasi", "p": {}}, "karar"),
    ("Hadis âlimleri", g(59), None),
    ("Bazı rivayetler bu", g(55), None),
    ("Bazı rivayetlerde bir", g(35), None),
    ("Şam yolunda", g(36), None),
    ("Bu ismi", kart(baslik="Busrâ", arapca="بُصْرَى", alt="Şam yolunda eski bir şehir", seed=5), None),
    ("Fakat bu cümlede", g(38), "karar"),
    ("Diğeri müjde", g(46), None),
    ("Çok eski", g(39), "karar"),
    ("Aynı vadide", g(137), None),
    ("Kur'an-ı Kerim, o", g(136), None),
    ("Rabbimiz", ayet(["رَبَّنَا وَابْعَثْ فِيهِمْ رَسُولًا مِنْهُمْ يَتْلُو عَلَيْهِمْ آيَاتِكَ", "وَيُعَلِّمُهُمُ الْكِتَابَ وَالْحِكْمَةَ وَيُزَكِّيهِمْ"],
                      "Rabbimiz! İçlerinden onlara bir peygamber gönder; onlara âyetlerini okusun, kitabı ve hikmeti öğretsin ve onları her kötülükten arındırsın.",
                      "Bakara Sûresi, 129'dan", kaynak_y=850), "karar"),
    ("Sonra asırlar", g(43), "karar"),
    ("Bu kez", g(45), None),
    ("Ey İsrâiloğulları", ayet(["يَا بَنِي إِسْرَائِيلَ إِنِّي رَسُولُ اللَّهِ إِلَيْكُمْ مُصَدِّقًا لِمَا بَيْنَ يَدَيَّ مِنَ التَّوْرَاةِ", "وَمُبَشِّرًا بِرَسُولٍ يَأْتِي مِنْ بَعْدِي اسْمُهُ أَحْمَدُ"],
                               "Ey İsrâiloğulları! Bilin ki benden önceki Tevrat'ı doğrulamak ve benden sonra gelecek Ahmed isimli elçiyi müjdelemek üzere size Allah tarafından gönderilmiş elçiyim.",
                               "Saff Sûresi, 6'dan", kaynak_y=905), "karar"),
    ("Bir dua, Kâbe'nin", g(135), "karar"),
    ("Bir müjde", g(44), None),
    ("Şimdi, duanın", g(47), None),
    ("Peki ya", g(134), None),
    ("Ama yıllar sonra", g(110), None),
    ("Aradan elli", g(86), "karar"),
    ("Ve Şam topraklarına", g(108), None),
    ("Sahih Buhârî'de", g(107), None),
    ("önce bir şehrin", g(109), None),
    ("Mektup oradan", g(111), None),
    ("Herakleios, bu", g(112), None),
    ("O günlerde ticaret", g(114), None),
    ("Ebû Süfyân o", g(117), None),
    ("İmparator ona", g(113), None),
    ("Ebû Süfyân doğruyu", kart(baslik="“O, aramızda soylu bir ailedendir.”", alt="Ebû Süfyân · Buhârî, Bed'ü'l-vahy 6", boyut=96, seed=19), "karar"),
    ("Bir soru daha", g(115), "karar"),
    ("Cevap tek", kart(baslik="Hayır.", seed=19), "kes"),
    ("Annesinin gördüğü", g(79), "karar"),
    ("İmparatorun merak", g(118), None),
    ("Allah, İsmail'in", {"tip": "kod", "fonk": "soy", "p": {"ust": "ALLAH'IN SEÇTİĞİ SOY", "adlar": ["İsmail'in oğulları", "Kinâne", "Kureyş", "Hâşimoğulları"], "kaynak": "Müslim, Fezâil 1"}}, "karar"),
    ("Demek ki", g(116), "karar"),
    ("o dua, nesilden", g(56), None),
    ("ve bu eve", g(131), None),
    ("o ailenin büyüğüne", g(61), None),
    ("Hz. Âmine, kayınpederi", g(62), None),
    ("Bir torunu", g(123), None),
    ("Zemzem'i yeniden", g(124), None),
    ("Oğlu Abdullah'ı", g(125), None),
    ("Sonra o oğlunu", g(126), None),
    ("Şimdi Abdullah'ın", g(127), None),
    ("Abdülmuttalib geldi", g(128), None),  # k6 klibinde sakal kenarı görünüyordu
    ("Ama ona yıllar", g(129), None),
    ("Kureyş'in büyükleriyle", g(130), None),
    ("Fakat önce", g(30), None),
    ("Siyer kaynaklarına göre torununa", g(72), None),
    ("Muhammed", kart(baslik="Muhammed", arapca="مُحَمَّد", alt="çokça övülen", seed=29), "karar"),
    ("Araplar arasında", g(104), "karar"),
    ("Hz. İsa'nın müjdesindeki", {"tip": "kod", "fonk": "sozluk", "p": {"arapca": "حَمْد", "kelime": "Hamd", "anlam": "övgü · Muhammed ve Ahmed aynı kökten"}}, "karar"),
    ("İki isim", alinti(25, "Benim beş", ["“Benim beş ismim vardır:", "Ben Muhammed'im, ben Ahmed'im…”"], "Buhârî, Menâkıb 17"), "karar"),
    ("Muhammed ismi, Kur'an-ı", kart(baslik="Dört kez", alt="Âl-i İmrân 144 · Ahzâb 40 · Muhammed 2 · Fetih 29", seed=29), None),
    ("Bugün ise dünyanın", g(80), "karar"),
    ("Her ezanda", g(106), None),
    ("Çünkü o, yalnız", g(122), None),
    ("Ve seni ancak", ayet("وَمَا أَرْسَلْنَاكَ إِلَّا رَحْمَةً لِلْعَالَمِينَ", "Ve seni ancak âlemlere rahmet olarak gönderdik.", "Enbiyâ Sûresi, 107"), "karar"),
    ("Bu hayatı", kart(baslik="Nur Yolu", alt="abone olun, yeni bölümleri kaçırmayın", seed=17), "karar"),
    ("Artık bir adı", g(84), "karar"),
    ("İlk günlerde", g(82), None),
    ("Kısa bir süre", g(83), None),
    ("Bunu nereden", g(20), None),
    ("sütkardeşlikten söz", alinti(105, "Beni ve", ["“Beni ve Ebû Seleme'yi Süveybe emzirdi.”"], "Buhârî, Nikâh 20"), None),
    ("Süveybe, amcası", kart(baslik="Hz. Hamza", arapca="حَمْزَة", alt="hem amcası hem sütkardeşi", seed=23), "karar"),
    ("Peygamber Efendimiz zor", g(85), "karar"),
    ("Evde bir kişi", g(88), None),
    ("Tarih onu", kart(baslik="Hz. Ümmü Eymen", arapca="أُمُّ أَيْمَن", alt="Bereke", boyut=120, seed=23), None),
    ("Sahih Müslim'de", g(87), "karar"),
    ("Efendimiz büyüdüğünde", g(89), None),
    ("Babası yoktu", g(90), None),
    ("Yıllar sonra inen", ayet("أَلَمْ يَجِدْكَ يَتِيمًا فَآوَى", "O seni yetim bulup barındırmadı mı?", "Duhâ Sûresi, 6"), "karar"),
    ("Yetimliği küçük", g(121), "karar"),
    ("Bir hadisinde", alinti(120, "ve yetimi", ["“Ben ve yetimi himâye eden kimse,", "cennette şöylece beraber bulunacağız.”"], "Buhârî, Talâk 25", ust=True), None),
    ("Peygamber Efendimiz, o evde", g(133), None),
    ("Mekke'nin ileri", g(93), None),
    ("Şehir ise sıcak", g(91), None),
    ("Mekke'ye her yerden", g(92), None),
    ("Çöldeki kabilelerin", g(94), None),
    ("Yani bu", g(138), None),
    ("Üstelik kısa", kart(baslik="Dört beş yaşına kadar", alt="çölde geçecek yıllar", boyut=110, seed=37), "karar"),
    ("Hz. Âmine, eşini", k(9), "karar"),
    ("Kıtlık yılıydı", g(97), "karar"),
    ("hayvanların sütü", g(98), None),
    ("Benî Sa'd kabilesinden", g(99), None),
    ("Bu iş, onların", g(139), None),
    ("Bu yüzden her", g(101), None),
    ("Kafile, Mekke'nin", k(10), None),
    ("Bir evde ise", g(102), None),
    ("Bir sonraki", kart(ust="3. BÖLÜMDE", baslik="Çölden Gelen Kadınlar", alt="Nur Yolu'nda buluşmak üzere", boyut=120, seed=37), "karar"),
]

sahneler, T = [], {}
for i, (cap, s, gec) in enumerate(P):
    bas = round(max(bul(cap) - 0.15, 0), 2)
    T[cap] = bas
    s = dict(s, bas=bas, altyazi=False)
    if gec:
        s["gecis"] = gec
    if s.get("fonk") == "alinti":
        s["p"]["an"] = round(bul(s.pop("_capa"), False) - bas - 0.1, 2)
    if s.get("fonk") == "soy":
        s["p"]["anlar"] = [0.2] + [round(bul(x, False) - bas - 0.1, 2) for x in ("Kinâne'yi", "Kureyş'i", "Hâşimoğullarını")]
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
no = {int(x[-7:-4]) for x in kull if "gemini" in x}
assert not no & YASAK, no & YASAK
print("kullanılmayan:", sorted(set(range(1, 140)) - YASAK - no))

# ---- fon + efekt, 44.1 kHz mono. Ayet/hadis kartlarında müzik yok.
SR = 44100
N = int(SURE * SR) + SR
tt = np.arange(N) / SR
KUT = os.path.join(K, "..", "..", "ses-kutuphanesi")
pad = np.zeros(N)  # La minör, B1'den (Re minör) farklı ve daha sakin
for f, a in ((82.41, .4), (110.0, .45), (164.81, .3), (220.0, .16), (261.63, .12), (329.63, .06)):
    pad += a * np.sin(2 * np.pi * f * tt + 0.25 * np.sin(2 * np.pi * 0.06 * tt + f)) * (0.72 + 0.28 * np.sin(2 * np.pi * 0.04 * tt + f))
pad = sosfilt(butter(2, 800, "lp", fs=SR, output="sos"), pad)
pad /= np.abs(pad).max() + 1e-9
PENCERE = [("Bu evin", "Mekke, büyük"), ("Şehir, kurtuluşunu", "Bugün bir çocuğun"), ("Aradan yaklaşık", "Annem, kendisinden"), ("Bu ismi", "Rabbimiz"),
           ("Peki ya", "Sahih Buhârî'de"), ("Annesinin gördüğü", "Allah, İsmail'in"), ("o ailenin büyüğüne", "Araplar arasında"),
           ("Bugün ise dünyanın", "Ve seni ancak"), ("Peygamber Efendimiz zor", "Yıllar sonra inen"), ("Yani bu", "Kıtlık yılıydı"), ("Kafile, Mekke'nin", None)]
env = np.zeros(N)
for a, b in PENCERE:
    a_, b_ = T[a], T[b] if b else SURE
    env = np.maximum(env, np.clip((tt - a_) / 3, 0, 1) * np.clip((b_ + 1 - tt) / 3, 0, 1))
fon = pad * 0.03 * env


def sfx(ad):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(KUT, ad + ".mp3"), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<i2").astype(np.float32) / 32768
    return x / (np.abs(x).max() + 1e-9)


def ekle(t0, sig):
    i = int(max(t0, 0) * SR); n = min(len(sig), N - i)
    fon[i:i + n] += sig[:n]


SEV = {"tas": 0.95, "vurgu": 0.26, "olay": 0.17, "hafif": 0.10}


def koy(ad, t0, sev="hafif", fade=0.4):
    x = sfx(ad) * SEV[sev]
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


R, G = "col_ruzgari", "gece_col"
ambiyans(R, "Bu evin", "Mekke, büyük", 0.045)
ambiyans(R, "Kâbe'yi yıkmaya", "Alçak taş evlerin", 0.035)
ambiyans(G, "Alçak taş evlerin", "Bu yüzden doğum", 0.04)
ambiyans(G, "Aradan yaklaşık", "Annem, kendisinden", 0.045)
ambiyans(R, "Annem, kendisinden", "Hadis âlimleri", 0.04)
ambiyans(G, "Bazı rivayetlerde bir", "Şam yolunda", 0.035)
ambiyans(R, "Şam yolunda", "Rabbimiz", 0.035)
ambiyans(R, "Sonra asırlar", "Ey İsrâiloğulları", 0.035)
ambiyans(R, "Bir dua, Kâbe'nin", "Aradan elli", 0.035)
ambiyans(R, "Sahih Buhârî'de", "Herakleios, bu", 0.035)
ambiyans(R, "Annesinin gördüğü", "Allah, İsmail'in", 0.035)
ambiyans(G, "ve bu eve", "Zemzem'i yeniden", 0.045)
ambiyans(R, "Zemzem'i yeniden", "Kureyş'in büyükleriyle", 0.03)
ambiyans(R, "Evde bir kişi", "Yıllar sonra inen", 0.025)
ambiyans(G, "Peygamber Efendimiz, o evde", "Mekke'nin ileri", 0.04)
ambiyans(R, "Mekke'nin ileri", "Üstelik kısa", 0.03)
ambiyans(R, "Hz. Âmine, eşini", "Bir evde ise", 0.045)
ambiyans(G, "Bir evde ise", None, 0.04)

koy("vurgu_huzun", T["bugün Medine dediğimiz"])
koy("mesale", T["Peygamber Efendimiz'in doğumu hakkında"])
koy("vurgu_gizem", T["Annesi gerçekten"])
koy("vurgu_yukselen_darbe", T["Mekke, büyük"] - 2.6, "vurgu")
koy("deve_suru", T["Kervanlar yola"])
koy("mesale", T["Kureyş, o günlerden"])
koy("kalabalik", T["Şehir, kurtuluşunu"])
koy("vurgu_huzun", T["Eşini kaybetmişti"])
koy("vurgu_ilahi_isik", T["Ama gün bellidir"] + 1.5)
koy("vurgu_darbe_uzun", T["Ama gün bellidir"], "vurgu")
koy("vurgu_ilahi_isik", T["Aradan yaklaşık"] + 1.0)
koy("vurgu_ilahi_isik", T["Mekke'de Peygamber Efendimiz dünyaya"] - 1.0, "olay")
koy("vurgu_ilahi_isik", T["Annem, kendisinden"] + 2.0)
koy("deve_suru", T["Şam yolunda"])
koy("vurgu_gizem", T["Bu ismi"])
t_tas = next(w["end"] for w in W if w["text"].startswith("yükseltiyordu"))  # ardından 1,8 sn boşluk var
koy("tas_yerlestirme", t_tas + 0.10, "tas"); koy("tas_yerlestirme_uzun", t_tas + 0.15, "tas")
koy("vurgu_gizem", T["Peki ya"])
koy("mesale", T["Herakleios, bu"])
koy("kalabalik", T["O günlerde ticaret"])
koy("vurgu_darbe_uzun", T["Cevap tek"] + 1.4, "vurgu")
koy("su_fiskirma", T["Zemzem'i yeniden"])
koy("deve_suru", T["Oğlu Abdullah'ı"])
koy("vurgu_huzun", T["Sonra o oğlunu"])
koy("vurgu_ilahi_isik", T["Abdülmuttalib geldi"] + 1.0)
koy("mesale", T["Kureyş'in büyükleriyle"])
koy("vurgu_yukselen_darbe", T["Muhammed"] - 2.5, "olay")
koy("vurgu_ilahi_isik", T["Çünkü o, yalnız"])
koy("vurgu_huzun", T["Babası yoktu"])
koy("kalabalik", T["Şehir ise sıcak"])
koy("mesale", T["Çöldeki kabilelerin"])
koy("vurgu_huzun", T["Hz. Âmine, eşini"])
koy("deve_suru", T["Benî Sa'd kabilesinden"])
koy("deve_suru", T["Kafile, Mekke'nin"])
koy("vurgu_gizem", T["Bir evde ise"] + 2)
koy("vurgu_yukselen_darbe", T["Bir sonraki"] - 2.6, "olay")


def duzey(x, sn=0.05):
    """kayan RMS (dB)"""
    n = int(sn * SR)
    c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64) ** 2]))
    o = np.sqrt(np.maximum(c[n:] - c[:-n], 0) / n)
    return 20 * np.log10(np.pad(o, (n // 2, len(x) - len(o) - n // 2), "edge") + 1e-6)


# anlatım her zaman baskın: konuşma varken fon + efekt en az 20 dB altında; konuşma arasında efekt duyulur
from scipy.ndimage import maximum_filter1d, uniform_filter1d
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(K, "ses.mp3"), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
ses = np.zeros(N); x = np.frombuffer(raw, "<i2") / 32768; ses[:min(N, len(x))] = x[:N]
adim = SR // 100
sv = maximum_filter1d(duzey(ses)[::adim], 45)  # ±0,22 sn
konusma = sv > -40
kaz = np.where(konusma, np.minimum(0, (sv - 20) - maximum_filter1d(duzey(fon)[::adim], 9)), 0)
kaz = uniform_filter1d(np.minimum(kaz, uniform_filter1d(kaz, 25)), 13)
fon *= np.interp(np.arange(N), np.arange(len(kaz)) * adim, 10 ** (kaz / 20))
fark = (sv - duzey(fon)[::adim])[konusma]
print("konuşma-fon farkı dB: en az", round(float(np.percentile(fark, 0.5)), 1), "medyan", round(float(np.median(fark)), 1))
fon = np.clip(fon, -1, 1)
wav = os.path.join(K, "fon.wav")
with wave.open(wav, "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((fon * 32767).astype("<i2").tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "160k", os.path.join(K, "fon.mp3")], check=True)
os.remove(wav)
json.dump({"ad": "nur_yolu_b02", "ses": "ses.mp3", "kelimeler": "ses.json", "fon": "fon.mp3", "fon_db": 5, "ses_db": 11.5, "olcek": 4 / 3, "kamera": 2,
           "altyazi": {"acik": False}, "sure": SURE, "sahneler": sahneler}, open(os.path.join(K, "plan.json"), "w"), ensure_ascii=False, indent=1)
print(len(sahneler), "sahne;", len(no), "görsel;", sum(s["tip"] == "klip" for s in sahneler), "klip")
