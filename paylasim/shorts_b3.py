#!/usr/bin/env python3
"""3. bölümden kesilen Shorts'ların (s22–s29) paylaşım metinleri. tanitim/shorts-b3-yukleme.md yazar ve plan.json'a ekler.
28.12.2026 kullanıcı: "planda olmayanları planlayalım". YouTube 12–19 Ocak her gün 20:00 (B3 7 Ocak'ta yayında)."""
from shorts_b1 import yaz
BAG = "Hikâyenin tamamı 3. bölümde: https://youtu.be/azojzwvnuUA"
V = [
 ("s22-cebrail", "2027-01-12", "Çocuklar Neden \"Muhammed Öldürüldü!\" Diye Koştu?",
  "Resûlullah oyun arkadaşlarıyla birlikteyken Cebrâil geldi, göğsünü yardı ve kalbini Zemzem suyuyla yıkadı.\n\nÇocuklar koşarak sütannesine gitti. Enes bin Mâlik o izi yıllar sonra göğsünde gördüğünü anlatır.",
  "Müslim, Îmân 261", "#nuryolu #şakkısadr #peygamberimiz #siyer #halime",
  "şakk-ı sadr, göğsün yarılması, cebrail, peygamberimizin çocukluğu, halime, enes bin malik, siyer, islam tarihi, nur yolu", "Bu olayı daha önce duymuş muydunuz? 🤍"),
 ("s23-amine-cevap", "2027-01-13", "Hz. Âmine Halîme'ye Ne Cevap Verdi?",
  "Halîme ile Hâris korkup Efendimiz'i Mekke'ye, annesine getirdi. Hz. Âmine şaşırdı: \"Onu yanında tutmak için o kadar istekliydin.\"\n\nOlanı duyunca verdiği cevap kısaydı ve kesindi.",
  "İbn Hişâm, es-Sîre", "#nuryolu #hzamine #halime #peygamberimiz #siyer",
  "hz amine, halime, haris, peygamberimizin annesi, sütanne, mekke, siyer, islam tarihi, nur yolu", "Hz. Âmine'nin bu sözü size ne hissettirdi? 🤍"),
 ("s24-o-gece", "2027-01-14", "O Gece Halîme'nin Çadırında Ne Değişti?",
  "Haftalardır ağlayan oğlu o gece sabaha kadar uyudu. Sütü kurumuş deve sağıldı, karı koca doyana kadar içti.\n\nSabah Hâris şöyle dedi: \"Bil ki Halîme, vallahi mübarek bir can aldın.\"",
  "İbn Hişâm, es-Sîre", "#nuryolu #halime #bereket #peygamberimiz #siyer",
  "halime, haris, sütanne, bereket, peygamberimizin çocukluğu, beni sad, siyer, islam tarihi, nur yolu", "Sizin hayatınıza bereket getiren biri var mı? 🤍"),
 ("s25-sutanneler", "2027-01-15", "Sütanneler Peygamberimizi Neden Almak İstemedi?",
  "Sütanneler ücreti çoğunlukla babadan beklerdi, Efendimiz ise yetimdi. Halîme de önce istemedi.\n\nGünler geçti, yanındaki kadınların hepsi bir çocuk buldu. Boş dönmek istemeyen Halîme geri döndü.",
  "İbn Hişâm, es-Sîre", "#nuryolu #halime #sütanne #peygamberimiz #siyer",
  "sütanne, halime, peygamberimiz yetim, hz amine, beni sad, siyer, islam tarihi, nur yolu", "Halîme'nin yerinde siz ne yapardınız? 🤍"),
 ("s26-hevazin", "2027-01-16", "Peygamberimiz Süt Kardeşlerini Unuttu mu?",
  "Yıllar sonra Huneyn'den sonra, Benî Sa'd'ın da içinde olduğu Hevâzin'den bir heyet Müslüman olarak geldi ve esirlerini istedi.\n\nEfendimiz ashabıyla konuştu, esirler gönül rızasıyla ailelerine döndü.",
  "Buhârî, Meğâzî 54; İbn Hişâm, es-Sîre", "#nuryolu #huneyn #vefa #peygamberimiz #siyer",
  "hevazin, huneyn, beni sad, süt kardeş, vefa, esirler, peygamberimizin ahlakı, siyer, nur yolu", "Vefa deyince aklınıza kim geliyor? 🤍"),
 ("s27-vermedi", "2027-01-17", "Halîme Peygamberimizi Neden Geri Vermedi?",
  "İki yıl dolunca Halîme ve Hâris, Efendimiz'i Mekke'ye getirdi. Ama Halîme ayrılmak istemiyordu ve bir süre daha yanlarında kalmasını rica etti.\n\nHz. Âmine izin verdi. Bu kez yaşanacak bir olay her şeyi değiştirecekti.",
  "İbn Hişâm, es-Sîre", "#nuryolu #halime #hzamine #peygamberimiz #siyer",
  "halime, hz amine, sütanne, mekke, peygamberimizin çocukluğu, beni sad, siyer, islam tarihi, nur yolu", "Bir anne için ne zor bir karar. Siz olsanız izin verir miydiniz? 🤍"),
 ("s28-sut-bagi", "2027-01-18", "Süt Kardeşlik İslam'da Ne Kadar Önemli?",
  "Efendimiz çölde süt kardeşleri Abdullah, Üneyse ve Şeymâ ile büyüdü.\n\nKur'an süt bağını, evlenmenin haram olduğu yakınlar arasında sayar. Efendimiz de şöyle buyurdu: \"Neseb sebebiyle haram olan, süt sebebiyle de haram olur.\"",
  "Nisâ 4:23; Buhârî, Şehâdât 7", "#nuryolu #sütkardeş #hadis #ayet #siyer",
  "süt kardeş, süt kardeşlik, sütanne, nisa 23, hadis, şeyma, halime, siyer, nur yolu", "Süt kardeşliği bilen var mı aranızda? 🤍"),
 ("s29-koyunlar", "2027-01-19", "Halîme'nin Koyunları Neden Tok Dönerdi?",
  "Kıtlık sürüyordu. Akşam olunca Halîme'nin koyunları tok ve sütlü, komşuların koyunları aç dönerdi.\n\nKomşular çobanlarını aynı yerde otlatmaya gönderdi. Koyunlar yine aç döndü.",
  "İbn Hişâm, es-Sîre", "#nuryolu #halime #bereket #peygamberimiz #siyer",
  "halime, bereket, koyunlar, kıtlık, beni sad, peygamberimizin çocukluğu, siyer, islam tarihi, nur yolu", "Bereketin sırrı sizce ne? 🤍"),
]
if __name__ == "__main__":
    assert len({v[1] for v in V}) == 8
    yaz(V, 3, "tanitim/shorts-b3-yukleme.md", 22, BAG)
