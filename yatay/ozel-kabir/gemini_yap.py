import re,os,json
BAS="Bir YouTube belgeseli için {n} ayrı görsel üretmeni istiyorum. Her madde AYRI bir görsel olacak; kolaj, panel ya da bölünmüş kare yapma. Hepsi aynı tarzda ve aynı kurallara uygun olsun.\n\n"
Y="""ORTAK TARZ: Sinematik, gerçekçi yağlı boya tarzında belgesel resmi; görünür ama ince fırça dokusu, zengin ayrıntı, doğal malzeme. Yatay 16:9. Renkler: koyu gece laciverdi, toprak kahvesi, sıcak amber ve krem. Işık yumuşak ve yönlü; gölgeler derin ama içindeki ayrıntı seçilir, görsel simsiyah olmaz. Ana öğe net ve büyük, televizyondan uzaktan bakınca hemen anlaşılır. Aynı dünyanın parçası gibi dursunlar.

HAVA: Ağırbaşlı, sessiz, düşündüren ve ümit veren. Korku filmi görünümü yok.

KESİN YASAK: Ceset, kefenli beden, tabut içi, iskelet, kan, böcek, çürüme, hayalet, melek, kanatlı varlık, insan biçiminde ışık, ışık topu, hale, siluet biçiminde duman. Peygamber çizilmez. Kadın yüzü gösterilmez; kadınlar kapalı ve sade giyimli. Görselde hiçbir yazı, harf, rakam, plaka, logo ya da filigran yok; telefon ekranlarında okunabilir hiçbir şey yok.
"""
KER="""
KEREM (adı geçen her görselde AYNI kişi): 35 yaşında, sıradan bir Türk erkeği; kısa koyu kahverengi saç, kısa düzgün koyu sakal, buğday ten, orta yapılı; üstünde koyu lacivert düz kumaş ceket, içinde açık gri düz gömlek (kravatsız), altında koyu gri pantolon, siyah sade ayakkabı. Yüzü, saçı, sakalı ve kıyafeti hiçbir görselde değişmez.

EŞYA (hep aynı): Kerem'in telefonu siyah, ince, kılıfsız. Evdeki masa koyu ceviz ahşap, düz ve sade; üstünde ince belli bir çay bardağı.
"""
KAB="""
KABİR KURALI: Toprak duvarlar kuru, katmanlı, sıcak kahverengi; içinde küçük taşlar. Bütün kabir görsellerinde aynı toprak. İçinde kimse ve hiçbir eşya yok.
"""
K="""ORTAK TARZ: Katmanlı kâğıt-kesim dokulu illüstrasyon; üst üste binmiş kesilmiş kâğıt katmanları, katmanlar arasında yumuşak gölge, belirgin kâğıt dokusu. Yatay 16:9. Sıcak turuncu, zeytin yeşili ve krem tonlar, koyu kahverengi gölgeler. Derinlik için en az dört katman: ön plan, orta plan, uzak tepeler, gökyüzü. Ana öğe net ve büyük, televizyondan uzaktan bakınca hemen anlaşılır.

YER VE ZAMAN: 7. yüzyıl Arabistan'ı, Medine çevresi: hurma ağaçları, taşlı toprak, uzakta alçak düz damlı kerpiç evler, çıplak tepeler. Kabirler yalnız alçak toprak tümsek; mezar taşı, yazı, süs yok.

İNSAN KURALI: Sahabeler yalnız TAM ARKADAN ya da çok uzaktan görünür. Hepsi yan yana durur ya da oturur, HEPSİ kameradan uzağa, ufka doğru bakar; birbirlerine ya da ortaya dönmezler. Başlarını sağa sola çevirmezler. Sarığın arkası bütün başı ve enseyi kaplar. Yüz, yanak, burun, sakal, göz, kulak HİÇ görünmez; yandan görünüm (profil) YASAK. Kenarda duranlar da tam arkadan görünür. Kıyafetleri sade, bol, krem ve toprak renginde; başlarında sarık. Kadın çizilmez.

EN ÖNEMLİ KURAL: Peygamber Efendimiz hiçbir şekilde çizilmez; bedeni, eli, gölgesi, kıyafeti görünmez. Maddede "nur" yazıyorsa: BOŞ topraktan yükselen, eni boyundan geniş, alçak ve yumuşak, beyaz-altın bir ışıma; sabah sisi gibi yere yayılır, kenarı belli değildir, yukarı ve yanlara doğru yavaşça söner, içinde ince altın tozlar uçuşur, çevredeki toprağı aydınlatır, sahnenin en parlak yeridir. Işık sütunu, gökten inen huzme, alev, ateş, kıvrılan duman, top, küre, güneş diski, hale ya da insan biçimi DEĞİLDİR. Kabrin üstünden ya da içinden ÇIKMAZ.

KESİN YASAK: Melek, kanatlı varlık, ceset, kefen, kan, korku görüntüsü, minare, kubbe, hilal, cami benzeri yapı, camlı pencere, camlı fener, mum, modern eşya. Aydınlatma yalnız güneş, ay, yıldız, ateş ya da kil kandil. Görselde hiçbir yazı, harf, rakam, logo ya da filigran yok.
"""
SON="\nÇÖZÜNÜRLÜK: Her görseli en yüksek çözünürlükte (en az 2688x1512) üret; küçültme, sıkıştırma yapma.\n\nGÖRSELLER:\n\n"
BIT="\nGörselleri yukarıdaki numara sırasıyla, tek tek ver.\n"
D={
'k00':"Kerem'in referans görseli: sade, düz koyu gri zemin önünde, belden yukarısı, kameraya dönük, sakin ve biraz yorgun ifade. Yumuşak ön ışık, yüz ve kıyafet net. Sonraki görsellerde bu kişi aynen kullanılacak.",
'k07':"Kerem sabah evinin kapısından telaşla çıkıyor; bir eli kapı kolunda, öbür elinde telefonu. Yüzü yandan-önden net görünüyor, geç kalmış bir ifade. Arkada sade bir ev girişi, soğuk gri sabah ışığı.",
'k09':"Kerem eski bir apartmanın merdivenlerinden hızla iniyor; geniş açı, alttan bakış, ceketi hafif savrulmuş. Merdiven penceresinden soğuk sabah ışığı giriyor.",
'k10':"Çok yakın plan: Kerem'in iki eli telefonu tutuyor; ekran soğuk mavi-beyaz parlıyor, üst üste binmiş boş bildirim baloncukları var, hiçbirinde yazı ya da rakam yok. Arka planda bulanık sabah trafiği. Ekranın sağ üstünde boş, sade bir alan kalsın.",
'k11':"Yakın plan, sabit: Kerem'in sağ eli telefonu dik tutuyor, ekranda yumuşak yeşil-beyaz bir gelen arama ışığı var, yazı yok. Başparmağı telefonun yan tuşunun hemen yanında. Lacivert ceketin kolu görünüyor, yüz yok. Arkada bulanık gri sabah.",
'k12':"Yakın plan: Kerem'in eli krem renkli kapalı bir zarfı ahşap çekmeceye bırakıyor; çekmece yarı açık. Yandan gelen soğuk gün ışığı. Yüz yok.",
'k13':"Kerem bir ofis masasında yandan, başını ekrana eğmiş çalışıyor. Yanındaki büyük pencereden sıcak ikindi ışığı ve uzakta bulanık bir şehir silueti giriyor. Pencere ışığı onun üstüne düşmüş, o fark etmiyor.",
'k14':"Akşam karanlığında boş ve sessiz bir ev odası. Koyu ceviz masanın ortasında siyah telefon duruyor, ekranı soğuk mavi-beyaz parlıyor ama üstünde hiçbir şey okunmuyor. Yanında yarım kalmış ince belli çay bardağı. Arkada koyu pencere ve uzak, bulanık şehir ışıkları. İnsan yok.",
'k88':"k14'teki aynı ceviz masa, bu kez sabahın ilk soluk ışığında: telefonun ekranı sönmüş, çay bardağı boş, sandalye masaya yaslanmış. Farklı açıdan, biraz yukarıdan. İnsan yok, sessizlik hissi.",
'k90':"Aynı ceviz masada ekranı aşağı gelecek şekilde ters çevrilmiş siyah telefon, yanında buharı tüten taze bir çay. Sıcak sabah güneşi masaya vuruyor. Yakın plan, huzurlu.",
'k08':"Sabah mutfağı: tezgâhta yarım bırakılmış ince belli bir çay ve ısırılmış bir dilim ekmek; arkada sandalyenin arkasına asılı koyu lacivert ceketi çekip alan bir erkek eli. Kolunda YALNIZ açık gri gömlek kolu var; üstünde ceket yok, çünkü ceketi şimdi alıyor. Soğuk sabah ışığı, yüz yok.",
'k15':"Yarı açık bir oda kapısının eşiğinden bakış: içeride yan yana duran üç yakın, TAM arkadan, başları öne eğik, hiçbiri yana dönmüyor: solda beyaz saçlı yaşlı bir adam gri yelekli, ortada geniş omuzlu, kel bir adam kahverengi kazaklı, sağda koyu renk bol giysili, başörtülü bir kadın. Yanak ve burun görünmez. Neye baktıkları görünmüyor, yatak kadrajda yok. Pencereden soluk akşam ışığı.",
'k16':"Yakın plan: hafif esintiyle içeri dolan ince beyaz tül perde; arkasında soluk altın akşam ışığı. Oda boş ve sessiz.",
'k20':"Akşamüstü sade bir oda: pencerenin yanında, duvar dibinde tek başına duran boş ahşap bir sandalye. Işık sandalyenin yanındaki boş zemine düşüyor. Ön planda bulanık bir perde kenarı, ortada sandalye, arkada pencere; katmanlar belirgin. İnsan yok, yatak yok.",
'k22':"Geniş, sakin bir akşam göğü: alçak bulutların altı son güneşle amber, üstü lacivert. Altta ince, koyu bir ufuk çizgisi. İnsan ve bina yok.",
'k23':"İki yanı selvi ağaçlı bir mezarlık yolunda yürüyen kalabalık bir erkek cemaati; çok uzaktan ve tam arkadan. Omuzlarda yeşil örtülü sade bir tabut uzakta küçük görünüyor. Sabah sisi, yumuşak ışık. Yüz yok.",
'k25':"Bir ev kapısının önünde, paspasın çevresinde yan yana dizilmiş çok sayıda farklı ayakkabı: erkek, kadın ve çocuk ayakkabıları. Kapı aralık, içeriden sıcak ışık sızıyor. İnsan yok.",
'k26':"Yağmur sonrası ıslak bir sokakta park etmiş koyu gri, sade bir otomobil; plakası görünmüyor. Yan camdan boş sürücü koltuğu ve yolcu koltuğunda ekranı sönük siyah telefon seçiliyor. Alacakaranlık, insan yok.",
'k27':"Uçsuz bucaksız sade bir arazide tek başına uzanan toprak yol, ufka doğru incelerek gidiyor. Ufukta ince sıcak bir ışık çizgisi. İnsan, araç, bina yok.",
'k28':"Kalın, eski, kapalı bir ahşap kapı; demir kulpu ve kilidi var, altından ince bir ışık çizgisi sızıyor. Kapı tam karşıdan, çevresi taş duvar. Ön planda taş zemin, ortada kapı, yanlarda gölgeli duvar; derinlik belirgin.",
'k01':"Kamera sade bir kabrin içinden tam yukarı bakıyor. Dört yanda katmanlı kahverengi toprak duvarlar; üstte dar dikdörtgen bir açıklıktan güçlü altın-amber gün batımı ışığı giriyor. Açıklığın kenarından ince toprak dökülmeye başlamış, taneler ışıkta parlıyor. İnsan, el, kürek yok. Sol üst bölge koyu ve sade, sağ alt köşe boş.",
'k02':"Yer seviyesinden, alacakaranlıkta sade toprak bir mezarlık yolu. İki erkeğin yalnız diz altı arkadan görünüyor: koyu pantolon paçaları ve sade siyah ayakkabılar; kameradan uzağa doğru yürüyorlar. Ayaklarının çevresinde hafif toz, ufukta amber ışık. Üst bedenler ve yüzler kadraj dışında.",
'k03':"Yere çok yakın kamera: ön planda yeni atılmış nemli toprağın kenarı; ondan uzaklaşan net ayakkabı izleri boş toprak yolda kıvrılıp ufka gidiyor. Alçak amber güneş izlerin kenarlarını parlatıyor. İnsan yok.",
'k04':"Kabrin içinden yandan bakış: önde bulanık toprak kenarı, ortada dokusu net bir toprak duvar, arkada derinleşen koyu boşluk. Kaynağı görünmeyen çok hafif, ılık bir aydınlık duvarın bir bölümüne yayılmış. Boş ve sessiz.",
'k34':"Gece, yukarıdan bakış: ay ışığında sade bir mezarlıkta yeni kapanmış alçak bir toprak tümsek. Çevrede birkaç kuru ot, uzakta selvilerin koyu gövdeleri. Mezar taşı ve yazı yok, insan yok.",
'k36':"Neredeyse karanlık bir kabir duvarı, tam karşıdan ve sabit: toprağın katmanları ve küçük taşlar soğuk lacivert bir loşlukta zar zor ama açıkça seçiliyor. Işık kaynağı, huzme, şekil yok. Kadraj sade ve dengeli.",
'k44':"Aynı kabir duvarının çok yakın planı: toprak taneleri, ince kök uçları ve küçük bir taş, yandan gelen çok hafif ılık ışıkla kabartma gibi görünüyor. Ön kenar bulanık, orta net.",
'k47':"İki yanı yüksek toprak duvar olan dar ve boş bir geçit; soğuk gri-mavi ışık, ileride karanlığa karışıyor. Ön duvarlar bulanık, orta bölüm net, arka koyu; derinlik belirgin. İnsan yok.",
'k52':"Kabir duvarının geniş görünüşü: soldan sağa doğru soğuk lacivertten sıcak ambere dönen yumuşak bir aydınlık yayılıyor. Işık kaynağı ve huzme görünmüyor. Havada birkaç altın toz tanesi. Ümitli bir an.",
'k64':"İki koyu, pürüzlü taş duvarın birbirine çok yaklaştığı, ileride iyice daralan bir geçit; üstte ince, soluk gri bir gökyüzü çizgisi. Soğuk renkler. Ön duvarlar bulanık, orta net. İnsan ve korkutucu şekil yok.",
'k54':"Koyu toprak bir duvarda, yerden başlayan, insan boyundan yüksek, sade ve kapısız bir GEÇİT; pencere değil, eşiği yerle aynı hizada, içinden yürünüp geçilebilir. Geçidin ötesinde sabah ışığında yemyeşil bir vadi, ince bir su ve ağaçlar var; yeşillik eşikten başlıyor. Işık içeri, toprak zemine yumuşakça taşıyor. Kapı kanadı, bina, insan yok.",
'k55':"Ön planda iki yanda koyu toprak duvarların kenarı; aralarındaki geniş açıklıktan göz alabildiğine uzanan, hafif sisli, altın ışıklı yeşil bir ova ve uzak tepeler görünüyor. Ferahlık hissi. İnsan, bina, yol yok.",
'k59':"Aydınlık, geniş bir çayırın içinden ufka uzanan ince toprak patika; iki yanda alçak çiçekler, ileride altın sabah sisi. Ön planda bulanık otlar, ortada patika, arkada ışıklı ufuk; derinlik belirgin. Patikada kimse yok.",
'k60':"Sade taş bir odanın açık kapı eşiği; dışarıdan içeriye sıcak, yumuşak gün ışığı düşüyor, eşikte ve zeminde uzun ışık alanı var. Kapıda ve odada kimse yok, gölge de yok.",
'k18':"Bulutların üstünden görünen gün doğumu: ufukta doğan güneş, altın ve krem ışık tabakaları, sonsuz sakin gökyüzü. Figür, kanat, ışık huzmesi, insan biçiminde bulut yok.",
'k19':"Taş bir sedirin üstünde özenle katlanmış, tertemiz, sade beyaz bir kumaş; yanında birkaç taze beyaz çiçek ve küçük yeşil yaprak. Yumuşak altın sabah ışığı. İnsan ve beden biçimi yok, kumaş düz katlı.",
'k21':"Çok yakın plan: eğik duran sade toprak bir testinin ağzı; kenarında büyümüş, altın ışığı yansıtan tek berrak su damlası düşmek üzere. Arka plan koyu, sıcak ve bulanık. El yok.",
'k56':"Tek başına duran büyük, yaşlı ve sağlam bir ağaç; toprağın altındaki geniş, derin kökleri kesit gibi görünüyor, dalları göğe yayılmış. Sabah ışığı. Üstte açık gökyüzü, altta kökler ve toprak katmanları.",
'k46':"Gece, sade bir oda: ahşap rahlenin üstünde koyu yeşil deri ciltli, kapalı bir Kur'an-ı Kerim; kapağında yazı ve süs yok. Yandan sıcak bir lamba ışığı düşüyor. Saygılı ve sakin bir hava, insan yok.",
'k96':"Çok geniş, sade bir sabah göğü: altta ince, koyu bir tepe çizgisi, üstte krem ve açık maviye dönen temiz gökyüzü, birkaç ince bulut. Kadrajın büyük bölümü boş gökyüzü. Kuş, insan, bina yok.",
'k50':"İstanbul'da vapur iskelesi önündeki geniş meydanda akşamüstü akıp giden kalabalık; YALNIZ erkekler var, sade kışlık kıyafetli, hepsi hareketten iyice bulanık, yüzleri seçilmiyor. Tam ortada kımıldamadan duran tek bir erkek, tam arkadan, kahverengi paltolu ve gri bereli; yalnız o net. Arkada bulanık deniz ve martılar. Avrupa şehri, gotik bina, tabela, yazı, cami yok.",
'k51':"Gece, yüksek bir katın penceresi: camın ardında şehrin bulanık ışıkları; cama dayanmış bir erkek elinin yakın planı, kolunda kahverengi kazak. Camda HİÇBİR yansıma yok: yüz, baş, omuz, siluet görünmez, cam temiz. Düşünceli, sakin bir hava.",
'k62':"Gece, eski ve sessiz bir mahalle sokağı: ahşap bir ev kapısının eşiğine bırakılmış bez torba, içinden taze ekmek görünüyor. Uzaktaki sokak lambasının sıcak ışığı yalnız kapının önünü aydınlatıyor. İnsan yok.",
'k63':"Yakın plan: iki erkek elinin samimi tokalaşması; biri yaşlı, biri genç eli. Kollar sade kahverengi ve gri. Arkada sıcak, bulanık ikindi ışığı. Yüz yok.",
'k76':"Karanlık odada bir elin tuttuğu telefon; ekranda üst üste duran boş, yazısız mesaj baloncukları parlıyor, soğuk ışık parmaklara vuruyor. Çevre koyu lacivert. Yüz yok.",
'k81':"Gece, tepeden görünen sessiz bir mahalle; bütün evler karanlık, yalnız bir evin tek penceresi sıcak ışıkla yanıyor. Lacivert gökyüzü, birkaç yıldız. İnsan yok.",
'k85':"Sade bir odada yere serilmiş, desensiz sayılacak kadar sade lacivert-krem bir seccade; pencereden giren sıcak akşam ışığı üstüne düşüyor. Havada ince tozlar. İnsan yok.",
'k87':"Sade bir odada seccade üstünde, namazın oturuşunda duran bir erkek; kamera tam arkasında, yüzü hiç görünmüyor. Üstünde bej düz bir gömlek, başında takke. Önündeki duvara yumuşak lamba ışığı düşüyor.",
'k89':"Güne uyanan bir Türk mahallesi: kırmızı kiremitli çatılar, açılan bir pencere, balkonda çiçekler, sokağa düşen ilk sıcak güneş ışığı. Geniş açı, huzurlu. Tabela ve yazı yok.",
'k91':"Yakın plan: yaşlı bir kadının kırışık elleri eski, sade bir telefonu tutuyor; kucağında örgüsü, kolunda bol, sade çiçekli kumaş. Pencereden sıcak gün ışığı. Yüz ve saç görünmüyor.",
'k92':"Yakın plan: bir erkeğin eli krem renkli zarfı başka bir erkeğin açık avucuna uzatıyor. Arkada sıcak, bulanık bir dükkân önü. Yüz yok, para görünmüyor.",
'k93':"Kapı eşiğinde yalnız ayaklar ve eller: bir erkek eğilmiş siyah ayakkabısını giyiyor, açık kapıdan içeri amber akşam ışığı doluyor. Yüz kadraj dışında.",
'k94':"Sade bir oda, pencere ardına kadar açık; tül perdeler hafif kıpırdıyor, güçlü ve temiz sabah güneşi bütün odaya doluyor, zeminde uzun ışık alanları var. Ön planda bulanık perde, ortada pencere, arkada aydınlık gökyüzü; derinlik belirgin. İnsan yok.",
'kapak-b':"Kapak görseli: yere çok yakın kamera, ön planda taze kahverengi toprakta büyük ve net ayakkabı izleri; izler sağa kıvrılan boş bir toprak yolda uzaklaşıyor. Ufukta alçalan güneşin amber ışığı izlerin kenarlarını parlatıyor, gökyüzü koyu lacivert. Sol üst bölge sade ve koyu, sağ alt köşe boş ve koyu. İnsan, ayak, bina, mezar taşı yok.",
'k17':"Gece, açık havada yan yana tek sıra hâlinde yere oturmuş yedi sahabe; kamera tam arkalarında, yalnız sırtları ve sarıklarının arkası görünüyor, hepsi karşıdaki yıldızlı ufka bakıyor. Önlerinde uzakta küçük bir ateşin sıcaklığı yere vuruyor.",
'k29':"Boş, geniş bir toprak yolda tek sıra ayak izi; izler yolun ortasında birden bitiyor, ötesi dümdüz ve el değmemiş. Alçak güneş, uzun gölgeler. İnsan yok.",
'k31':"Gün batımında alçak bir toprak kabrin başında tek başına duran bir sahabe; tam arkadan, orta-uzak plan, başı öne eğik, krem renkli bol giysi ve sarık. Uzakta hurmalar ve tepeler.",
'k32':"Aynı mezarlığın çok geniş görünüşü: uzakta küçücük iki kişi kabrin yanında yan yana duruyor, ikisi de arkadan; ön planda büyük kuru otlar ve taşlar. Turuncu-krem gökyüzü.",
'k48':"Sade, alçak bir ahşap sehpanın üstünde kapalı duran, kalın, koyu kahverengi deri ciltli eski bir kitap; kapağında yazı yok. Yanında kamış kalem ve küçük bir hokka. Kil kandilin sıcak ışığı.",
'k58':"Kerpiç bir odada duvar nişine dizilmiş eski deri ciltli el yazmaları, önde yanan kil kandil. Ciltlerin sırtında yazı yok. Sıcak ışık ve uzun gölgeler, insan yok.",
'k66':"Açık bir mezarlık alanında yan yana tek sıra hâlinde yere oturmuş altı sahabe, tam arkadan, hepsi ileri bakıyor. Önlerinde, uzaktaki alçak bir toprak tümseğin YANINDAKİ boş düzlükten nur yükseliyor. Nurun içinde ya da altında kimse ve hiçbir eşya yok; tümseğin kendisi ışıksız.",
'k69':"Hurmalıkların arasından geçip uzaktaki sade bir mezarlığa giden kıvrımlı toprak yol; öğle sonrası ışığı, uzun gölgeler. İnsan yok.",
'k70':"Ön planda yan yana iki alçak toprak kabir, ikisi de ışıksız ve sade. Onlardan ayrı, arkadaki toprak yolun boş bir yerinden nur yükseliyor ve yolu aydınlatıyor. İnsan yok, gölge yok.",
'k73':"Eski, sade, iki kefeli bir terazi yakın planda: bir kefede küçücük koyu bir taş var ve o kefe iyice aşağı inmiş; öbür kefede kocaman ama hafif bir hurma yaprağı demeti yukarıda kalmış. Arkada sade kâğıt tepeler.",
'k74':"Temizlik için hazırlanmış sade bir köşe: toprak ibrik, yanında içi berrak su dolu toprak bir leğen ve katlanmış temiz bir bez. Suyun üstünde güneş parıltısı. İnsan yok.",
'k75':"Yan yana iki kerpiç ev; ortak duvarlarından toprağa kadar inen derin bir çatlak iki evi birbirinden ayırmış. Bir ev sıcak turuncu, öbürü soğuk zeytin yeşili. İnsan yok.",
'k77':"Ön planda solda yemyeşil, taze yapraklı büyük bir hurma ağacı; sağda, ağaçtan ayrı boş düzlükten alçak ve geniş bir nur yükseliyor, yaprakların altını sıcak ışıkla aydınlatıyor. Gökyüzü sade ve ışıksız, yukarıdan inen ışık yok. İnsan ve el yok.",
'k78':"Yan yana iki alçak toprak kabir, yakın-orta plan; her birinin üstünde toprağa konmuş birer taze, yemyeşil yarım hurma dalı var. Sıcak ikindi ışığı, uzun gölgeler. İnsan ve el yok.",
'k80':"Aynı iki kabir çok uzaktan, gün batımında: küçük iki tümsek ve üstlerindeki yeşil dallar, çevrede geniş boş arazi, turuncu-krem büyük gökyüzü. İnsan yok, sakin ve merhametli bir hava.",
'k83':"Akşamüstü yan yana tek sıra hâlinde ayakta duran beş sahabe, TAM arkadan, hepsi ileri bakıyor. Önlerinde uzakta yeni kapanmış, alçak, IŞIKSIZ bir toprak kabir var. Kabrin sağ yanındaki boş düzlükten alçak ve geniş bir nur yükseliyor. Nurun içinde kimse yok.",
}
F=[(Y+KER,['k00','k07','k09','k10','k11','k12','k13','k14','k88','k90']),
(Y,['k08','k15','k16','k20','k22','k23','k25','k26','k27','k28']),
(Y+KAB,['k01','k02','k03','k04','k34','k36','k44','k47','k52','k64']),
(Y,['k54','k55','k59','k60','k18','k19','k21','k56','k46','k96']),
(Y,['k50','k51','k62','k63','k76','k81','k85','k87','k89','k91']),
(Y,['k92','k93','k94','kapak-b']),
(K,['k17','k29','k31','k32','k48','k58','k66','k69','k70','k73']),
(K,['k74','k75','k77','k78','k80','k83'])]
need=set()
for l in open('/tmp/ny/tablo.md'):
    m=re.match(r'\| (\d+) \|',l)
    if m and '| Kod |' not in l: need.add('k%02d'%int(m[1]))
al=[x for _,L in F for x in L]
assert len(al)==len(set(al)) and set(al)==set(D)
assert set(al)-{'k00','kapak-b'}==need,(set(al)^need)
kk={'k%02d'%int(m[1]) for l in open('/tmp/ny/tablo.md') if (m:=re.match(r'\| (\d+) \|',l)) and 'kâğıt-kesim' in l}
assert kk==set(F[6][1]+F[7][1]),kk^set(F[6][1]+F[7][1])
O='/home/claude/nur-yolu-videos/yatay/ozel-kabir/'; os.makedirs(O,exist_ok=True)
AD=['Kerem ve ev','Oda ve yol','Kabir','Ufuk ve ümit','Gece ve gündüz','Son sahneler ve kapak','Kâğıt-kesim 1','Kâğıt-kesim 2']
for i,(o,L) in enumerate(F,1):
    s=BAS.format(n=len(L))+o+SON+'\n\n'.join(f'{x}) {D[x]}' for x in L)+'\n'+BIT
    open(O+f'gemini-{i:02d}.txt','w').write(s)
    open(f'/home/claude/Kabir Görselleri {i} - {AD[i-1]}.txt','w').write(s)
    print(i,AD[i-1],len(L),len(s))
B='█'*60
out="KABİRDE İLK GECE: BÜTÜN GEMINI GÖRSELLERİ\n66 görsel ve 1 Kerem referansı ile 1 kapak, 8 prompt.\nHer prompt iki çizgi arasında. Sırayla kopyala, aynı Gemini sohbetine yapıştır.\n"
out=out.replace("66 görsel",f"{len(D)-2} görsel")
for i,(o,L) in enumerate(F,1):
    out+=f"\n\n{B}\nPROMPT {i} / {len(F)}: {AD[i-1]} ({len(L)} görsel)\n{B}\n\n"+open(O+f'gemini-{i:02d}.txt').read()
open('/home/claude/Kabirde İlk Gece - Bütün Gemini Promptları.txt','w').write(out); print(len(out),out[:260])
