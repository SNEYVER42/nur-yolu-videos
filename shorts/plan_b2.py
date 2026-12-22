#!/usr/bin/env python3
"""2. bölümden kesilen Shorts'ların planı (s09–s16). Kullanım: python3 shorts/plan_b2.py [--kapak] [ad ...]
Araç plan_b1.py ile aynı. Ajans planına göre (kanal/ajans-plani-2026-12-22.md): ilk karede soru yazısı + olay, kararmadan açılış,
var olan Flow klibi varsa ilk sahne hareketli, 27–40 saniye, başlıkta tanınan isim + tek soru."""
import os, sys
from PIL import ImageFont
import plan_b1 as o
from plan_b1 import S, ar, yazi
o.ANA = "yatay/b02"
EK = lambda m: {"kaynak": "shorts/ek-b2", "metin": m}
klip = lambda ad, cx, ofset=0, cy=.5: {"tip": "klip", "ad": ad, "kaynak": f"yatay/b02/klip-30/{ad}.mp4", "ofset": ofset, "kadraj": [cx, 1, cy]}


def soru(a, b, y=320):
    """ilk kareden itibaren ekranda duran iki satır soru; en geniş satır 1220 piksele sığar (y=1300: yazı başı/kovayı kapatmasın)"""
    f = ImageFont.truetype(os.path.join(o.K, "yatay", "fontlar", "ArchivoBlack-Regular.ttf"), 100)
    boy = min(180, int(100 * 1220 / max(f.getlength(a), f.getlength(b))))
    return {"yazi": [{"metin": a, "y": y, "boy": boy, "an": -.3}, {"metin": b, "y": y + round(boy * 1.25), "boy": boy, "an": -.3, "renk": "sari"}]}


kay = lambda m: yazi("Kaynak: " + m, 250, 66, renk="krem", font="Cardo", an=.4)

o.KADRAJ = {
 "s09-amine": {"h033": (.57, 1, .5), "h136": (.5, 1, .5), "h005": (.42, 1, .5), "h037": (.5, 1, .5), "h035": (.42, 1, .5), "h036": (.3, 1, .5), "h002": (.72, 1, .5)},
 "s10-herakleios": {"h112": (.57, 1, .5), "h108": (.58, 1, .5), "h111": (.5, 1, .5), "h114": (.68, 1, .5), "h110": (.34, 1, .5), "h115": (.68, 1, .5), "h113": (.5, 1, .5), "h109": (.52, 1, .5), "h112@taht": (.6, 1.9, .52), "h079": (.6, 1, .5)},
 "s11-pazartesi": {"h026": (.44, 1, .5), "h025": (.51, 1, .5), "h029": (.42, 1, .5), "h024": (.37, 1, .5), "h028": (.6, 1, .5), "h133": (.6, 1, .5)},
 "s12-isim": {"h046": (.5, 1, .5), "h059": (.5, 1, .5), "h106": (.49, 1, .5), "h080": (.5, 1, .5), "h122": (.6, 1, .5)},
 "s13-yetim": {"h027": (.4, 1, .5), "h121": (.5, 1, .5), "h120": (.5, 1, .5), "h122": (.6, 1, .5), "h025": (.51, 1, .5)},
 "s14-col": {"h091": (.5, 1, .5), "h104": (.3, 1, .5), "h139": (.42, 1, .5), "h093": (.25, 1, .5), "h116": (.7, 1, .5), "h092": (.5, 1, .5), "h094": (.53, 1, .5), "h138": (.5, 1, .5), "h072": (.48, 1, .5), "h095": (.5, 1, .5)},
 "s15-ummu-eymen": {"h087": (.49, 1, .5), "h088": (.5, 1, .5), "h090": (.55, 1, .5), "h020": (.45, 1, .5), "h029": (.42, 1, .5), "h084": (.5, 1, .5), "h089": (.5, 1, .5), "h056": (.4, 1, .5), "h088@yakin": (.54, 1.75, .4), "h028": (.6, 1, .5), "h127": (.58, 1, .5)},
 "s16-hamza": {"h085": (.39, 1, .5), "h082": (.5, 1, .5), "h083": (.5, 1, .5), "h104": (.3, 1, .5), "h105": (.5, 1, .5), "h025": (.51, 1, .5), "h084": (.5, 1, .5), "h121": (.5, 1, .5), "h090": (.55, 1, .5), "h085@sag": (.47, 1, .5)},
}
PLAN = {"acilis": 0, "fon_kis": 0.3}
o.P = {
 "s09-amine": dict(kesim=[EK("Hz. Âmine'nin gördüğünü, Peygamber Efendimiz yıllar sonra anlattı."), [S("3:15.46"), S("3:34.72")], [S("3:35.14"), S("3:42.02")], [S("5:18.30"), S("5:22.78")]], sahne=[
  ("Hz. Âmine'nin gördüğünü, Peygamber Efendimiz yıllar sonra anlattı.", klip("k3", .4), soru("HZ. ÂMİNE", "NE GÖRDÜ?")),
  ("Yıllar sonra, kendisinden söz ederken,", "h033", {}),
  ("Ben, atam İbrahim'in duası, İsa'nın müjdesi", "h136", {}),
  ("ve annemin gördüğü rüyayım.", "h005", {}),
  ("Annem, kendisinden bir nurun çıktığını", "h037", kay("Ahmed b. Hanbel, Müsned")),
  ("ve o nurun Şam saraylarını aydınlattığını görmüştü. diye buyurduğu rivayet edilir.", "h035", {}),
  ("Şam, o çağda bugünkü Suriye ve çevresinin adıydı.", "h036", {}),
  ("Mekke'den kervanla haftalar süren bir yol.", "h002", {}),
  ("Peki ya o ışık? Neden Mekke'de kalmamış, ta Şam'a uzanmıştı?", klip("k4", .42, 1), {"yazi": [{"metin": "DEVAMI", "y": 330, "boy": 150, "an": 2.2}, {"metin": "2. BÖLÜMDE", "y": 518, "boy": 150, "an": 2.2, "renk": "sari"}]})],
  efekt=[["vurgu_ilahi_isik", 0, 0, "olay"], ["mesale", 1, 0, "ortam"], ["gece_col", 3, 0, "ortam"], ["vurgu_ilahi_isik", 4, 1.0, "hafif"], ["deve_suru", 6, 0, "hafif"], ["col_ruzgari", 7, 0, "hafif"], ["vurgu_gizem", 8, 0, "olay"]],
  kapak=("h037", ["HZ. ÂMİNE", "NE GÖRDÜ?"])),
 "s10-herakleios": dict(kesim=[EK("Bizans imparatoru, Peygamber Efendimiz'i ona karşı savaşan adama sordu."), EK("İmparator Herakleios'a, Peygamber Efendimiz'in mektubu ulaşmıştı."), [S("5:54.16"), S("6:04.48")],
   EK("Ve ona şunu sordu:"), [S("6:20.74"), S("6:27.98")], EK("Bunun üzerine Herakleios şöyle dedi: İnsanlara yalan söylemeyen, Allah adına da yalan söylemez.")], sahne=[
  ("Bizans imparatoru, Peygamber Efendimiz'i ona karşı savaşan adama sordu.", "h112", soru("İMPARATOR", "NE SORDU?")),
  ("İmparator Herakleios'a, Peygamber Efendimiz'in mektubu ulaşmıştı.", "h108", {}),
  ("Herakleios, bu peygamberi tanıyan birini aradı.", "h111", {}),
  ("O günlerde ticaret için Şam'da bulunan Ebû Süfyân'ı huzuruna çağırttı.", "h114", {}),
  ("Ebû Süfyân o sırada Müslüman değildi.", "h110", {}),
  ("Ve ona şunu sordu:", "h115", {"gecis": .2}),
  ("Peygamber olduğunu söylemeden önce, onu hiç yalancılıkla suçladınız mı?", "h113", {"gecis": .3}),
  ("Cevap tek kelimeydi. Hayır.", "h109", yazi("HAYIR", 330, 300, an="Hayır", renk="sari")),
  ("Bunun üzerine Herakleios şöyle dedi:", "h112@taht", {}),
  ("İnsanlara yalan söylemeyen, Allah adına da yalan söylemez.", "h079", kay("Buhârî, Bed'ü'l-vahy 6"))],
  efekt=[["vurgu_yukselen_darbe", 0, 0, "olay"], ["mesale", 0, 0, "ortam"], ["kalabalik", 3, 0, "hafif"], ["gece_col", 4, 0, "ortam"], ["vurgu_gizem", 5, 0, "hafif"], ["mesale", 6, 0, "ortam"], ["vurgu_darbe_uzun", 7, "Hayır", "olay"], ["vurgu_ilahi_isik", 9, 0, "hafif"]],
  kapak=("h112", ["BİZANS İMPARATORU", "NE SORDU?"])),
 "s11-pazartesi": dict(kesim=[EK("Peygamber Efendimiz, pazartesi orucuna neden önem verirdi?"), [S("2:23.18"), S("2:34.12")], [S("2:42.40"), S("2:52.64")],
   EK("Bir sebebi daha vardı. Peygamber Efendimiz, Ameller, pazartesi ve perşembe günleri Allah'a arz olunur. Ben, oruçluyken amellerimin arz olunmasını isterim. diye buyurmuştur.")], sahne=[
  ("Peygamber Efendimiz, pazartesi orucuna neden önem verirdi?", "h026", soru("PAZARTESİ", "NEDEN ORUÇ?")),
  ("Bir gün ona, pazartesi günü tutulan oruç soruldu.", "h025", {}),
  ("Peygamber Efendimiz, O gün, benim doğduğum ve bana vahyin indirildiği gündür. diye buyurmuştur.", ar(["فِيهِ وُلِدْتُ", "وَفِيهِ أُنْزِلَ عَلَيَّ"], "“O gün, benim doğduğum ve bana vahyin indirildiği gündür.”", "Müslim, Sıyâm 198"), {}),
  ("Doğduğu gün ile ilk vahyin geldiği gün aynıydı.", "h029", {}),
  ("Aradan yaklaşık kırk yıl geçecek, yine bir pazartesi,", "h024", yazi("40 YIL SONRA", 1450, 150, an=.5, renk="sari")),
  ("bu kez bütün insanlığa ulaşacak bir söz gelecekti.", "h028", {}),
  ("Bir sebebi daha vardı.", "h133", {}),
  ("Peygamber Efendimiz, Ameller, pazartesi ve perşembe günleri Allah'a arz olunur. Ben, oruçluyken amellerimin arz olunmasını isterim. diye buyurmuştur.",
   ar(["تُعْرَضُ الأَعْمَالُ يَوْمَ الاِثْنَيْنِ وَالْخَمِيسِ", "فَأُحِبُّ أَنْ يُعْرَضَ عَمَلِي وَأَنَا صَائِمٌ"], "“Ameller, pazartesi ve perşembe günleri Allah'a arz olunur. Ben, oruçluyken amellerimin arz olunmasını isterim.”", "Tirmizî, Savm 44"), {})],
  efekt=[["vurgu_gizem", 0, 0, "olay"], ["col_ruzgari", 0, .5, "ortam"], ["mesale", 1, 0, "ortam"], ["vurgu_ilahi_isik", 3, 0, "hafif"], ["col_ruzgari", 4, 0, "hafif"], ["vurgu_ilahi_isik", 5, 0, "olay"], ["gece_col", 6, 0, "ortam"], ["vurgu_ilahi_isik", 7, 3.5, "hafif"]],
  kapak=("h026", ["PAZARTESİ", "NEDEN ORUÇ?"])),
 "s12-isim": dict(kesim=[EK("Abdülmuttalib, torununa Mekke'de çok az duyulan bir isim verdi."), [S("8:01.02"), S("8:05.00")], [S("8:11.30"), S("8:17.50")], [S("8:33.22"), S("8:43.34")], [S("8:51.08"), S("8:57.43")]], sahne=[
  ("Abdülmuttalib, torununa Mekke'de çok az duyulan bir isim verdi.", klip("k6", .5), soru("MUHAMMED İSMİ", "NE DEMEK?")),
  ("Muhammed. Bu isim, çokça övülen demektir.", {**ar(["مُحَمَّد"], "Muhammed: çokça övülen", "hamd (övgü) kökünden"), "boy": 2.0}, {}),
  ("Hz. İsa'nın müjdesindeki Ahmed ismi de aynı kökten gelir: hamd, yani övgü.", "h046", {}),
  ("Muhammed ismi, Kur'an-ı Kerim'de dört kez geçer.", "h059", yazi("4 KEZ", 330, 260, an=1.6, renk="sari")),
  ("Bugün ise dünyanın her yerinde, günün her saatinde anılır.", "h106", {}),
  ("Her ezanda. Her namazda.", "h080", {}),
  ("Kur'an-ı Kerim ona şöyle seslenir:", "h122", {}),
  ("Ve seni ancak âlemlere rahmet olarak gönderdik.", ar(["وَمَا أَرْسَلْنَاكَ", "إِلَّا رَحْمَةً لِلْعَالَمِينَ"], "“Ve seni ancak âlemlere rahmet olarak gönderdik.”", "Enbiyâ Sûresi, 107"), {})],
  efekt=[["vurgu_gizem", 0, 0, "olay"], ["vurgu_ilahi_isik", 1, 0, "olay"], ["col_ruzgari", 2, 0, "ortam"], ["vurgu_darbe", 3, 1.6, "hafif"], ["col_ruzgari", 4, 0, "hafif"], ["kalabalik", 5, 0, "ortam"], ["gok_gurultusu", 6, 0, "ortam"], ["vurgu_ilahi_isik", 7, .5, "hafif"]],
  kapak=("h059", ["MUHAMMED İSMİ", "NE DEMEK?"])),
 "s13-yetim": dict(kesim=[EK("Peygamber Efendimiz, babasını hiç görmedi."), [S("10:28.65"), S("10:35.88")], [S("10:36.40"), S("10:52.70")]], sahne=[
  ("Peygamber Efendimiz, babasını hiç görmedi.", klip("k1", .5), soru("BABASINI", "HİÇ GÖRMEDİ")),
  ("Yıllar sonra inen Duhâ Sûresi, ona bu günleri şöyle hatırlatacaktı:", "h027", {}),
  ("O seni yetim bulup barındırmadı mı?", ar(["أَلَمْ يَجِدْكَ يَتِيمًا فَآوَى"], "“O seni yetim bulup barındırmadı mı?”", "Duhâ Sûresi, 6"), {}),
  ("Yetimliği küçük yaşta tanıyan Peygamber Efendimiz, bütün yetimleri düşünürdü.", "h121", {}),
  ("Bir hadisinde, Ben ve yetimi himâye eden kimse,", "h120", kay("Buhârî, Talâk 25")),
  ("cennette şöylece beraber bulunacağız.", "h122", {}),
  ("diye buyurmuş ve yan yana duran iki parmağını göstermiştir.", "h025", {})],
  efekt=[["vurgu_huzun", 0, 0, "olay"], ["col_ruzgari", 0, 0, "ortam"], ["vurgu_ilahi_isik", 1, 0, "hafif"], ["col_ruzgari", 3, 0, "hafif"], ["gece_col", 4, 0, "ortam"], ["vurgu_ilahi_isik", 5, 0, "hafif"], ["mesale", 6, 0, "ortam"]],
  kapak=("h120", ["YETİMLERE", "BÜYÜK MÜJDE"])),
 "s14-col": dict(kesim=[EK("Peygamber Efendimiz neden annesinin yanında değil, çölde büyüdü?"), [S("11:01.16"), S("11:13.58")], [S("11:16.64"), S("11:27.36")], [S("11:31.06"), S("11:37.78")], [S("11:40.76"), S("11:45.80")]], sahne=[
  ("Peygamber Efendimiz neden annesinin yanında değil, çölde büyüdü?", klip("k9", .52), soru("NEDEN", "ÇÖLDE BÜYÜDÜ?", 1300)),
  ("Cevap, Mekke'nin eski bir geleneğindeydi.", "h091", {}),
  ("Mekke'nin ileri gelen aileleri,", "h104", {}),
  ("bebeklerini bir süreliğine çölde yaşayan sütannelere emanet ederdi.", "h139", {}),
  ("Çocuk orada açık havada büyürdü.", "h093", {}),
  ("Bir sebep daha vardı: dil.", "h116", yazi("DİL", 330, 300, an="dil", renk="sari")),
  ("Mekke'ye her yerden kervanlar ve hacılar gelirdi.", "h092", {}),
  ("Çöldeki kabilelerin ise Arapçayı daha duru konuştuğu kabul edilirdi.", "h094", {}),
  ("Yani bu, bir terk ediş değildi.", "h138", {}),
  ("Bir annenin, çocuğunun iyiliği için kabul ettiği bir ayrılıktı.", "h072", {}),
  ("Siyer kaynaklarına göre Peygamber Efendimiz, dört beş yaşına kadar çölde kalacaktı.", "h095", {})],
  efekt=[["vurgu_huzun", 0, 0, "olay"], ["col_ruzgari", 0, 0, "ortam"], ["kalabalik", 1, 0, "hafif"], ["col_ruzgari", 3, 0, "hafif"], ["vurgu_darbe", 5, "dil", "hafif"], ["kalabalik", 6, 0, "ortam"], ["mesale", 7, 0, "ortam"], ["vurgu_huzun", 8, 0, "hafif"], ["col_ruzgari", 10, 0, "hafif"]],
  kapak=("h139", ["PEYGAMBERİMİZ", "NEDEN ÇÖLDE BÜYÜDÜ?"])),
 "s15-ummu-eymen": dict(kesim=[EK("Peygamber Efendimiz, bu kadını ömrü boyunca ziyaret etti."), [S("9:56.61"), S("10:16.87")],
   EK("Efendimiz'in vefatından sonra, Halife Ebû Bekir ile Ömer onu ziyarete gitti. Onları görünce ağladı. Vahiy artık kesildi, ona ağlıyorum, dedi. Onlar da onunla birlikte ağladılar.")], sahne=[
  ("Peygamber Efendimiz, bu kadını ömrü boyunca ziyaret etti.", "h087", soru("BU KADIN", "KİMDİ?", 1300)),
  ("Babası Abdullah'ın hizmetinde bulunmuş, Habeşistanlı bir kadın: Bereke.", "h088", {}),
  ("Tarih onu, Hz. Ümmü Eymen adıyla tanıyacaktı.", "h090", yazi("HZ. ÜMMÜ EYMEN", 330, 130, an=.6, renk="sari")),
  ("Sahih Müslim'de aktarılan bilgiye göre,", "h020", {}),
  ("Peygamber Efendimiz babasının vefatından sonra dünyaya gelince", "h029", {}),
  ("ona Hz. Ümmü Eymen baktı.", "h084", {}),
  ("O büyüyene kadar yanında oldu.", "h089", {}),
  ("Efendimiz'in vefatından sonra, Halife Ebû Bekir ile Ömer onu ziyarete gitti.", "h056", {}),
  ("Onları görünce ağladı.", "h088@yakin", {}),
  ("Vahiy artık kesildi, ona ağlıyorum, dedi.", "h028", kay("Müslim, Fezâilü's-sahâbe 103")),
  ("Onlar da onunla birlikte ağladılar.", "h127", {})],
  efekt=[["vurgu_gizem", 0, 0, "olay"], ["col_ruzgari", 0, .5, "ortam"], ["mesale", 1, 0, "ortam"], ["vurgu_darbe", 2, .6, "hafif"], ["vurgu_ilahi_isik", 4, 0, "hafif"], ["col_ruzgari", 6, 0, "hafif"], ["vurgu_huzun", 8, 0, "hafif"], ["gece_col", 9, 0, "ortam"], ["vurgu_huzun", 10, 0, "hafif"]],
  kapak=("h087", ["PEYGAMBERİMİZ ONU", "NEDEN ZİYARET ETTİ?"])),
 "s16-hamza": dict(kesim=[EK("Hamza, Peygamber Efendimiz'in hem amcası, hem kardeşiydi. Peki nasıl?"), [S("9:10.33"), S("9:20.73")], [S("9:25.55"), S("9:33.77")], [S("9:39.31"), S("9:54.19")]], sahne=[
  ("Hamza, Peygamber Efendimiz'in hem amcası, hem kardeşiydi. Peki nasıl?", "h085", soru("HZ. HAMZA", "NEDEN KARDEŞİ?", 1300)),
  ("İlk günlerde Peygamber Efendimiz'i annesi emzirdi.", "h082", {}),
  ("Kısa bir süre de Süveybe adında bir kadın emzirdi.", "h083", {}),
  ("Süveybe, amcası Ebû Leheb'in cariyesiydi.", "h104", {}),
  ("Yıllar sonra, sütkardeşlikten söz ederken,", "h105", {}),
  ("Beni ve Ebû Seleme'yi Süveybe emzirdi. diye buyurmuştur.", "h025", kay("Buhârî, Nikâh 20")),
  ("Süveybe, amcası Hamza'yı da emzirmişti.", "h084", {}),
  ("Böylece Hamza, onun hem amcası hem sütkardeşi oldu.", "h121", yazi("SÜTKARDEŞİ", 330, 165, an="sütkardeşi", renk="sari")),
  ("Peygamber Efendimiz zor günler yaşadığında,", "h090", {}),
  ("yanında duracak en cesur insanlardan biri, işte o Hamza olacaktı.", "h085@sag", {})],
  efekt=[["vurgu_yukselen_darbe", 0, 0, "olay"], ["col_ruzgari", 0, 0, "ortam"], ["vurgu_gizem", 2, 0, "hafif"], ["kalabalik", 3, 0, "hafif"], ["mesale", 5, 0, "ortam"], ["vurgu_darbe_uzun", 7, "sütkardeşi", "hafif"], ["col_ruzgari", 8, 0, "hafif"], ["gok_gurultusu", 8, 0, "hafif"], ["vurgu_yukselen_darbe", 9, 1.5, "hafif"]],
  kapak=("h085", ["HZ. HAMZA", "SÜTKARDEŞİYDİ"])),
}
for p in o.P.values():
    p["plan"] = PLAN

if __name__ == "__main__":
    for ad in [a for a in sys.argv[1:] if a[0] != "-"] or o.P:
        o.kapak(ad) if "--kapak" in sys.argv else o.yap(ad)
