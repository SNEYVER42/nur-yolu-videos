"""B3 plan.json + fon.mp3 üretir. Sahne sınırları seslendirmedeki kelime başlarına bağlanır (ses.json başta 0,5 sn sessiz).
Kullanım: python3 yatay/b03/plan_yap.py"""
import json, os, re, subprocess, wave
import numpy as np
from scipy.signal import butter, sosfilt

K = os.path.dirname(os.path.abspath(__file__))
W = [w for w in json.load(open(os.path.join(K, "ses.json")))["words"] if w.get("type", "word") == "word"]
SURE = round(W[-1]["end"] + 3.0, 1)
YASAK = {2, 34, 36, 40, 57, 60, 70, 78}  # 34, 70: ışık top (eski kural); 78: k7 başlangıç karesi  # Flow başlangıç kareleri (aynı kare klipte var)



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




def g(n, kb=None):
    z, a, b = _kb()
    return {"tip": "gorsel", "dosya": f"gorsel/gemini/c{n:03d}.png", "kb": list(kb) if kb else z, "f0": a, "f1": b}


def gz(n, kb):
    return dict(g(n, kb), yakin=True)  # aynı görselin daha yakın kadrajı (tekrar sayılmaz)


def k(n):
    return {"tip": "klip", "dosya": f"klip-30/k{n}.mp4", "ofset": 0}


def k3d(ad):
    return {"tip": "klip", "dosya": f"3d/{ad}.mp4", "ofset": 0}


def kart(**p):
    return {"tip": "kod", "fonk": "kart", "p": {"alt_boyut": 64, **p}}


def alinti(n, capa, satirlar, kaynak, ust=False, an_sabit=None, boyut=70):
    z, a, b = _kb()
    return {"tip": "kod", "fonk": "alinti", "_capa": None if an_sabit is not None else capa, "_an": an_sabit,
            "p": {"dosya": f"gorsel/gemini/c{n:03d}.png", "kb": [*z, a, b], "satirlar": satirlar, "kaynak": kaynak, "ust": ust, "boyut": boyut}}


def ayet(ar, meal, kaynak, **ek):
    return {"tip": "param", "sablon": "ayet", "p": {"arapca": ar, "meal": meal, "kaynak": kaynak, **ek}}


P = [
    (None, k(1), "kes"),  # 0,5 sn sessiz açılış + başlık sorusu k1 üstünde (kullanıcı 25.12: 2 sn çok uzun)
    ("Bir gün çölde", k(2), "kes"),
    ("Bağırıyorlardı", alinti(3, "Bağırıyorlardı", ["“Muhammed öldürüldü!”"], "", an_sabit=0.9, boyut=96), "kes"),  # ilk 30 sn yazı vurgusu
    ("O gün ne oldu", alinti(4, "O gün", ["O gün ne oldu?"], "", an_sabit=0.05, boyut=96), "kes"),
    ("Sütannesi Efendimiz'i neden", g(5), "kes"),
    # fragman (Onur Naci/MrBeast kuralı: ilk 30 sn'de bölümde ne olacağı); sonraki görsellerin tekrarı bilerek (yakin=True)
    ("Bu bölümde sütannelerin", alinti(37, "Bu bölümde", ["Bu bölümde"], "", an_sabit=0.2, boyut=96), None),
    ("istemediği yetim", dict(alinti(28, "istemediği", ["Yetim bir bebek"], "", an_sabit=0.1, boyut=96), yakin=True), None),
    ("bir sütanneye nasıl", dict(alinti(40, "bir sütanneye", ["Bereket"], "", an_sabit=0.1, boyut=96), yakin=True), None),
    ("çölde yaşanan sırlı", dict(alinti(59, "çölde yaşanan", ["Sırlı bir olay"], "", an_sabit=0.1, boyut=96), yakin=True), None),
    ("süt kardeşliğin", dict(alinti(45, "süt kardeşliğin", ["Süt kardeşlik"], "", an_sabit=0.1, boyut=96), yakin=True), None),
    ("Bunun için birkaç", g(6), None),
    ("Mekke sıcak", g(7), "karar"),
    ("Etrafı çıplak", k(3), None),  # aynı görsel iki kez olmasın; k3 burada yön sorunu yok
    ("Şehre her yıl", g(8), None),
    ("Mekkeli aileler", kart(baslik="Mekke'nin âdeti", alt="çocuklar bir süre çöl kabilelerinin yanında büyürdü", seed=3), "karar"),
    ("Çocuk orada", g(9), None),
    ("Bunun için sütanne", g(11), None),
    ("Sütanneler de belli", k3d("serat"), "karar"),
    ("Aralarında Halîme", g(12), "karar"),
    ("Bu yolculuğu siyer", kart(baslik="Halîme'nin anlatımı", alt="İbn Hişâm, es-Sîre", seed=5), None),
    ("Anlattığına göre o yıl", g(13), None),
    ("Bindiği merkep", g(14), None),
    ("Yanlarındaki devenin", g(15), None),
    ("Halîme'nin kendi sütü", g(16), None),
    ("Kadınlar Mekke'ye varınca", g(17), "karar"),
    ("Peygamber Efendimiz'in babası Abdullah", g(19), None),
    ("Sütanneler ücreti", g(18), None),
    ("Halîme de önce", g(21), None),
    ("Yanındaki kadınların", g(20), None),
    ("Kocasına şöyle", g(22), None),
    ("Hâris de", g(23), None),
    ("Halîme, Hz. Âmine'nin evine", g(24), None),
    ("ve Efendimiz'i kucağına", g(25), None),
    ("Kime sütannelik", g(26), None),
    ("Peki o gece", g(27), "karar"),
    ("başlayınca sütü", k3d("cadir"), "karar"),
    ("Haftalardır ağlayan", g(28), "karar"),
    ("Hâris kalkıp", g(29), None),
    ("Sütü kurumuş", g(30), None),
    ("Karı koca", g(31), None),
    ("Sabah Hâris", g(32), None),
    ("Kafile çöle", g(33), "karar"),
    ("Gelirken herkesi", k(7), None),  # k7: merkep kafilenin önüne geçiyor (k3 yönü tersti)
    ("Yol arkadaşları", g(35), None),
    ("Halîme Evet dedi", g(79), None),  # 8 sn+ sahneler yeni görselle bölündü (25.12)
    ("Benî Sa'd, Hevâzin", g(38), "karar"),
    ("Mekke'nin doğusunda, Evtâs", g(80), None),
    ("Kıtlık orada da", g(39), None),
    ("onun koyunları tok", k(4), "kes"),
    ("Komşuların koyunları", g(41), "kes"),
    ("Komşular çobanlarına", g(42), None),
    ("Aynı yerde otlayan", g(43), None),
    ("Efendimiz bu çadırlarda", g(46), "karar"),
    ("Kaynaklar üç ad", g(45), None),
    ("Şeymâ'nın, Efendimiz'in", g(44), None),
    ("Süt bağı, İslam'da", g(47), "karar"),
    ("Kur'an onu", g(48), None),
    ("Size şunlarla", ayet("وَأُمَّهَاتُكُمُ اللَّاتِي أَرْضَعْنَكُمْ وَأَخَوَاتُكُمْ مِنَ الرَّضَاعَةِ",
                         "“Size şunlarla evlenmek haram kılındı: … sizi emziren sütanneleriniz, süt kız kardeşleriniz…”", "Nisâ Sûresi, 23'ten"), "karar"),
    ("Peygamber Efendimiz de bu bağı", kart(baslik="Süt kardeşliği", alt="nesep bağı gibi", seed=9), "karar"),
    ("Nesep sebebiyle", ayet("يَحْرُمُ مِنَ الرَّضَاعِ مَا يَحْرُمُ مِنَ النَّسَبِ", "“Nesep sebebiyle haram olan, süt sebebiyle de haram olur.”", "Buhârî, Şehâdât 7"), "karar"),
    ("Peki iki yıl", kart(baslik="İki yıl sonra", alt="Benî Sa'd yurdu · Mekke", seed=11), "karar"),
    ("Mekke'de Hz. Âmine", g(49), "karar"),
    ("Eşini kaybetmişti", g(50), None),
    ("Halîme, Efendimiz'i iki yıl", g(51), None),
    ("Halîme ve Hâris, Efendimiz'i alıp", k3d("serat2"), "karar"),
    ("Ama Halîme, o iki", g(52), "karar"),
    ("Siyer kaynaklarına göre Mekke'deki", g(55), None),
    ("Efendimiz'in bir süre daha", g(54), None),
    ("Bir anne için", g(56), None),
    ("Hz. Âmine izin verdi", k(6), "kes"),
    ("Ama bu kez", kart(baslik="Ama bu kez…", alt="Serât vadisi", seed=11), "kes"),
    ("Efendimiz artık yürüyor", g(58), "karar"),
    ("Bir gün olan şeyi", kart(baslik="Sahîh-i Müslim", alt="Enes bin Mâlik anlatıyor", seed=13), "karar"),
    ("Resûlullah oyun", alinti(59, "Resûlullah oyun", ["“Resûlullah oyun arkadaşlarıyla birlikteyken", "Cebrâil geldi…”"], "Müslim, Îmân 261", an_sabit=0.3), "karar"),
    ("Onu tutup", k(5), "kes"),
    ("Kalbini çıkardı", kart(baslik="“…Bu, şeytanın senden payıdır…”", alt="Müslim, Îmân 261", boyut=84, seed=13), "kes"),
    ("Sonra kalbi altın", alinti(61, "Sonra kalbi", ["“…kalbi altın bir leğende Zemzem suyuyla yıkadı,", "birleştirip yerine koydu.”"], "Müslim, Îmân 261", an_sabit=0.3), "kes"),
    ("Çocuklar koşarak", alinti(62, "Çocuklar koşarak", ["“Çocuklar koşarak sütannesine gittiler", "ve ‘Muhammed öldürüldü!’ dediler.”"], "Müslim, Îmân 261", an_sabit=0.3), None),
    ("Enes bin Mâlik şunu", kart(baslik="Enes bin Mâlik", alt="Peygamber Efendimiz'e on yıl hizmet eden sahabi", seed=13), "karar"),
    ("Ben o iğnenin", kart(baslik="“Ben o iğnenin izini göğsünde görürdüm.”", alt="Enes bin Mâlik · Müslim, Îmân 261", boyut=84, seed=13), "karar"),
    ("Siyer kaynaklarına göre koşarak", g(63), "karar"),
    ("Efendimiz'i ayakta", g(64), None),
    ("Âlimler hadisteki", g(66), "karar"),
    ("Allah bu yeri", kart(baslik="“Şeytanın payı”", alt="âlimlerin açıklaması", seed=15), None),
    ("Sahih kaynaklara göre Efendimiz'in kalbi", g(65), "karar"),
    ("Halîme ile Hâris çok", g(67), "karar"),
    ("Efendimiz'in başına bir şey", g(81), None),
    ("Efendimiz o sırada", kart(baslik="4–5 yaş", alt="Mekke'ye dönüş", seed=17), None),
    ("Siyer kaynakları Mekke'deki", g(68), None),  # yeni c068 (nur, arkadan)
    ("Hz. Âmine şaşırdı", g(69), None),
    ("Halîme önce açık", g(82), None),
    ("Hz. Âmine üsteleyince", g(53), None),
    ("Hz. Âmine sordu", g(71), None),
    ("Hz. Âmine'nin cevabı", g(72), None),
    ("Benim oğlumun büyük", g(83), None),
    ("Şimdi baştaki", kart(baslik="Neden annesinden ayrı büyüdü?", boyut=84, seed=19), "karar"),
    ("Peygamber Efendimiz'in annesinden ayrı", kart(baslik="1 · Mekke'nin âdeti", alt="sütanne", seed=19), None),
    ("Bu ayrılığın uzaması", kart(baslik="2 · Halîme'nin isteği", alt="Hz. Âmine'nin izni", seed=19), None),
    ("Göğsünün yarıldığı", kart(baslik="3 · O gün", alt="ayrılık bitti, Efendimiz annesine döndü", seed=19), None),
    ("Efendimiz, büyüdüğü", g(10), "karar"),
    ("Yıllar sonra Huneyn", g(73), None),
    ("Esirlerinin geri", g(74), None),
    ("Siyer kaynaklarına göre heyettekiler", kart(baslik="Süt bağı", alt="heyet bu bağı hatırlattı", seed=21), None),
    ("Sahîh-i Buhârî'ye göre", kart(baslik="Esirler geri verildi", alt="Buhârî, Vekâlet 7", seed=21), None),
    ("Esirler ailelerine", g(75), None),
    ("Efendimiz artık annesinin", g(76), "karar"),
    ("Bu bölümde sizi", kart(baslik="Sizi en çok hangi an etkiledi?", alt="yorumlara yazın", seed=31, boyut=84), None),
    ("Bir sonraki bölümde", g(77), None),
    ("Nur Yolu'nda buluşmak", g(84), None),
]

sahneler, T = [], {}
for i, (cap, s, gec) in enumerate(P):
    if cap is None:
        bas = 0.0
    elif i and P[i - 1][0] == cap:  # aynı cümlede ikinci sahne: sessiz açılış bitince
        bas = 2.0
    else:
        bas = round(max(bul(cap) - 0.15, 0), 2)
    T.setdefault(cap, bas)
    s = dict(s, bas=bas, altyazi=False)
    s["gecis"] = "kes" if i == 0 else "yumusak"  # kullanıcı: kes/karar sert
    if s.get("fonk") == "alinti":
        c_, a_ = s.pop("_capa"), s.pop("_an")
        s["p"]["an"] = a_ if a_ is not None else round(bul(c_, False) - bas - 0.1, 2)
    sahneler.append(s)
for a, b in zip(sahneler, sahneler[1:]):
    a["son"] = b["bas"]
# iki yazılı sahne arka arkaya: yeni yazı geçiş (0,8 sn) bitince çıksın (kullanıcı 25.12: yazılar üst üste biniyordu)
yazili = lambda s: s.get("fonk") in ("alinti", "kart") or s.get("tip") == "param"
for a, b in zip(sahneler, sahneler[1:]):
    if yazili(a) and b.get("gecis") == "yumusak":
        if b.get("fonk") == "alinti":
            b["p"]["an"] = max(b["p"]["an"], 0.85)
        elif b.get("fonk") == "kart":
            b["p"]["gec"] = 0.8
sahneler[-1]["son"] = SURE

# denetim: süre, tekrar, yasaklı görsel, klip uzunluğu, girişte en çok 4 sn'de bir kare değişimi
kull = []
KISA = {"O gün ne oldu"}  # kullanıcı isteği: 1,5 sn
for s, (cap, *_x) in zip(sahneler, P):
    d = s["son"] - s["bas"]
    f = s.get("dosya") or s.get("p", {}).get("dosya")
    if f:
        assert os.path.exists(os.path.join(K, f)), f
        if (s["tip"] != "klip" or "klip-30" in f) and not s.get("yakin"):
            kull.append(f)
    if s["tip"] == "klip":
        kd = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(K, f)], capture_output=True, text=True).stdout.strip())
        if f.endswith("k4.mp4"):
            kd = 5.0  # 5,1 sn'den sonra Halîme başını çeviriyor (yüz)
        assert d + 0.3 <= kd + 0.12, (cap, d, kd)
    assert d > 1.7 or cap in KISA, (cap, d)
    if s["bas"] < 27:
        assert d <= 4.05, ("giriş", cap, d)
    if d > 10.5:
        print("uzun:", cap, round(d, 1))
assert len(kull) == len(set(kull)), [x for x in kull if kull.count(x) > 1]
no = {int(x[-7:-4]) for x in kull if "gorsel/gemini/c" in x}
assert not no & YASAK, no & YASAK
print("kullanılmayan:", sorted(set(range(1, 78)) - YASAK - no))

# ---- fon + efekt, 44.1 kHz mono. Ayet/hadis alıntısında müzik yok.
SR = 44100
N = int(SURE * SR) + SR
tt = np.arange(N) / SR
KUT = os.path.join(K, "..", "..", "ses-kutuphanesi")
pad = np.zeros(N)  # Mi minör (B1 Re, B2 La minör)
for f, a in ((82.41, .4), (123.47, .4), (164.81, .3), (196.0, .16), (246.94, .12), (329.63, .06)):
    pad += a * np.sin(2 * np.pi * f * tt + 0.25 * np.sin(2 * np.pi * 0.06 * tt + f)) * (0.72 + 0.28 * np.sin(2 * np.pi * 0.04 * tt + f))
pad = sosfilt(butter(2, 800, "lp", fs=SR, output="sos"), pad)
pad /= np.abs(pad).max() + 1e-9
SESSIZ = [("Size şunlarla", "Peygamber Efendimiz de bu bağı"), ("Nesep sebebiyle", "Peki iki yıl"), ("Resûlullah oyun", "Siyer kaynaklarına göre koşarak")]
env = np.ones(N)
for a, b in SESSIZ:
    env = np.minimum(env, 1 - np.clip((tt - T[a] + 1.5) / 1.5, 0, 1) * np.clip((T[b] + .5 - tt) / 1.5, 0, 1))
env *= np.clip(tt / 2.5, 0, 1)
fon = pad * 0.028 * env


def sfx(ad):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(KUT, ad + ".mp3"), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<i2").astype(np.float32) / 32768
    return x / (np.abs(x).max() + 1e-9)


def ekle(t0, sig):
    i = int(max(t0, 0) * SR); n = min(len(sig), N - i)
    fon[i:i + n] += sig[:n]


SEV = {"vurgu": 0.26, "olay": 0.17, "hafif": 0.10, "uzak": 0.035}


def koy(ad, t0, sev="hafif", fade=0.4):
    x = sfx(ad) * SEV[sev]
    n = int(fade * SR); x[-n:] *= np.linspace(1, 0, n)
    ekle(t0, x)


def ambiyans(ad, a, b, gen):
    a, b = (T[a] if isinstance(a, str) else a), (T[b] if b else SURE - 2)
    x = sfx(ad); f = int(1.0 * SR)
    y = x.copy()
    while len(y) < (b - a) * SR:
        r = np.linspace(0, 1, f)
        y = np.concatenate([y[:-f], y[-f:] * (1 - r) + x[:f] * r, x[f:]])
    y = y[:int((b - a) * SR)] * gen
    f = min(int(1.5 * SR), len(y) // 2); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    ekle(a, y)


R, G = "col_ruzgari", "gece_col"
ambiyans(R, 0.0, "Mekke sıcak", 0.06)          # sessiz açılış: rüzgâr
koy("deve_suru", 0.2, "uzak")                   # uzakta deve sürüsü, kısık (kullanıcı: çok yüksekti)
koy("kalabalik", T["Bir gün çölde"] + 1.0)
koy("vurgu_gizem", T["O gün ne oldu"])
koy("deve_suru", T["Sütannesi Efendimiz'i neden"], "uzak")
koy("vurgu_yukselen_darbe", T["Mekke sıcak"] - 2.6, "olay")
ambiyans(R, "Mekke sıcak", "Kadınlar Mekke'ye varınca", 0.035)
koy("kalabalik", T["Şehre her yıl"])
koy("deve_suru", T["Sütanneler de belli"])
koy("vurgu_huzun", T["Bindiği merkep"])
koy("kalabalik", T["Kadınlar Mekke'ye varınca"])
koy("vurgu_ilahi_isik", T["ve Efendimiz'i kucağına"])
ambiyans(G, "Peki o gece", "Kafile çöle", 0.045)
koy("vurgu_gizem", T["Peki o gece"])
koy("vurgu_ilahi_isik", T["başlayınca sütü"] + 2.5)
ambiyans(R, "Kafile çöle", "Size şunlarla", 0.035)
koy("deve_suru", T["Kafile çöle"])
koy("vurgu_huzun", T["Kıtlık orada da"])
koy("vurgu_gizem", T["Peki iki yıl"])
ambiyans(R, "Mekke'de Hz. Âmine", "Size şunlarla" if False else "Bir gün olan şeyi", 0.03)
koy("vurgu_huzun", T["Eşini kaybetmişti"])
koy("deve_suru", T["Halîme ve Hâris, Efendimiz'i alıp"])
koy("kalabalik", T["Siyer kaynaklarına göre Mekke'deki"])
koy("vurgu_ilahi_isik", T["Onu tutup"])
koy("vurgu_darbe_uzun", T["Siyer kaynaklarına göre koşarak"], "olay")
ambiyans(G, "Halîme ile Hâris çok", "Şimdi baştaki", 0.04)
koy("vurgu_ilahi_isik", T["Hz. Âmine'nin cevabı"] + 1.0)
koy("vurgu_yukselen_darbe", T["Şimdi baştaki"] - 2.6, "olay")
ambiyans(R, "Efendimiz, büyüdüğü", None, 0.035)
koy("kalabalik", T["Yıllar sonra Huneyn"])
koy("vurgu_huzun", T["Efendimiz artık annesinin"])
koy("vurgu_yukselen_darbe", T["Bir sonraki bölümde"] - 2.6, "olay")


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
json.dump({"ad": "nur_yolu_b03", "ses": "ses.mp3", "kelimeler": "ses.json", "fon": "fon.mp3", "fon_db": 5, "ses_db": 11.5, "doygunluk": 1.1, "olcek": 4 / 3, "kamera": 2,
           "altyazi": {"acik": False}, "sure": SURE, "sahneler": sahneler}, open(os.path.join(K, "plan.json"), "w"), ensure_ascii=False, indent=1)
print(len(sahneler), "sahne;", len(no), "görsel;", sum(s["tip"] == "klip" for s in sahneler), "klip")
