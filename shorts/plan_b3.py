#!/usr/bin/env python3
"""3. bölümden (Çöldeki Yıllar) kesilen Shorts'lar s22–s29. Kullanım: python3 shorts/plan_b3.py [--kapak] [ad ...]
Yeni ses yok. Her cümleye, B3 planında o anda ekranda olan Gemini görseli verilir (görsel olmayan anlarda en yakın kullanılmamış görsel).
Kurallar: 30–50 sn, ilk cümle kısa ve olayla başlar, 0,5 sn görüntü + ortam sesiyle açılır, ilk kare = kapak, soru ilk kareden ekranda, sonda TAMAMI 3. BÖLÜMDE (25.12.2026, shorts-izlenme-kurallari.md)."""
import json, os, re, sys
import plan_b1 as o
from plan_b2 import soru, kay, PLAN
o.ANA = "yatay/b03"
B3 = os.path.join(o.K, "yatay/b03/")
_kaynak = o.kaynak
o.kaynak = lambda n: B3 + "gorsel/gemini/" + n.split("@")[0] + ".png" if n[0] == "c" else _kaynak(n)

W = [w for w in json.load(open(B3 + "ses.json", encoding="utf-8"))["words"] if w.get("type", "word") == "word"]
CUM, s = [], []  # cümleler: (baş, son, metin); "Hz." cümle sonu sayılmaz
for w in W:
    s.append(w)
    if re.search(r'[.?!:]["”]?$', w["text"]) and w["text"] != "Hz.":
        CUM.append((s[0]["start"], s[-1]["end"], " ".join(x["text"] for x in s))); s = []
_C = []  # tek kelimelik cümle ('"Hayır.') sonrakiyle birleşir: zamanla ilk iki kelimeyle eşler
for c in CUM:
    if _C and len(_C[-1][2].split()) < 2:
        p = _C.pop(); c = (p[0], c[1], p[2] + " " + c[2])
    _C.append(c)
CUM = _C
GOR = [(x["bas"], x["son"], os.path.basename(x["dosya"])[:-4]) for x in json.load(open(B3 + "plan.json", encoding="utf-8"))["sahneler"]
       if x.get("tip") == "gorsel" and "gemini" in x.get("dosya", "")]

KAY = {"Resûlullah oyun": ("Müslim, Îmân 261", 1), "Size şunlarla": ("Nisâ Sûresi, 23", 0), "Ne-sep sebebiyle": ("Buhârî, Şehâdât 7", 0),
       "Sahîh-i Buhârî'ye göre": ("Buhârî", 0)}
L = {  # ad: (baş sn, son sn, soru, kapak)
 "s22-cebrail": (317.7, 355.0, ("ÇOCUKLAR NEDEN", "KORKUP KOŞTU?")),
 "s23-amine-cevap": (382.5, 427.3, ("HZ. ÂMİNE", "NE CEVAP VERDİ?")),
 "s24-o-gece": (149.8, 188.5, ("O GECE", "NE DEĞİŞTİ?")),
 "s25-sutanneler": (99.6, 133.1, ("NEDEN KİMSE", "ALMAK İSTEMEDİ?")),
 "s26-hevazin": (448.0, 478.6, ("SÜT KARDEŞLERİNİ", "UNUTTU MU?")),
 "s27-vermedi": (274.8, 304.7, ("HALÎME NEDEN", "GERİ VERMEDİ?")),
 "s28-sut-bagi": (216.5, 253.1, ("SÜT KARDEŞLİK", "NE KADAR ÖNEMLİ?")),
 "s29-koyunlar": (197.3, 229.3, ("KOYUNLAR NEDEN", "TOK DÖNERDİ?")),
}
ILK = {"s22-cebrail": "c003"}  # ilk kare = başlıktaki an (koşan çocuklar), ses kapalı da anlaşılsın
EF = [["col_ruzgari", 0, -1, "ortam"], ["vurgu_gizem", 1, 0, "hafif"]]
o.P, o.KADRAJ = {}, {}
for ad, (a, b, sr) in L.items():
    cs = [c for c in CUM if c[0] >= a and c[1] <= b]
    kul, sahne = ([ILK[ad]] if ad in ILK else []), []
    for i, (t0, t1, m) in enumerate(cs):
        orta = (t0 + t1) / 2
        aday = sorted(GOR, key=lambda g: 0 if g[0] <= orta < g[1] else min(abs(g[0] - orta), abs(g[1] - orta)))
        if i == 0 and ad in ILK:
            g = ILK[ad]
        else:
            g = next(x[2] for x in aday if x[2] not in kul); kul.append(g)
        ek = soru(*sr) if i == 0 else {}
        for k, (kaynak, j) in KAY.items():
            if m.startswith(k) and i:
                ek = kay(kaynak)
        if i == len(cs) - 1:  # MrBeast kuralı: sonda tek kısa çağrı (bölüme yönlendirme)
            ek = {"yazi": ek.get("yazi", []) + [{"metin": "TAMAMI", "y": 330, "boy": 150, "an": 1}, {"metin": "3. BÖLÜMDE", "y": 518, "boy": 140, "an": 1, "renk": "sari"}]}
        sahne.append((m, g, ek))
    o.KADRAJ[ad] = {g: (.5, 1, .5) for g in kul}
    o.P[ad] = dict(kesim=[[cs[0][0], cs[-1][1]]], sahne=sahne, efekt=EF, kapak=(kul[0], list(sr)), plan=PLAN, bas=0.5)
    sure = cs[-1][1] - cs[0][0] + 1
    assert 28 <= sure <= 52, (ad, sure)

if __name__ == "__main__":
    for ad in [x for x in sys.argv[1:] if x[0] != "-"] or o.P:
        o.kapak(ad) if "--kapak" in sys.argv else o.yap(ad)
