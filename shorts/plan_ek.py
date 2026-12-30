#!/usr/bin/env python3
"""Dört yatay videonun Shorts'ta kullanılmamış yerlerinden kesilenler (s30–s35). Kullanım: python3 shorts/plan_ek.py [--kapak] [ad ...]
Araç plan_b1.py ile aynı; yeni ses yok. 0,5 sn görüntü + ortam sesiyle açılır, soru ilk kareden ekranda, sonda bölüme yönlendirme."""
import os, sys
import plan_b1 as o
from plan_b1 import ar
from plan_b2 import soru, kay, PLAN
_kaynak = o.kaynak
o.kaynak = lambda n: os.path.join(o.K, "yatay/b03/gorsel/gemini", n + ".png") if n[0] == "c" else _kaynak(n)
klip = lambda kl, ad, cx, ofset=0: {"tip": "klip", "ad": ad, "kaynak": f"yatay/{kl}/klip-30/{ad}.mp4", "ofset": ofset, "kadraj": [cx, 1, .5]}
son = lambda a, b: {"yazi": [{"metin": a, "y": 330, "boy": 150, "an": .8}, {"metin": b, "y": 518, "boy": 140, "an": .8, "renk": "sari"}]}
B1 = lambda m: {"kaynak": "yatay/b01", "metin": m}
VEFAT = "Abdullah, Şam yönüne giden bir ticaret yolculuğundan dönerken hastalandı. Medine'de, akrabaları Neccâroğullarının yanında kaldı. Ve orada vefat etti. Henüz çok gençti; yaşı hakkında kaynaklarda farklı rivayetler vardır."

o.KADRAJ = {a: {g: cx if isinstance(cx, tuple) else (cx, 1, .5) for g, cx in d.items()} for a, d in {
 "s30-dede": {"h062": .42, "h123": .49, "h124": .5, "h125": .5, "h126": .42, "h127": .66, "h128": .37, "h129": .5, "m05": .38, "h130": .52},
 "s31-abdullah": {"g67": .42, "g21": .48, "h003": .7, "g20": .55, "h005": .42, "g06": .46},
 "s32-halime": {"c011": .62, "c012": .5, "c032": .52, "c038": .27, "c013": .62, "c014": .47, "c015": .3, "c016": .4, "c031": .38, "c017": .42, "c033": .4, "c036": .45},
 "s33-dua": {"h136": .42, "h045": .65, "h134": .5, "h039": .48, "h043": .3, "h137": .42, "m25": .6, "m03": .5, "h044": .35, "m47": .52, "h135": .5, "h045@sol": .22},
 "s34-isra": {"m05": .35, "m06": .38, "m07": .17, "m08": .5, "m10": .5, "m11": .62, "m13": .47, "m12": .5, "m15": .48, "m15@sut": (.7, 1.4, .55), "m41": .42},
 "s35-sidre": {"m17": .28, "m18": .5, "m25": .6, "m20": .5, "m43": .6, "m48": .5, "m21": .52, "m14": .45, "m22": .55, "m16": .5, "m39": .5},
}.items()}
o.P = {
 "s30-dede": dict(ana="yatay/b02", kesim=[[426.14, 466.38]], sahne=[
  ("Hz. Âmine, kayınpederi Abdülmuttalib'e haber gönderdi.", "h062", soru("DEDESİ ONU", "NASIL KORUDU?")),
  ("Bir torunu olmuştu. Abdülmuttalib'i hatırlayalım.", "h123", {}),
  ("Zemzem'i yeniden bulan adam.", "h124", {}),
  ("Oğlu Abdullah'ı kurban etmemek için yüz deve veren baba.", "h125", {}),
  ("Sonra o oğlunu, gurbette kaybeden baba.", "h126", {}),
  ("Şimdi Abdullah'ın emaneti dünyaya gelmişti.", "h127", {}),
  ("Abdülmuttalib geldi. Torununu gördü.", "h128", {}),
  ("Kaynaklar, o an neler hissettiğini bize yazmaz.", klip("b02", "k6", .55), {}),
  ("Ama ona yıllar boyunca nasıl sahip çıktığını anlatır.", "h129", {}),
  ("Annesi vefat ettiğinde, onu yanına alan dedesi olacaktı.", "m05", {}),
  ("Kureyş'in büyükleriyle toplantı yaparken bile, torununu yanında oturtacaktı.", "h130", son("TAMAMI", "2. BÖLÜMDE"))],
  efekt=[["gece_col", 0, -.5, "ortam"], ["su_fiskirma", 2, 0, "hafif"], ["deve_suru", 3, 0, "hafif"], ["vurgu_huzun", 4, 0, "hafif"], ["vurgu_ilahi_isik", 6, 0, "hafif"], ["vurgu_huzun", 9, 0, "hafif"]],
  kapak=("h129", ["DEDESİ ONU", "NASIL KORUDU?"])),
 "s31-abdullah": dict(ana="yatay/b02", kesim=[[0.0, 2.64], B1(VEFAT), [10.58, 16.42], [622.57, 628.33]], sahne=[
  ("Bu evin kapısında bekleyen bir baba yoktu.", klip("b02", "k1", .47), soru("BABASI NASIL", "VEFAT ETTİ?")),
  ("Abdullah, Şam yönüne giden bir ticaret yolculuğundan dönerken hastalandı.", "g67", {}),
  ("Medine'de, akrabaları Neccâroğullarının yanında kaldı.", "g21", {}),
  ("Ve orada vefat etti.", "h003", {}),
  ("Henüz çok gençti; yaşı hakkında kaynaklarda farklı rivayetler vardır.", "g20", {}),
  ("Geride genç eşi Hz. Âmine kaldı.", "h005", {}),
  ("Peygamber Efendimiz henüz dünyaya gelmemişti.", "g06", {}),
  ("Babası yoktu. Ama annesi, dedesi ve ona bakan şefkatli eller vardı.", klip("b02", "k3", .4), son("TAMAMI", "2. BÖLÜMDE"))],
  efekt=[["col_ruzgari", 0, -.5, "ortam"], ["deve_suru", 1, 0, "hafif"], ["vurgu_huzun", 3, 0, "olay"], ["mesale", 5, 0, "ortam"], ["vurgu_ilahi_isik", 7, 0, "hafif"]],
  kapak=("g67", ["BABASI NASIL", "VEFAT ETTİ?"])),
 "s32-halime": dict(ana="yatay/b03", kesim=[[58.36, 94.62], [169.82, 178.08]], sahne=[
  ("Bir gün Benî Sa'd kabilesinden bir grup kadın yola çıktı.", "c011", soru("HALÎME'NİN", "ZOR YOLCULUĞU")),
  ("Aralarında Halîme adında bir kadın vardı.", "c012", {}),
  ("Yanında kocası Hâris ile kucağında kendi oğlu.", "c032", {}),
  ("Bu yolculuğu siyer kaynakları, Halîme'nin kendi ağzından aktarır.", "c038", kay("İbn Hişâm, es-Sîre")),
  ("Anlattığına göre o yıl kıtlık vardı.", "c013", {}),
  ("Bindiği merkep o kadar zayıftı ki, kafileden geri kalıyordu.", "c014", {}),
  ("Yanlarındaki devenin bir damla sütü yoktu.", "c015", {}),
  ("Halîme'nin kendi sütü de azdı.", "c016", {}),
  ("Oğlu açlıktan geceleri ağlıyor, kimseyi uyutmuyordu.", "c031", {"z": [2.0, 2.06], "f0": [.8, .38], "f1": [.8, .38]}),
  ("Kadınlar Mekke'ye varınca evleri tek tek dolaştı.", "c017", {}),
  ("Kafile çöle dönmek için yola çıktı.", "c033", {}),
  ("Gelirken herkesi bekleten o zayıf merkep, şimdi kafilenin önüne geçmişti.", "c036", son("TAMAMI", "3. BÖLÜMDE"))],
  efekt=[["col_ruzgari", 0, -.5, "ortam"], ["deve_suru", 0, 0, "hafif"], ["vurgu_huzun", 4, 0, "hafif"], ["mesale", 7, 0, "ortam"], ["kalabalik", 9, 0, "hafif"], ["vurgu_gizem", 11, 0, "hafif"]],
  kapak=("c014", ["HALÎME'NİN", "ZOR YOLCULUĞU"])),
 "s33-dua": dict(ana="yatay/b02", kesim=[[253.34, 317.88]], sahne=[
  ("Biri dua etmişti.", "h136", soru("İKİ PEYGAMBER", "NE SÖYLEDİ?")),
  ("Diğeri müjde vermişti.", "h045", {}),
  ("Onlar ne söylemişti?", "h134", {}),
  ("Çok eski bir zamana gidelim.", "h039", {}),
  ("Aynı vadide, Hz. İbrahim ile oğlu Hz. İsmail,", "h043", {}),
  ("Kâbe'nin duvarlarını yükseltiyordu.", "h137", {}),
  ("Kur'an-ı Kerim, o sırada yaptıkları duayı şöyle bildirir:", "m25", {}),
  ("Rabbimiz! İçlerinden onlara bir peygamber gönder; onlara âyetlerini okusun, kitabı ve hikmeti öğretsin ve onları her kötülükten arındırsın.",
   ar(["رَبَّنَا وَابْعَثْ فِيهِمْ رَسُولًا مِنْهُمْ", "يَتْلُو عَلَيْهِمْ آيَاتِكَ", "وَيُعَلِّمُهُمُ الْكِتَابَ وَالْحِكْمَةَ وَيُزَكِّيهِمْ"],
      "“Rabbimiz! İçlerinden onlara bir peygamber gönder; onlara âyetlerini okusun, kitabı ve hikmeti öğretsin ve onları her kötülükten arındırsın.”", "Bakara Sûresi, 129'dan"), {}),
  ("Sonra asırlar geçti.", "m03", {}),
  ("Bu kez Hz. İsa, kendi kavmine seslendi.", "h044", {}),
  ("Kur'an-ı Kerim onun şu sözünü aktarır:", "m47", {}),
  ("Ey İsrâiloğulları! Bilin ki benden önceki Tevrat'ı doğrulamak ve benden sonra gelecek Ahmed isimli elçiyi müjdelemek üzere size Allah tarafından gönderilmiş elçiyim.",
   ar(["يَا بَنِي إِسْرَائِيلَ إِنِّي رَسُولُ اللَّهِ إِلَيْكُمْ", "مُصَدِّقًا لِمَا بَيْنَ يَدَيَّ مِنَ التَّوْرَاةِ", "وَمُبَشِّرًا بِرَسُولٍ يَأْتِي مِنْ بَعْدِي اسْمُهُ أَحْمَدُ"],
      "“Ey İsrâiloğulları! Bilin ki benden önceki Tevrat'ı doğrulamak ve benden sonra gelecek Ahmed isimli elçiyi müjdelemek üzere size Allah tarafından gönderilmiş elçiyim.”", "Saff Sûresi, 6'dan"), {}),
  ("Bir dua, Kâbe'nin yanında yapılmıştı.", "h135", {}),
  ("Bir müjde, asırlar sonra verilmişti.", "h045@sol", {}),
  ("Şimdi, duanın yapıldığı aynı şehirde, Peygamber Efendimiz dünyaya gelmişti.", klip("b02", "k2", .5), son("TAMAMI", "2. BÖLÜMDE"))],
  efekt=[["col_ruzgari", 0, -.5, "ortam"], ["vurgu_gizem", 2, 0, "hafif"], ["tas_yerlestirme_uzun", 5, 0, "hafif"], ["vurgu_ilahi_isik", 6, 0, "hafif"], ["deve_suru", 8, 0, "hafif"], ["vurgu_ilahi_isik", 10, 0, "hafif"], ["gece_col", 14, 0, "ortam"], ["vurgu_ilahi_isik", 14, 0, "hafif"]],
  kapak=("h136", ["İKİ PEYGAMBER", "NE SÖYLEDİ?"])),
 "s34-isra": dict(ana="yatay/ozel-mirac", kesim=[[47.38, 57.30], [63.32, 69.88], [92.78, 110.56], [120.36, 130.12]], sahne=[
  ("Mekke yıllarının en zor dönemiydi.", klip("ozel-mirac", "k03", .62), soru("EN ZOR GÜNLERDE", "NE OLDU?")),
  ("Yirmi beş yıllık eşi Hz. Hatice vefat etmişti.", "m05", {}),
  ("Onu Mekke'de koruyan amcası Ebû Tâlib de artık yoktu.", "m06", {}),
  ("Mekke'de kapılar bir bir kapanıyordu.", "m07", {}),
  ("İşte o günlerde, bir gece, başka bir kapı açıldı.", "m08", {}),
  ("Buhârî ve Müslim'deki hadislere göre Cebrâil geldi.", "m10", {}),
  ("Peygamber Efendimiz, Burak adı verilen bir bineğe bindi.", klip("ozel-mirac", "k04", .5), {}),
  ("Burak'ın bir adımı, gözün görebildiği en uzak yere kadardı.", "m11", {}),
  ("Kudüs'e vardılar.", klip("ozel-mirac", "k05", .47), {}),
  ("Peygamber Efendimiz mescide girdi", "m13", kay("Müslim, Îmân 259")),
  ("ve iki rekât namaz kıldı.", "m12", {}),
  ("Sonra önüne iki kap getirildi.", "m15", {}),
  ("Birinde şarap, birinde süt vardı.", "m15@sut", {}),
  ("Sütü seçti. Cebrâil, yaratılışa uygun olanı seçtiğini söyledi.", "m41", son("DEVAMI", "MİRAÇ ÖZEL'DE"))],
  efekt=[["mesale", 0, -.5, "ortam"], ["vurgu_huzun", 1, 0, "hafif"], ["col_ruzgari", 3, 0, "hafif"], ["vurgu_ilahi_isik", 4, 0, "olay"], ["gece_col", 6, 0, "ortam"], ["vurgu_ilahi_isik", 9, 0, "hafif"], ["vurgu_gizem", 11, 0, "hafif"]],
  kapak=("m08", ["EN ZOR GÜNLERDE", "NE OLDU?"])),
 "s35-sidre": dict(ana="yatay/ozel-mirac", kesim=[[192.06, 233.28]], sahne=[
  ("Yedinci gökte Beytü'l-Ma'mûr vardı.", klip("ozel-mirac", "k07", .5), soru("YEDİNCİ GÖKTE", "NE VARDI?", 170)),
  ("Her gün yetmiş bin meleğin girdiği,", "m17", {}),
  ("çıkanın bir daha dönmediği bir ibadet evi.", "m18", kay("Müslim, Îmân 259")),
  ("Onun da ötesinde Sidretü'l-Müntehâ.", "m25", {}),
  ("Âlimler onu, yaratılmışların bilgisinin son bulduğu yer diye de açıklamıştır.", "m20", {}),
  ("Hadiste, onun güzelliğini hiç kimsenin anlatamayacağı söylenir.", klip("ozel-mirac", "k08", .5), {}),
  ("Biz de anlatmaya çalışmayacağız.", "m43", {}),
  ("Peki, Peygamber Efendimiz o gece Rabbini gördü mü?", "m48", {}),
  ("Bunu ona sahabeden Ebû Zer sordu.", "m21", {}),
  ("Cevabı kısaydı.", "m14", {}),
  ("Bir nur. O'nu nasıl görebilirim?", "m22", kay("Müslim, Îmân 291")),
  ("Âlimler, o gece hakkında farklı görüşler belirtmiştir.", "m16", {}),
  ("Biz sözü burada bırakıyoruz.", "m39", son("DEVAMI", "MİRAÇ ÖZEL'DE"))],
  efekt=[["vurgu_ilahi_isik", 0, -.5, "olay"], ["vurgu_ilahi_isik", 3, 0, "hafif"], ["vurgu_gizem", 7, 0, "hafif"], ["gece_col", 9, 0, "ortam"], ["vurgu_ilahi_isik", 10, 0, "olay"]],
  kapak=("m18", ["YEDİNCİ GÖKTE", "NE VARDI?"])),
}
for p in o.P.values():
    p.update(plan=PLAN, bas=0.5)

if __name__ == "__main__":
    for ad in [a for a in sys.argv[1:] if a[0] != "-"] or o.P:
        o.ANA = o.P[ad]["ana"]
        o.kapak(ad) if "--kapak" in sys.argv else o.yap(ad)
