"""Sabah Shorts S11–S18 Gemini promptları: bölüm başına tek tam prompt. Çıktı: gemini-promptlari-2.md + kopyalama düğmeli HTML."""
import html
ORTAK = """Dikey 9:16, 1440x2560, yüksek ayrıntılı, aydınlık ve sıcak ışıklı görseller üret. Görsellerin hiçbirinde yazı, harf, rakam, logo ya da filigran olmasın.

İKİ TARZ VAR, sahne başında hangisi olduğu yazıyor:
- [KISSA]: katmanlı kâğıt-kesim dokulu illüstrasyon; sıcak turuncu, yeşil ve krem tonlar; kâğıt katmanları arasında yumuşak gölge; derinlikli, ışıklı, zengin ayrıntılı sahne. {DONEM}
- [BUGÜN]: yumuşak, sıcak 3D animasyon filmi tarzı; yuvarlak hatlar, canlı ama yumuşak renkler, sinematik ışık. Karakter hep AYNI: YUSUF, 25 yaşında Türk genç erkek, kısa siyah sakal, kısa siyah saç, koyu yeşil örgü kazak, bej pantolon, kahverengi bot.

BU HİKÂYENİN KİŞİLERİ (her karede aynı kıyafet, aynı boy):
{KISI}

KESİN KURALLAR:
- [KISSA] sahnelerinde kamera insanların tam ARKASINDA ya da çok uzakta. Hiçbir yüz görünmez: önden, yandan ya da yarım yüz yok.
- Peygamberler asla çizilmez; el, ayak, gölge ya da siluet olarak da gösterilmez.
- Melekler insan ya da kanatlı varlık olarak çizilmez.
- Allah'ı temsil eden hiçbir ışık, el, yüz ya da şekil çizilmez.
- "Nur ışıması" yazan yerde ışık boş bir mekândan yükselir; yumuşak, güçlü ve kenarsızdır. Top, küre, halka ya da disk değildir. Hiç kimsenin başının arkasında yuvarlak hale olmaz.
- Kadınlar kapalı, sade ve bol kıyafetlidir, tam arkadan görünür.
- Eski zaman sahnelerinde minare, kubbe, hilal, camlı fener ve modern eşya yok. Evler alçak ve sade kerpiçtir.
- Kan, yara, silah ve korkutucu görüntü yok.
- Sahnenin önemli öğesi kadrajın ortasında durur; en alttaki dörtte bir sade kalır, çünkü oraya altyazı gelecek.
- Her görsel farklı kadraj ve farklı mekândan olsun, birbirinin kopyası olmasın."""
SON = "Tüm görselleri tek seferde, kolay indirilebilir TEK BİR ZIP dosyası olarak ver. Dosya adları {K}-01, {K}-02, {K}-03 … {K}-10 olsun."
ARAP = "Dönem 7. yüzyıl Arabistan'ı."
ESKI = "Dönem çok eski zamanlar, sade bir Orta Doğu coğrafyası."

B = {
"s11": ("Cennete en son giren adam", "Zaman ve yer belirsiz, düşsel bir manzara.",
"- ADAM: zayıf, orta boylu, tozlu krem rengi sade uzun elbise, başı açık, kısa koyu saç. Yalnız arkadan görünür.", [
 "[KISSA] Dev, ışıklı, yemyeşil bir bahçe kapısı ardına kadar açık. ADAM kapının önünde küçücük kalmış, arkadan görünüyor, bir adım geride çekinerek duruyor.",
 "[KISSA] Uzakta turuncu-kızıl bir ışıltı ve ince duman tabakaları. Ön planda ADAM taşlı toprakta ellerinin ve dizlerinin üstünde ilerliyor, arkadan görünüyor; yönü aydınlık ufka doğru.",
 "[KISSA] ADAM ayağa kalkmış, uzun kıvrımlı bir yolda tek başına yürüyor; yolun sonunda yeşil tepeler ve ışık var. Çok geniş, yüksekten açı.",
 "[KISSA] Bahçe kapısının aralığından içerisi: nehirler, ağaçlar, köşkler ve uzakta küçücük kalabalık siluetler; yer kalmamış gibi görünüyor. Kimsenin yüzü seçilmiyor.",
 "[KISSA] ADAM omuzları düşük, kapıya sırtını dönmüş uzaklaşıyor; kapı geride küçük ve ışıklı. Kamera adamın arkasında, yüzü görünmüyor, kapı yan tarafta kalıyor.",
 "[KISSA] ADAM ikinci kez kapının önünde, bu kez kapıya daha yakın; elini alnına götürmüş içeri bakıyor, arkadan görünüyor. Akşam ışığı, uzun gölgeler.",
 "[KISSA] Uçsuz bucaksız bir manzara: dağlar, denizler, ormanlar ve nehirler kat kat ufka kadar uzanıyor. ADAM en önde bir kayanın üstünde, arkadan, küçücük; genişliğe hayret etmiş, kolları iki yana açık.",
 "[KISSA] Boş, sade kerpiç bir mescidin girişinden yükselen nur ışıması; önünde yere oturmuş dört adam arkadan görünüyor, hepsi ışığa dönük.",
 "[KISSA] ADAM açık kapıdan içeri ilk adımını atıyor, arkadan; ayağının değdiği yerde çimen ve çiçekler açıyor, bütün sahne aydınlanıyor.",
 "[BUGÜN] Yusuf gün doğarken bir tepede oturmuş, avuçlarını açmış dua ediyor; yüzünde umutlu, hafif bir gülümseme, önünde aydınlanan şehir."]),
"s12": ("Yüz kişiyi öldüren adam", ESKI,
"- ADAM: iri yapılı, koyu kahverengi yıpranmış pelerin, koyu gri başlık. Yalnız arkadan görünür.\n- RAHİP: ince yapılı, düz siyah uzun cübbe. Arkadan ya da uzaktan.\n- ÂLİM: yaşlı, krem rengi elbise, beyaz sarık. Arkadan.", [
 "[KISSA] ADAM ıssız bir vadide tek başına, arkadan görünüyor; önündeki toprakta ufka kadar uzanan onlarca küçük boş taş yığını var. Gün batımı, ağır bir sessizlik.",
 "[KISSA] Gece, kayalık bir yamaçta tek pencereli küçük taş bir manastır; penceresinden kandil ışığı sızıyor. ADAM patikadan ona doğru çıkıyor, arkadan.",
 "[KISSA] Manastırın loş taş odası; RAHİP uzakta, arkasını dönmüş, kolunu 'olmaz' der gibi kaldırmış. ADAM ön planda arkadan, başı eğik.",
 "[KISSA] Yerde sönmüş bir kil kandil, yanında açık kalmış ahşap kapı; dışarıda ADAM uzaklaşıyor, çok küçük, arkadan. İnsan bedeni ya da kan yok.",
 "[KISSA] Sabah ışığıyla dolu sade bir oda, raflarda tomarlar; ÂLİM ile ADAM halıda karşılıklı değil yan yana oturuyor, ikisi de arkadan. ÂLİM eliyle açık kapıdan görünen uzak yeşil tepeleri gösteriyor.",
 "[KISSA] Uzun toprak yol ikiye ayrılıyor: geride gri, kuru, karanlık bir köy; ileride yeşil, ışıklı bir köy. ADAM ışıklı köye doğru yürüyor, arkadan. Yüksek açı.",
 "[KISSA] Yolun ortasında yere serilmiş koyu kahverengi bir pelerin ve devrilmiş bir değnek; yol ışıklı köye doğru uzanıyor. Adam görünmüyor, akşam sessizliği.",
 "[KISSA] Aynı yol üstünde gökyüzünden inen iki ayrı, biçimsiz, yumuşak ışık: biri sıcak altın-yeşil, öteki soluk bakır rengi. Aralarında yerde kahverengi pelerin. İnsan biçimi, kanat, yüz yok.",
 "[KISSA] Kuşbakışı: gri köy ile ışıklı köy arasındaki yol; yolun üstünde uzanan ince altın bir ölçü ipi. Pelerinin durduğu nokta ışıklı köye az farkla daha yakın.",
 "[BUGÜN] Yusuf sabah evinin kapısından dışarı ilk adımını atıyor; ayağı eşiğin üstünde, önünde güneşli bir yol, yüzünde kararlı ve sakin bir ifade."]),
"s13": ("Bin altını denize bırakan adam", ESKI,
"- BORÇLU: orta boylu, mavi-gri uzun elbise, beyaz sarık, bez omuz çantası. Yalnız arkadan.\n- ALACAKLI: biraz iri, kiremit rengi uzun elbise, krem sarık. Yalnız arkadan.", [
 "[KISSA] BORÇLU deniz kıyısında suya girmiş, dizlerine kadar suda, arkadan; önündeki dalgaların üstünde kalın bir ağaç kütüğü uzaklaşıyor. Altın gün batımı.",
 "[KISSA] Sade bir oda; alçak masada altın paralarla dolu açık bir kese. BORÇLU ile ALACAKLI masanın aynı tarafında yan yana, arkadan; BORÇLU bir elini göğe doğru kaldırmış.",
 "[KISSA] Yelkenli eski ahşap bir gemi açık denizde ilerliyor; güvertede BORÇLU arkadan, omzunda çantası, ufka bakıyor.",
 "[KISSA] Bomboş bir liman; iskelede tek başına BORÇLU arkadan, eli alnında ufku tarıyor. Denizde hiç gemi yok, gökyüzü bulutlu.",
 "[KISSA] Yakın çekim: iki el, içi oyulmuş kalın bir kütüğün içine altın paralar ve rulo yapılmış, mühürlü bir mektup yerleştiriyor. Yalnız eller görünüyor, mektupta yazı yok.",
 "[KISSA] Açık denizde, mavi-yeşil kâğıt dalgaların arasında tek başına yüzen kütük; üstünde ay ışığı, çok geniş kadraj.",
 "[KISSA] Karşı kıyı, sabah sisi; ALACAKLI kumsalda arkadan, denize bakıyor. Ayaklarının birkaç adım ötesine kütük vurmuş.",
 "[KISSA] Ocak başında sade bir ev; yarılmış kütüğün içinden altın paralar yere dökülüyor, aralarında rulo mektup. ALACAKLI diz çökmüş, arkadan; yanında yerde küçük bir balta.",
 "[KISSA] Kapı önünde BORÇLU elinde yeni bir altın kesesi uzatıyor; ALACAKLI elini kaldırıp geri çeviriyor. Kamera ikisinin de arkasında, yan yana sırtları görünüyor; içeride masada kütük ve altınlar.",
 "[BUGÜN] Yusuf bir arkadaşının kapısında, elinde zarf, borcunu geri veriyor; arkadaşı tam arkadan görünüyor. Yusuf'un yüzünde rahatlamış bir gülümseme."]),
"s14": ("Hz. Bilal: Ehad", "Dönem 7. yüzyıl Arabistan'ı, Mekke ve Medine.",
"- HZ. BİLAL: uzun boylu, ince yapılı, koyu tenli; sade, açık bej, omuzları ve bacakları örten uzun keten elbise. Yüzü asla görünmez.\n- ÜMEYYE: iri yapılı, bordo işlemeli kaftan, koyu sarık. Arkadan.\n- HZ. EBÛ BEKİR: ince yapılı, beyaz elbise, açık kahverengi aba, beyaz sarık. Yalnız arkadan.", [
 "[KISSA] Mekke dışında kızgın kum. HZ. BİLAL sırtüstü yatıyor, göğsünde koca bir kaya var; kamera başının arkasında ve yukarıda, yüzü görünmüyor. Tepede bembeyaz yakıcı güneş. Kan ya da yara yok.",
 "[KISSA] Öğle sıcağında Mekke'nin kerpiç evleri ve kızgın kum düzlüğü; hava sıcaktan dalgalanıyor, sokaklar bomboş, gölgeler kısacık.",
 "[KISSA] ÜMEYYE arkadan, kollarını beline koymuş, uzun gölgesi kumda yatan HZ. BİLAL'in üstüne düşüyor; HZ. BİLAL uzakta, küçük, yüzü seçilmiyor.",
 "[KISSA] Yakın çekim: HZ. BİLAL'in kuma uzanmış eli; şehadet parmağı göğe doğru kalkmış, çevresinde altın toz zerreleri. Yalnız el görünüyor.",
 "[KISSA] Mekke'nin dar sokağı; HZ. BİLAL bileğine bağlı gevşek bir iple yürüyor, arkadan, başı dik. Önünde ve yanında koşan çocuklar da arkadan görünüyor.",
 "[KISSA] Yüksekten: dar kerpiç sokakların arasında küçük kalabalık ve ortasında dimdik yürüyen HZ. BİLAL; üstüne ince bir güneş ışığı düşüyor.",
 "[KISSA] HZ. EBÛ BEKİR arkadan, elini uzatmış; HZ. BİLAL yerden kalkarken bu eli tutuyor, o da arkadan. Kaya kenara yuvarlanmış.",
 "[KISSA] Kopmuş ip kumda yatıyor; ileride HZ. EBÛ BEKİR ile HZ. BİLAL yan yana, arkadan, sabah ışığına doğru yürüyor.",
 "[KISSA] Medine'de şafak; HZ. BİLAL alçak, düz damlı kerpiç bir evin damında, arkadan, ellerini kulaklarına kaldırmış ezan okuyor. Aşağıda insanlar arkadan, ona doğru geliyor. Minare yok.",
 "[BUGÜN] Yusuf kalabalık bir sokakta herkes ters yöne yürürken tek başına, sakin ve kararlı kendi yönünde yürüyor; üstüne sıcak ışık düşüyor."]),
"s15": ("Hz. Eyyûb'un duası", ESKI,
"- Bu hikâyede HZ. EYYÛB HİÇ GÖSTERİLMEZ: bedeni, eli, ayağı, gölgesi, silueti yok. Onun yerine boş mekân, eşya ve doğa çizilir.\n- AİLE: farklı boylarda, toprak ve yeşil tonlarında sade kıyafetli insanlar; çok uzakta ve arkadan.", [
 "[KISSA] Issız bir tepede küçük, sade kerpiç bir ev; kapısı aralık, içeriden zayıf bir kandil ışığı sızıyor. Çevrede kimse yok, gece mavisi ile turuncu karışıyor.",
 "[KISSA] Evin içi, bomboş: yerde düzgün serilmiş sade bir hasır yatak, yanında toprak su testisi, duvarda asılı bir hırka. Pencereden ince bir ışık giriyor.",
 "[KISSA] Uzun, boş bir sofra; dizili kil tabaklar ve boş minderler. Eskiden kalabalık olan evin sessizliği.",
 "[KISSA] Aynı pencereden dört mevsim: tek karede yan yana dört kâğıt katmanı; çiçekli dal, yeşil dal, sararmış dal, kuru dal. Zamanın geçişi.",
 "[KISSA] Gece, evin üstünde sonsuz yıldızlar; damdan göğe doğru yükselen ince, altın kâğıt zerreleri bir dua gibi süzülüyor. İnsan yok.",
 "[KISSA] Çatlamış kupkuru toprak, yakın çekim; tam ortasında ilk su damlası parlıyor ve çatlakların arasından ışıltı yükseliyor.",
 "[KISSA] Topraktan fışkıran berrak, serin bir pınar; su güneşte parlıyor, çevresinde ilk yeşil filizler çıkıyor. İnsan yok.",
 "[KISSA] Pınarın çevresi yemyeşil bir bahçeye dönmüş, su küçük bir dereye akıyor; kenarda bir testi ve kuruması için asılmış tertemiz beyaz bir örtü.",
 "[KISSA] Çok uzakta, yoldan eve doğru gelen kalabalık AİLE, küçük ve arkadan; evin kapısı ardına kadar açık, bacasından duman tütüyor, güneş doğuyor.",
 "[BUGÜN] Yusuf gece odasında, yatağının kenarında, avuçlarını açmış dua ediyor; gözleri yaşlı ama yüzü huzurlu. Pencerede ay ışığı."]),
"s16": ("Rûme kuyusu", "Dönem 7. yüzyıl Medine'si.",
"- HZ. OSMAN: orta boylu, geniş omuzlu, açık sarı uzun elbise, koyu yeşil aba, beyaz sarık. Yalnız arkadan.\n- MÜSLÜMANLAR: sade krem, kahve ve gri kıyafetler; arkadan.", [
 "[KISSA] Çöl güneşi altında taş örgülü tek bir kuyu; çevresinde elleri boş kovalı uzun bir insan sırası, hepsi arkadan. Kuyunun içinden mavi bir ışıltı yükseliyor.",
 "[KISSA] Mekke'den Medine'ye uzanan yolda az eşyalı küçük bir kafile, arkadan; geride kerpiç evler küçülüyor, ellerinde yalnız birer bohça.",
 "[KISSA] Yakın çekim: kupkuru bir toprak testi ve ters çevrilmiş boş bir tahta kova; dipte tek bir damla.",
 "[KISSA] Boş, sade kerpiç bir mescidin girişinden yükselen nur ışıması; önünde oturan Müslümanlar arkadan, hepsi ışığa dönük, dinliyor.",
 "[KISSA] HZ. OSMAN kalabalığın arasından ayağa kalkmış, arkadan; önünde uzakta kuyuya giden ışıklı yol.",
 "[KISSA] Kuyunun başında, taşın üstünde açık duran dolu bir para kesesi; HZ. OSMAN arkadan, keseyi bırakıp elini çekiyor. Karşıda kuyunun sahibi uzakta, sırtı dönük.",
 "[KISSA] Yakın çekim: kuyudan yukarı çekilen, ağzına kadar berrak suyla dolu tahta kova; su taşıp ışıkta parlıyor, kenarında farklı insanların uzanan elleri.",
 "[KISSA] Kuyu başında zengin, yoksul ve yolcu kıyafetli insanlar aynı sırada, arkadan. HZ. OSMAN da elinde kendi kovasıyla sıranın içinde, öne geçmemiş.",
 "[KISSA] Yıllar sonra, akşam; HZ. OSMAN sade kerpiç evinin damında, arkadan. Aşağıda evin çevresini sarmış kalabalık çok uzakta ve küçük. Silah yok.",
 "[BUGÜN] Yusuf sıcak bir günde, yol kenarında çalışan bir işçiye soğuk su uzatıyor; işçi arkadan görünüyor, Yusuf gülümsüyor."]),
"s17": ("Hz. Hatice'ye vefa", "Dönem 7. yüzyıl Medine'si.",
"- Bu hikâyede HZ. HATİCE ve PEYGAMBER EFENDİMİZ HİÇ GÖSTERİLMEZ. Onların yerine boş mekân, eşya ve ışık çizilir.\n- HZ. ÂİŞE: koyu mor, baştan ayağa örten bol kıyafet. Yalnız tam arkadan ve uzaktan.\n- YAŞLI HANIMLAR: koyu yeşil ve kahverengi, baştan ayağa örten kıyafetler. Tam arkadan.\n- TAŞIYAN GENÇ: krem elbise, kahverengi kuşak. Arkadan.", [
 "[KISSA] Sade kerpiç bir evin kapısı açık, içeriden nur ışıması süzülüyor. TAŞIYAN GENÇ, üstü temiz bezle örtülü bir sepetle kapıdan uzaklaşıp sokağa yürüyor, arkadan.",
 "[KISSA] Boş bir oda; pencerenin önünde bir köşede sade bir kadın örtüsü ve basit bir kolye duruyor. Üstlerine sıcak ikindi ışığı düşüyor. İnsan yok.",
 "[KISSA] Yakın çekim: ahşap tezgâhta bezlere sarılmış, eşit bölünmüş paketler ve sıra sıra küçük sepetler. Çiğ et ya da kan görünmüyor.",
 "[KISSA] Medine sokağı; bir evin eşiğinde YAŞLI HANIM sepeti almış, tam arkadan görünüyor. TAŞIYAN GENÇ yanından uzaklaşıyor.",
 "[KISSA] Kuşbakışı Medine; tek bir kerpiç evden çevredeki birkaç eve uzanan ince altın ışık yolları. Akşamüstü.",
 "[KISSA] Avluda HZ. ÂİŞE tam arkadan, bir hurma ağacının yanında durmuş; ileride açık bir kapıdan nur ışıması görünüyor.",
 "[KISSA] Gece, eski Mekke evi; kapı aralığından nur ışıması sızıyor, eşikte katlanmış sıcak bir örtü ve yanan kil kandil. İnsan yok. Zor günlerdeki dayanağı anlatıyor.",
 "[KISSA] Issız bir dağ yolunda taşın üstüne bırakılmış bir su tulumu ve bezli bir azık bohçası; yukarıda mağaranın ağzından nur ışıması. İnsan yok.",
 "[KISSA] Yıllar geçmiş: aynı pencere önündeki örtü ve kolye, şimdi yanında açmış bir gül; dışarıda mevsim değişmiş, ışık hâlâ aynı yere düşüyor.",
 "[BUGÜN] Yusuf yaşlı bir amcanın kapısını çalmış, elinde küçük bir tatlı kutusu; amca yandan, gülümsüyor. Duvarda eski, boş bir fotoğraf çerçevesi var."]),
"s18": ("Kabirde ilk soru", "Zaman belirsiz, sakin bir kır mezarlığı.",
"- UĞURLAYANLAR: sade koyu kıyafetli beş altı erkek. Yalnız arkadan.\n- Mezardaki kişi hiç gösterilmez; beden, kefen, iskelet yok.", [
 "[KISSA] Toprak seviyesinden, çok alçak açı: ön planda mezarın yumuşak toprağı ve çiçekler; ileride uzaklaşan UĞURLAYANLAR'ın ayakları ve sırtları. Ilık ikindi ışığı.",
 "[KISSA] Yakın çekim: toprak yolda art arda kalan ayak izleri, mezardan uzağa doğru gidiyor; üstlerine ağaç gölgesi düşüyor.",
 "[KISSA] Geniş açı: selvilerin arasında tek başına kalmış yeni bir mezar; UĞURLAYANLAR uzakta mezarlık kapısından çıkıyor, küçücük ve arkadan. Gün batımı.",
 "[KISSA] Toprağın altı, kâğıt katmanlarıyla kesit gibi: üstte kökler ve çiçekler, altta küçük, boş, sakin bir oda. İçi loş ama korkutucu değil. İnsan yok.",
 "[KISSA] Aynı küçük boş odaya yukarıdan iki ayrı, biçimsiz, yumuşak mavi-beyaz ışık iniyor. İnsan biçimi, yüz, kanat yok.",
 "[KISSA] Odanın duvarı bir pencere gibi açılıyor; dışarıda yemyeşil bahçeler, nehirler ve ışık. İnsan yok.",
 "[KISSA] Oda genişlemiş, uçsuz bucaksız aydınlık bir çayıra dönmüş; toprak katmanları ufka kadar açılmış, her yer çiçek. İnsan yok.",
 "[KISSA] Çayırın ortasında yumuşacık, bembeyaz, boş bir döşek; üstüne sakin bir ay ışığı düşüyor, çevrede ateş böcekleri. Tam bir huzur, insan yok.",
 "[KISSA] Karşılaştırma için sade, sisli, gri tonlu bir yol ayrımı; boş bir yol işareti direği, üstünde hiçbir şey yazmıyor. Kimse yok, korkutucu değil.",
 "[BUGÜN] Yusuf sabah penceresinin önünde, elini kalbine koymuş, gözleri kapalı, sakin bir gülümsemeyle salavat getiriyor; içeri altın ışık doluyor."]),
}

def prompt(k):
    ad, donem, kisi, s = B[k]
    liste = "\n".join(f"{i}. {x}" for i, x in enumerate(s, 1))
    return f'"{ad}" için 10 ayrı görsel üret.\n\n' + ORTAK.replace("{DONEM}", donem).replace("{KISI}", kisi) + f"\n\nSAHNELER:\n{liste}\n\n" + SON.replace("{K}", k)

md, kart = ["# Sabah Shorts S11–S18 — Gemini promptları (üretici: gemini_yap2.py)\n"], []
for k, (ad, _, _, s) in B.items():
    p = prompt(k)
    assert len(s) == 10 and all(x.startswith(("[KISSA]", "[BUGÜN]")) for x in s) and "{" not in p, k
    md.append(f"## {k.upper()} {ad}\n\n```\n{p}\n```\n")
    kart.append(f'<section><h2>{k.upper()} · {html.escape(ad)}</h2><button>Promptu kopyala</button><textarea readonly aria-label="{html.escape(ad)} promptu">{html.escape(p)}</textarea></section>')
open("gemini-promptlari-2.md", "w", encoding="utf-8").write("\n".join(md))
open("Nur_Yolu_Sabah_8_Gemini.html", "w", encoding="utf-8").write("""<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Nur Yolu Sabah: 8 Gemini Promptu</title>
<style>body{font:17px/1.5 system-ui,sans-serif;max-width:760px;margin:auto;padding:20px 16px;background:#faf5ea;color:#2c2a22}h1{font-size:24px}h2{font-size:19px;margin:0 0 10px}section{background:#fff;border:1px solid #e2d8c1;border-radius:12px;padding:16px;margin:16px 0}button{font:600 17px system-ui;width:100%;padding:13px;border:0;border-radius:9px;background:#2f6b4a;color:#fff;cursor:pointer}button.ok{background:#a4561c}textarea{box-sizing:border-box;width:100%;height:170px;margin-top:10px;font:14px/1.45 system-ui;color:inherit;background:#faf5ea;border:1px solid #e2d8c1;border-radius:8px;padding:10px}</style>
<h1>Nur Yolu Sabah: 8 Gemini promptu</h1><p>Her video için yeni bir Gemini sohbeti aç, promptu yapıştır. Her prompt 10 görsel üretir.</p>""" + "".join(kart) + """
<script>document.querySelectorAll('section').forEach(s=>{const b=s.querySelector('button'),t=s.querySelector('textarea');b.onclick=async()=>{let ok=true;try{await navigator.clipboard.writeText(t.value)}catch(e){t.focus();t.select();ok=document.execCommand('copy')}b.textContent=ok?'Kopyalandı':'Metin seçildi, elle kopyala';b.className='ok'}})</script></html>""")
print(len(B), "prompt,", sum(len(v[3]) for v in B.values()), "görsel; en uzun", max(len(prompt(k)) for k in B), "karakter")
