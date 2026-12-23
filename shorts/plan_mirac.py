#!/usr/bin/env python3
"""Miraç özel bölümünden kesilen Shorts'ların planı (s17–s21). Kullanım: python3 shorts/plan_mirac.py [--kapak] [ad ...]
Araç plan_b1.py ile aynı; soru yazısı plan_b2.py'den. Yeni ses yok. Kullanıcı kuralı (23.12.2026): anlatım ilk karede başlamaz, 1 sn görüntü + ortam sesi."""
import sys
import plan_b1 as o
from plan_b1 import yazi
from plan_b2 import soru, kay, PLAN
o.ANA = "yatay/ozel-mirac"
klip = lambda ad, cx, ofset=0: {"tip": "klip", "ad": ad, "kaynak": f"yatay/ozel-mirac/klip-30/{ad}.mp4", "ofset": ofset, "kadraj": [cx, 1, .5]}
gok = lambda n, *ad: {"yazi": [{"metin": f"{n}. GÖK", "y": 300, "boy": 170, "an": 0, "renk": "sari"}] + [{"metin": a, "y": 510 + 130 * i, "boy": 110, "an": .3} for i, a in enumerate(ad)]}

o.KADRAJ = {a: {g: cx if isinstance(cx, tuple) else (cx, 1, .5) for g, cx in d.items()} for a, d in {
 "s17-sabah": {"m01": .55, "m02": .53, "m08": .5, "m03": .42, "m32": .45, "m29": .43, "m04": .57, "m16": .5, "m39": .5},
 "s18-namaz": {"m23": .5, "m18": .5, "m48": .5, "m24": .45, "m37": .5, "m25": .52, "m43": .6, "m27": .36, "m22": .5, "m47": .52, "m38": .55, "m16": .5, "m08": .5},
 "s19-kapilar": {"m18": .5, "m48": .5, "m25": .52, "m43": .6, "m17": .28, "m12": .5, "m47": (.52, 1.3, .33), "m20": .5, "m09@gok": (.3, 1.7, .25), "m14@gok": (.55, 1.8, .15), "m16": (.5, 1.4, .3), "m19": .52, "m49": .36},
 "s20-mescid": {"m13": .47, "m29": .43, "m28": .62, "m40": .66, "m44": .5, "m12": .5, "m30": .62, "m31": .5, "m32": .45, "m45": .4},
 "s21-siddik": {"m33": .5, "m46": .4, "m34": .5, "m10": .45, "m25": .52, "m35": .5, "m52": .36, "m14": .45, "m39": .5},
}.items()}
o.P = {
 "s17-sabah": dict(kesim=[[0.0, 34.68]], sahne=[
  ("O sabah Kâbe'nin yanında bir haber yayıldı.", klip("k01", .66), soru("O SABAH", "NE OLDU?")),
  ("Kimi alayla el çırptı.", "m01", {}),
  ("Kimi hayretle ellerini başına koydu.", "m02", {}),
  ("Peygamber Efendimiz, bir gecede Mekke'den Kudüs'e götürüldüğünü söylemişti.", "m08", {}),
  ("Kervanların yaklaşık bir ayda gittiği bir yol.", "m03", {}),
  ("Kureyş inanmadı. İçlerinde Kudüs'teki mescidi görmüş olanlar vardı.", "m32", {}),
  ("Madem gittin, dediler, bize orayı anlat.", "m29", {}),
  ("Şimdi herkes cevabı bekliyordu.", "m04", {}),
  ("O gece gerçekten ne olmuştu?", "m16", {}),
  ("Peygamber Efendimiz kimlerle karşılaşmıştı?", klip("k07", .5), {}),
  ("Ve o geceden bize hangi hediye kaldı?", "m39", {"yazi": [{"metin": "CEVABI", "y": 330, "boy": 150, "an": 1}, {"metin": "MİRAÇ ÖZEL'DE", "y": 518, "boy": 140, "an": 1, "renk": "sari"}]})],
  efekt=[["kalabalik", 0, -1, "olay"], ["vurgu_darbe_uzun", 3, 0, "hafif"], ["deve_suru", 4, 0, "hafif"], ["kalabalik", 6, 0, "hafif"], ["col_ruzgari", 7, 0, "ortam"], ["vurgu_gizem", 8, 0, "hafif"], ["vurgu_ilahi_isik", 9, 0, "hafif"]],
  kapak=("m02", ["O SABAH", "NE OLDU?"])),
 "s18-namaz": dict(kesim=[[234.30, 258.90], [262.18, 289.68]], sahne=[
  ("O gece bir emir verildi.", klip("k06", .5, 1), soru("50 VAKİT", "NASIL 5 OLDU?")),
  ("Günde elli vakit namaz.", "m23", {}),
  ("Dönüşte Hz. Mûsâ sordu: Rabbin ümmetine neyi farz kıldı?", "m18", {}),
  ("Elli vakit namaz.", "m48", {}),
  ("Hz. Mûsâ insanları tanıyordu.", "m24", {}),
  ("Ümmetin buna güç yetiremez, dedi. Rabbine dön ve hafifletmesini iste.", "m37", {}),
  ("Peygamber Efendimiz döndü. Sayı azaldı.", "m25", {}),
  ("Hz. Mûsâ yine aynı sözü söyledi.", "m43", {}),
  ("Böylece gidip geldi, ta ki beş vakit kalana kadar.", "m27", yazi("5 VAKİT", 330, 220, an="beş", renk="sari")),
  ("Ve o söz bildirildi.", "m22", {}),
  ("Onlar beştir ve onlar ellidir. Benim katımda söz değişmez.", "m47", kay("Buhârî, Salât 1")),
  ("Sayısı beş. Sevabı elli.", "m38", {}),
  ("Hz. Mûsâ bir kez daha dönmesini istedi.", "m16", {}),
  ("Ama Peygamber Efendimiz, artık Rabbimden utandım, dedi.", "m08", {}),
  ("Beş vakit namaz, işte o gece farz kılındı.", klip("k10", .5), {})],
  efekt=[["vurgu_ilahi_isik", 0, -1, "olay"], ["mesale", 1, 0, "ortam"], ["vurgu_gizem", 2, 0, "hafif"], ["col_ruzgari", 4, 0, "hafif"], ["vurgu_ilahi_isik", 6, 0, "hafif"], ["mesale", 8, 0, "ortam"], ["vurgu_darbe", 8, "beş", "hafif"], ["vurgu_ilahi_isik", 12, 0, "hafif"], ["gece_col", 13, 0, "ortam"]],
  kapak=("m23", ["50 VAKİT NASIL", "5 OLDU?"])),
 "s19-kapilar": dict(kesim=[[144.60, 191.64]], sahne=[
  ("Göğün ilk kapısına geldiler.", klip("k07", .5), soru("YEDİ KAT GÖKTE", "KİMLER VARDI?")),
  ("İçeriden bir ses sordu: Kim o?", "m18", {}),
  ("Cebrâil, dedi. Yanındaki kim? Muhammed.", "m48", {}),
  ("Ona davet gönderildi mi? Evet.", "m25", {}),
  ("Ve kapı, hoş geldin sözleriyle açıldı.", "m43", {}),
  ("Her kapıda aynı soru soruldu.", "m17", {}),
  ("Her kapının ardında bir peygamber vardı.", "m12", {}),
  ("Birinci gökte Hz. Âdem.", "m47", gok(1, "HZ. ÂDEM")),
  ("İkincisinde Hz. Îsâ ile Hz. Yahyâ.", "m20", gok(2, "HZ. ÎSÂ", "HZ. YAHYÂ")),
  ("Üçüncüsünde Hz. Yûsuf.", "m09@gok", gok(3, "HZ. YÛSUF")),
  ("Dördüncüsünde Hz. İdrîs.", klip("k08", .6), gok(4, "HZ. İDRÎS")),
  ("Beşincisinde Hz. Hârûn.", "m14@gok", gok(5, "HZ. HÂRÛN")),
  ("Altıncısında Hz. Mûsâ.", "m16", gok(6, "HZ. MÛSÂ")),
  ("Ve yedincisinde Hz. İbrâhim.", klip("k06", .5, 1), gok(7, "HZ. İBRÂHİM")),
  ("Mekke'de kavminin yalanladığı Peygamber Efendimiz'i,", "m19", {}),
  ("göklerde peygamberler hoş geldin diyerek karşılıyordu.", "m49", kay("Müslim, Îmân 259"))],
  efekt=[["vurgu_ilahi_isik", 0, -1, "olay"], ["vurgu_gizem", 1, 0, "hafif"], ["vurgu_ilahi_isik", 4, 0, "hafif"], ["vurgu_ilahi_isik", 7, 0, "hafif"], ["vurgu_ilahi_isik", 10, 0, "hafif"], ["vurgu_ilahi_isik", 13, 0, "hafif"], ["gece_col", 14, 0, "ortam"], ["vurgu_ilahi_isik", 15, 0, "hafif"]],
  kapak=("m18", ["YEDİ KAT GÖKTE", "KİMLER VARDI?"])),
 "s20-mescid": dict(kesim=[[16.10, 23.86], [300.56, 334.44]], sahne=[
  ("Kureyş inanmadı.", klip("k09", .3), soru("KUDÜS'Ü NASIL", "ANLATTI?")),
  ("İçlerinde Kudüs'teki mescidi görmüş olanlar vardı.", "m13", {}),
  ("Madem gittin, dediler, bize orayı anlat.", "m29", {}),
  ("Gece girdiğiniz bir yapının her ayrıntısını hatırlar mıydınız?", "m28", {}),
  ("Kureyş, onun aklında tutmadığı şeyleri soruyordu.", "m40", {}),
  ("Müslim'deki hadiste, o an, daha önce hiç yaşamadığı kadar ağır bir sıkıntıya düştüğünü söyler.", "m44", {}),
  ("Sonra olanı da kendisi anlatır.", "m12", {}),
  ("Kureyş beni yalanlayınca Hicr'de ayağa kalktım.", "m30", {}),
  ("Allah bana Beytülmakdis'i gösterdi.", "m31", {}),
  ("Ona bakarak özelliklerini onlara anlatmaya başladım.", klip("k05", .5), kay("Müslim, Îmân 278")),
  ("Mescidi görmüş olanlar, tarifin doğru olduğunu söyledi.", "m32", {}),
  ("Ama inanmak istemeyenler yine inanmadı.", "m45", {})],
  efekt=[["kalabalik", 0, -1, "olay"], ["vurgu_gizem", 1, 0, "hafif"], ["kalabalik", 2, 0, "hafif"], ["mesale", 3, 0, "ortam"], ["vurgu_huzun", 5, 0, "hafif"], ["vurgu_ilahi_isik", 8, 0, "olay"], ["gece_col", 9, 0, "ortam"], ["kalabalik", 10, 0, "hafif"], ["col_ruzgari", 11, 0, "hafif"]],
  kapak=("m31", ["KUDÜS'Ü NASIL", "ANLATTI?"])),
 "s21-siddik": dict(kesim=[[334.86, 365.42]], sahne=[
  ("Bazıları koşup Hz. Ebû Bekir'e gitti.", "m33", soru("HZ. EBÛ BEKİR", "NE CEVAP VERDİ?")),
  ("Arkadaşın bir gecede Kudüs'e gidip döndüğünü söylüyor, dediler.", "m46", {}),
  ("Siyer kaynaklarında aktarılan cevabı, tarihe geçti.", "m34", kay("İbn Hişâm, es-Sîre")),
  ("O söylediyse, doğrudur.", "m10", yazi("DOĞRUDUR", 330, 200, an="doğrudur", renk="sari")),
  ("Çünkü o, Peygamber Efendimiz'e gökten haber geldiğine zaten inanıyordu.", "m25", {}),
  ("Bu yüzden es-Sıddîk diye anıldı.", "m35", yazi("ES-SIDDÎK", 330, 200, an="es-Sıddîk", renk="sari")),
  ("Yani, tereddütsüz doğrulayan.", "m52", {}),
  ("O geceyi Hz. Ebû Bekir de görmemişti.", "m14", {}),
  ("Tıpkı bizim gibi. Görmeden inandı.", "m39", {})],
  efekt=[["ordu_yuruyus", 0, -1, "hafif"], ["col_ruzgari", 0, -1, "hafif"], ["kalabalik", 1, 0, "hafif"], ["vurgu_gizem", 2, 0, "hafif"], ["vurgu_darbe_uzun", 3, "doğrudur", "olay"], ["vurgu_ilahi_isik", 4, 0, "hafif"], ["vurgu_ilahi_isik", 5, "es-Sıddîk", "hafif"], ["gece_col", 7, 0, "ortam"]],
  kapak=("m34", ["HZ. EBÛ BEKİR", "NE CEVAP VERDİ?"])),
}
for p in o.P.values():
    p.update(plan=PLAN, bas=1.0)

if __name__ == "__main__":
    for ad in [a for a in sys.argv[1:] if a[0] != "-"] or o.P:
        o.kapak(ad) if "--kapak" in sys.argv else o.yap(ad)
