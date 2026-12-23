#!/usr/bin/env python3
"""Miraç özelden kesilen Shorts'ların (s17–s21) paylaşım metinleri. tanitim/shorts-mirac-yukleme.md yazar.
--plan ad ...: yalnız adı verilenleri plan.json'a ekler (paylas.yml her gün Buffer'a sokar). KULLANICI ONAYINDAN SONRA; videolar final/ içinde olmalı.
23.12.2026 kullanıcı: 2 Ocak sabahına o günkü videoyla ilgili Shorts (s17). s18–s21: kullanıcı "boş günlere ekle" dedi, 8–11 Ocak 20:00."""
import sys
from shorts_b1 import yaz, K
BAG = "Miraç özel videosu: https://youtu.be/jhh_Avp8kzw"
V = [
 ("s17-sabah", "2027-01-02T10:00", "Miraç Gecesinin Sabahında Mekke'de Ne Oldu?",
  "O sabah Kâbe'nin yanında bir haber yayıldı: Peygamber Efendimiz bir gecede Mekke'den Kudüs'e götürüldüğünü söylemişti.\n\nKimi alayla el çırptı, kimi hayretle ellerini başına koydu. Sonra zor bir soru geldi: \"Madem gittin, bize orayı anlat.\"",
  "İsrâ Sûresi, 1; Müslim, Îmân 278", "#nuryolu #miraç #miraçkandili #kudüs #peygamberimiz",
  "miraç, miraç kandili, miraç gecesi, isra ve miraç, kudüs, mescidi aksa, kureyş, siyer, islam tarihi, nur yolu", "Miraç deyince aklınıza ilk ne geliyor? 🤍"),
 ("s18-namaz", "2027-01-08", "50 Vakit Namaz Nasıl 5 Vakte İndi?",
  "Miraç gecesi günde elli vakit namaz emredildi. Dönüşte Hz. Mûsâ, \"Ümmetin buna güç yetiremez,\" dedi.\n\nSonunda beş vakit kaldı, sevabı elli olarak bildirildi: \"Onlar beştir ve onlar ellidir.\"",
  "Buhârî, Salât 1; Müslim, Îmân 259 ve 263", "#nuryolu #miraçkandili #namaz #beşvakitnamaz #hadis",
  "beş vakit namaz, elli vakit namaz, namazın farz kılınması, miraç, miraç kandili, hz musa, hadis, siyer, nur yolu", "Beş vaktin hangisi size en çok huzur veriyor? 🤍"),
 ("s19-kapilar", "2027-01-09", "Miraç'ta Yedi Kat Gökte Kimler Vardı?",
  "Göğün ilk kapısında bir ses sordu: \"Kim o?\" Her kapıda aynı soru soruldu, her kapının ardında bir peygamber vardı.\n\nHz. Âdem'den Hz. İbrâhim'e, yedi kat gökte kim nerede karşıladı?",
  "Müslim, Îmân 259", "#nuryolu #miraçkandili #yedikatgök #peygamberler #hadis",
  "yedi kat gök, miraç, miraç kandili, miraçta görülen peygamberler, hz adem, hz ibrahim, hz musa, siyer, nur yolu", "Bu peygamberlerden hangisinin hayatını dinlemek istersiniz? 🤍"),
 ("s20-mescid", "2027-01-10", "Peygamberimiz Kudüs'ü Kureyş'e Nasıl Anlattı?",
  "Kureyş, Peygamber Efendimiz'den gece girdiği mescidin ayrıntılarını istedi. İçlerinde orayı görmüş olanlar vardı.\n\nO an ağır bir sıkıntıya düştüğünü söyler. Sonra Allah ona Beytülmakdis'i gösterdi ve bakarak anlattı.",
  "Müslim, Îmân 278", "#nuryolu #miraç #kudüs #mescidiaksa #peygamberimiz",
  "miraç, kudüs, mescidi aksa, beytülmakdis, kureyş, hicr, hadis, siyer, islam tarihi, nur yolu", "Kudüs'e gitmek nasip olsun diyenler burada mı? 🤍"),
 ("s21-siddik", "2027-01-11", "Hz. Ebû Bekir Miraç Haberini Duyunca Ne Dedi?",
  "Bazıları koşup Hz. Ebû Bekir'e gitti: \"Arkadaşın bir gecede Kudüs'e gidip döndüğünü söylüyor.\"\n\nCevabı tarihe geçti: \"O söylediyse, doğrudur.\" Bu yüzden es-Sıddîk, yani tereddütsüz doğrulayan diye anıldı.",
  "İbn Hişâm, es-Sîre; Hâkim, Müstedrek 4407", "#nuryolu #hzebubekir #sıddık #miraç #sahabe",
  "hz ebubekir, sıddık, ebubekir sıddık, miraç, sahabe hayatı, kudüs, siyer, islam tarihi, nur yolu", "\"O söylediyse, doğrudur.\" Siz bu sözü kime söylersiniz? 🤍"),
]
if __name__ == "__main__":
    if "--plan" in sys.argv:
        yaz([(*v[:3], v[3] + ("\n\nDevamı bu akşam 20.00'de YouTube'da: Nur Yolu." if v[0] == "s17-sabah" else ""), *v[4:]) for v in V if v[0] in sys.argv], 0, "tanitim/shorts-mirac-yukleme.md", 17, BAG)
    assert len({v[1][:10] for v in V}) == 5
    yaz(V, 0, "tanitim/shorts-mirac-yukleme.md", 17, BAG, False)
    f = K + "tanitim/shorts-mirac-yukleme.md"; t = open(f, encoding="utf-8").read().replace("0. bölüm Shorts'ları", "Miraç özel Shorts'ları").replace("İlgili video = 0. bölüm", "İlgili video = Miraç özel")
    open(f, "w", encoding="utf-8").write(t.replace("Studio'dan elle planlanır, 20:00.", "s17 2 Ocak 10:00; s18–s21 8–11 Ocak 20:00."))
