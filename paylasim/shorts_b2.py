#!/usr/bin/env python3
"""2. bölüm Shorts'larının (s09–s16) paylaşım metinleri. Çalıştırınca yalnız tanitim/shorts-b2-yukleme.md yazar.
--plan: plan.json'a da ekler (videolar final/ içinde olmalı); KULLANICI ONAYINDAN SONRA, çünkü paylas.yml live plan.json'daki her satırı Buffer'a sokar.
Takvim (kullanıcı 23.12.2026: her gün bir video): 30 Aralık - 7 Ocak; 2 Ocak sabahı Miraç Shorts'u (shorts_mirac.py), Ümmü Eymen 7 Ocak'a alındı; "pazartesi orucu" pazar akşamı (3 Ocak). """
import sys
from shorts_b1 import yaz
V = [
 ("s09-amine", "2026-12-30", "Hz. Âmine'nin Gördüğü Nur Nereye Uzandı?",
  "Peygamber Efendimiz, annesi Hz. Âmine'nin gördüğünü yıllar sonra bir cümleyle anlattı: \"Annem, kendisinden bir nurun çıktığını ve o nurun Şam saraylarını aydınlattığını görmüştü.\"\n\nPeki o nur neden Mekke'de kalmadı? Devamı 2. bölümde.",
  "Ahmed b. Hanbel, Müsned", "#nuryolu #hzamine #peygamberimiz #siyer #islamtarihi",
  "hz amine, peygamberimizin annesi, peygamberimizin doğumu, nur, şam sarayları, siyer, islam tarihi, nur yolu", "Sizce o nur neden Şam'a uzandı? 🤍"),
 ("s16-hamza", "2026-12-31", "Hz. Hamza Neden Peygamberimizin Sütkardeşiydi?",
  "Hz. Hamza, Peygamber Efendimiz'in hem amcası hem de sütkardeşiydi.\n\nİkisini de Süveybe adında bir kadın emzirmişti. Yıllar geçti; Efendimiz'in en zor günlerinde yanında duranlardan biri yine o oldu.",
  "Buhârî, Nikâh 20", "#nuryolu #hzhamza #peygamberimiz #sahabe #islamtarihi",
  "hz hamza, peygamberimizin amcası, sütkardeş, süveybe, sahabe hayatı, siyer, islam tarihi, nur yolu", "Hz. Hamza'nın hangi yönünü en çok seviyorsunuz? 🤍"),
 ("s11-pazartesi", "2027-01-03", "Peygamberimiz Pazartesi Orucunu Neden Önemserdi?",
  "Yarın pazartesi. Peygamber Efendimiz'e pazartesi orucu soruldu ve cevabı kendisi verdi: \"O gün, benim doğduğum ve bana vahyin indirildiği gündür.\"\n\nBir sebep daha vardı: Ameller, pazartesi ve perşembe günleri Allah'a arz olunur.",
  "Müslim, Sıyâm 198; Tirmizî, Savm 44", "#nuryolu #pazartesiorucu #oruç #hadis #peygamberimiz",
  "pazartesi orucu, pazartesi perşembe orucu, peygamberimizin doğduğu gün, sünnet oruç, hadis, siyer, nur yolu", "Pazartesi orucu tutanlar burada mı? Allah kabul etsin. 🤍"),
 ("s10-herakleios", "2027-01-01", "Bizans İmparatoru Peygamberimizi Neden Sordu?",
  "Bizans imparatoru Herakleios, Peygamber Efendimiz'i o gün ona karşı savaşan Ebû Süfyân'a sordu: \"Onu hiç yalancılıkla suçladınız mı?\"\n\nCevap tek kelimeydi: Hayır. İmparatorun buna verdiği karşılık Sahih Buhârî'de anlatılır.",
  "Buhârî, Bed'ü'l-vahy 6", "#nuryolu #bizans #ebusüfyan #peygamberimiz #islamtarihi",
  "herakleios, bizans imparatoru, ebu süfyan, peygamberimizin mektubu, islama davet mektubu, buhari, siyer, nur yolu", "O gün ona karşı olanlar bile \"yalan söylemez\" dedi. 🤍"),
 ("s15-ummu-eymen", "2027-01-07", "Peygamberimiz Bu Kadını Neden Hep Ziyaret Etti?",
  "Peygamber Efendimiz, onu ömrü boyunca ziyaret etti: Hz. Ümmü Eymen. Babası vefat etmişti; ona bakan, büyüyene kadar yanında olan oydu.\n\nEfendimiz'in vefatından sonra kapısını Hz. Ebû Bekir ile Hz. Ömer çaldı. Onları görünce neden ağladı?",
  "Müslim, Cihâd 70; Müslim, Fezâilü's-sahâbe 103", "#nuryolu #ümmüeymen #peygamberimiz #sahabe #vefa",
  "ümmü eymen, bereke, peygamberimizin dadısı, hz ebubekir, hz ömer, sahabe hanımlar, siyer, nur yolu", "Sizin de unutmadığınız, kapısını çaldığınız biri var mı? 🤍"),
 ("s13-yetim", "2027-01-04", "Peygamberimiz Yetimleri Neden Hiç Unutmadı?",
  "Peygamber Efendimiz babasını hiç görmedi. Yıllar sonra bir hadisinde, yetimi himaye eden kimsenin cennette yanında olacağını müjdeledi ve iki parmağını yan yana gösterdi.\n\nBir yetimin yüzünü güldüren birine gönderin.",
  "Duhâ Sûresi, 6; Buhârî, Talâk 25", "#nuryolu #yetim #duhasuresi #hadis #peygamberimiz",
  "yetim, yetim hadisi, duha suresi, peygamberimizin babası, yetime yardım, hadis, siyer, nur yolu", "Bu videoyu bir yetime sahip çıkan birine gönderin. 🤍"),
 ("s12-isim", "2027-01-05", "Muhammed İsmini Kim Verdi, Ne Demek?",
  "Mekke'de çok az duyulan bir isimdi. Dedesi Abdülmuttalib, torununa bu ismi verdi: Muhammed, yani çokça övülen.\n\nKur'an-ı Kerim'de dört kez geçen bu isim, bugün dünyanın her yerinde her ezanda ve her namazda anılıyor.",
  "İbn Hişâm, es-Sîre; Enbiyâ Sûresi, 107", "#nuryolu #muhammed #peygamberimiz #isimler #siyer",
  "muhammed isminin anlamı, muhammed ne demek, ahmed ne demek, abdülmuttalib, peygamberimizin isimleri, siyer, nur yolu", "Ailenizde bu ismi taşıyan kim var? 🤍"),
 ("s14-col", "2027-01-06", "Peygamberimiz Neden Çölde Büyüdü?",
  "Peygamber Efendimiz neden annesinin yanında değil, çölde büyüdü? Mekke'nin eski bir geleneği vardı: açık hava ve duru bir Arapça.\n\nBu bir terk ediş değildi; bir annenin, evladının iyiliği için kabul ettiği bir ayrılıktı.",
  "İbn Hişâm, es-Sîre", "#nuryolu #peygamberimiz #hzhalime #sütanne #siyer",
  "peygamberimizin çocukluğu, çölde büyümesi, sütanne geleneği, hz halime, hz amine, mekke, siyer, nur yolu", "Siz olsaydınız bu ayrılığa dayanabilir miydiniz? 🤍"),
]
if __name__ == "__main__":
    yaz(V, 2, "tanitim/shorts-b2-yukleme.md", 9, "Hikâyenin tamamı 2. bölümde: https://youtu.be/5kof7GoQFIk", "--plan" in sys.argv)
