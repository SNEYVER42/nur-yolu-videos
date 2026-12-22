"""B2 Gemini + Flow promptlarını üretir: python3 yatay/b02/prompt_yap.py"""
import os
D=os.path.dirname(os.path.abspath(__file__))
ORTAK='''Bir YouTube belgeseli için {n} ayrı görsel üretmeni istiyorum. Her madde AYRI bir görsel olacak; kolaj, panel ya da bölünmüş kare yapma. Hepsi aynı tarzda ve aynı kurallara uygun olsun.

ORTAK TARZ: Sinematik, gerçekçi yağlı boya tarzında epik tarih resmi; görünür fırça darbeleri, zengin ayrıntı. Yatay 16:9. Sıcak altın-amber ışık ile gece mavisi, tozlu çöl havası, derin gölgeler. Altıncı yüzyıl Arabistan'ı, Mekke: kayalık kahverengi dağlar, taş ağırlıklı alçak, düz damlı sade evler. Ana öğe net ve büyük, kadrajın ortasına yakın dursun; sahne çok karanlık olmasın. Görselde hiçbir yazı, harf, rakam, logo veya filigran olmasın. Kan, yara, ceset yok.

EN ÖNEMLİ KURAL: Peygamber Efendimiz hiçbir şekilde çizilmez. Hiçbir görselde bebek, çocuk, kundak, dolu ya da boş beşik, bebek eli veya bebeğe benzeyen sarılı kumaş YOK. Varlığı yalnız yumuşak, sıcak, altın-beyaz ışıkla hissettirilir. Doğum anı gösterilmez.

PEYGAMBER KURALI: Diğer peygamberlerin görünen her yeri (yüz, el, kol, ayak, saç, ten) parlak beyaz-altın nur ışığıdır; yalnız sade kıyafetleri görünebilir.

KİŞİ KURALI: Âmine, Abdülmuttalib ve diğer aile büyüklerinin yüzü ASLA görünmez: arkadan, uzaktan ya da siluet. Abdülmuttalib: uzun boylu, sırtı dik, beyaz sarıklı, sade beyaz-bej uzun kıyafetli yaşlı adam, her karede arkadan. Âmine: koyu lacivert uzun, bol elbise ve baş örtüsüyle tamamen kapalı genç kadın, her karede arkadan. Bütün kadınlar tamamen kapalı, bol ve sade kıyafetli, arkadan veya uzaktan. Erkek kalabalıklarının içinde kadın çizilmez. Diğer erkekler arkadan, uzaktan ya da yüzleri doğal gölgede.

KÂBE KURALI (Kâbe görünen her görselde): Kaba yontulmuş koyu gri taşlardan sade küp bir yapı. Örtüsü tek renk, düz, mat koyu kahverengi-siyah kumaş; örtüde HİÇBİR şerit, kuşak, bant, altın çizgi, yazı veya desen YOK. Kapısı küçük, süssüz, eski ahşap. Etrafı açık toprak meydan. Bugünkü Kâbe'ye benzemesin. Put çizilmez.

YASAK: Minare, kule, kubbe, hilal, ay-yıldız, cami benzeri yapı, kemerli revak, mermer zemin, camlı pencere, camlı fener, mum, modern eşya, melek, cin, kanatlı varlık. Aydınlatma yalnız kil kandil, ateş çanağı, meşale, güneş, yıldız veya dolunay. Farklı bir kural yazan maddede yalnız o maddenin izin verdiği şey serbesttir.

ÇÖZÜNÜRLÜK: Her görseli en yüksek çözünürlükte (en az 2688x1512) üret; küçültme, sıkıştırma yapma.

GÖRSELLER:

{liste}

Görselleri yukarıdaki numara sırasıyla, tek tek ver.
'''
# (metindeki bölüm, sahne). F:<n> = o Flow klibinin başlangıç görseli
G=[
# 1 Babasız ev
(1,"F1","Alacakaranlıkta sade taş bir evin açık ahşap kapısı, karşıdan. Eşik boş. Kapıya asılı eski dokuma örtü rüzgârda hafifçe kıpırdıyor. İçeriden zayıf, sıcak kil kandil ışığı geliyor. Terk edilmişlik değil, bekleyiş duygusu."),
(1,"","Gün batımında çöl yolunda ilerleyen uzun ticaret kervanı, yandan geniş açı; en arkada binicisi olmayan, yüksüz tek bir deve."),
(1,"","Yesrib vahası, akşam: hurma ağaçlarının altında, taşsız ve yazısız sade tek bir toprak mezar tümseği; yanında arkadan görünen iki erkek başları eğik duruyor."),
(1,"","Yakın plan: taş duvarın dibinde, sahibi dönmemiş bir çift eski erkek sandaleti ve katlanmış yol örtüsü; üzerine ince bir akşam ışığı düşüyor."),
(1,"","Gece, taş evin içi. Âmine arkadan, küçük pencere boşluğunun önünde ayakta, dışarıdaki yıldızlara bakıyor. Yanındaki duvar nişinde kil kandil."),
(1,"","Çok geniş açı: gece çölünün üstünden ufka doğru uzanan ince, sakin altın bir ışık çizgisi; altında küçücük görünen kum tepeleri."),
(1,"","Uzakta, gece göğü altında büyük kemerli antik Sâsânî sarayı (Medâin'deki dev tuğla kemer; bu sarayın kemeri serbest). Sağlam ve hareketsiz, gizemli bir atmosfer."),
(1,"","Yakın plan: taştan geniş bir ateş çanağında yanan güçlü alev, etrafı karanlık."),
# 2 Fil Yılı'nda Mekke
(2,"","Sabah. Dağ patikasından Mekke vadisine inen erkekler, arkadan; aşağıda sade taş Kâbe (Kâbe kuralına uy) ve alçak evler. Rahatlama ve umut duygusu."),
(2,"","Mekke dışındaki tozlu ovada ordudan geriye kalan izler: devrilmiş boş bir araba tekerleği, yere saplı kırık mızraklar, kumda devasa fil ayak izleri. İnsan ve ceset yok."),
(2,"","Vadide sabah: taş kuyudan ip ve deri kovayla su çeken iki erkek, arkadan; sıçrayan su damlaları güneşte parlıyor."),
(2,"","Hareketli sokak: develere çuval ve sandık yükleyen erkekler, tozlu altın ışık, alçak taş evler. Yüzler gölgede."),
(2,"","Sade taş Kâbe'nin (Kâbe kuralına uy) alçak açıdan yakın görünüşü; koyu düz örtüsü rüzgârda dalgalanıyor, arkasında kahverengi dağlar."),
(2,"","Akşam, ateş başında oturan yaşlı bir Kureyşli anlatıyor, gençler dinliyor; herkes arkadan ya da gölgede. Duvarda ateşin oluşturduğu, fili andıran büyük bir gölge."),
(2,"","Yakın plan: ev içinde, hasır üstünde katlanmış sade keten bezler, küçük kil su kabı ve hurma dolu sepet; doğum hazırlığını yalnız eşyalar anlatıyor."),
(2,"","Âmine arkadan, evin düz damında akşam vakti oturuyor; önünde bütün Mekke vadisi ve uzakta sade Kâbe (Kâbe kuralına uy)."),
(2,"F2","Gece, yukarıdan geniş açı: sessiz Mekke vadisi, düz damlı alçak taş evler, çok yıldızlı berrak gökyüzü. Bütün evler karanlık; yalnız ortadaki tek küçük pencere boşluğunda sıcak kandil ışığı var."),
# 3 Hangi gün?
(3,"","Yakın plan: kil ve tahta parçaları, düğüm atılmış bir ip ve sayı saymak için dizilmiş çakıl taşları; zamanı böyle tutan bir dünyayı anlatıyor. Yazı yok."),
(3,"","Yaşlı bir adam, arkadan, kayalık tepeden gün batımına bakıyor; elini ufka uzatmış, yanındaki gence bir olayı anlatıyor."),
(3,"","Sonraki yüzyıllar: kandil ışığında, alçak ahşap rahlenin önünde yazı yazan bir âlim, arkadan; etrafında deri ciltli kalın kitaplar. Sayfalardaki yazılar seçilmiyor."),
(3,"","Yakın plan: yaşlı bir erkeğin mürekkepli kamış kalemi tutan eli, boş parşömen üzerinde; sıcak yan ışık. Yazı yok."),
(3,"","Gece çölünde, tepenin üstünde pirinç bir usturlapla yıldızları ölçen bir gök bilgini, siluet. Gökyüzünde yoğun yıldızlar."),
(3,"","Dört ayrı yola ayrılan bir çöl patikası, yukarıdan; hepsi uzakta aynı ışıklı vadide birleşiyor."),
(3,"","Taş avluda dik duran bir değneğin uzun gölgesi, yerde sabah ışığı; günün saatini anlatan sade bir sahne."),
(3,"","Medine, sonraki yıllar: hurma gövdeleri ve kerpiçten sade bir gölgelik altında, yere oturmuş dinleyen sahabeler, arkadan. Baktıkları yerde kimse yok; oradan yalnız yumuşak altın-beyaz bir nur yayılıyor."),
(3,"","Akşam vakti, sade bir hasır üzerinde birkaç hurma ve bir kâse su; oruç açma vaktini anlatan sakin bir yakın plan. Ufukta batan güneş."),
(3,"","Mekke dağlarının üstünden doğan güneşin ilk ışığı; vadi yarı gölge, yarı altın. Yeni bir günün başlangıcı."),
(3,"","Gece, Mekke'ye bakan ıssız, kayalık bir dağın (Nur Dağı) tepesinde küçük bir kaya oyuğundan yayılan parlak altın-beyaz ışık. İnsan ve varlık yok."),
# 4 Annesinin gördüğü nur
(4,"F3","Gece, dar taş sokaktan görünen sade bir ev, hafif alçak açı. Kapalı ahşap kapının altından, kenarlarından ve küçük pencere boşluğundan güçlü ama yumuşak altın-beyaz nur taşıyor; ışık karanlık sokağın taşlarını aydınlatıyor. Sokak boş. Bölümün en etkileyici karesi."),
(4,"","Yakın plan: taş eşikte kapı altından yayılan altın-beyaz ışık; havada ince toz zerreleri parlıyor."),
(4,"","Ev içinde boş taş duvara vuran sıcak nur; duvardaki nişte sönük kalmış küçük bir kil kandil. Kimse yok."),
(4,"","Mekke'nin düz damlarının üstünden gökyüzü: sessiz gece, tek evin üstünde yumuşak bir ışık halesi. Işın patlaması değil, sakin bir aydınlık."),
(4,"","Sahabeler, arkadan, akşam bir ateşin çevresinde oturmuş; karşılarında görünen kimse yok, yalnız altın-beyaz nur. Onu dinliyorlar. Çöl gecesi."),
(4,"F4","Çok geniş gece manzarası, yüksekten: Mekke'nin kayalık dağlarının ardından kuzey ufkuna doğru uzanan, çöl tepelerini yumuşakça aydınlatan altın bir ışık yolu. Gökyüzü derin lacivert ve yıldızlı."),
(4,"","Uzakta, gece, Suriye bozkırındaki Busrâ şehri: koyu bazalt taştan Roma dönemi surlar, sütunlar ve saraylar (sütunlar serbest); yapıların yüzü ufuktan gelen sıcak altın ışıkla aydınlanıyor."),
(4,"","Busrâ yolunda gündüz: taş döşeli eski Roma yolu ve şehre yaklaşan deve kervanı; koyu taş surlar uzakta."),
(4,"","Âmine arkadan, siluet hâlinde, açık kapının eşiğinde; önünde altın ışıkla aydınlanan gece çölü."),
(4,"","İki ayrı ışık huzmesinin çöl göğünde tek noktada birleşmesi; altında sade taş Kâbe (Kâbe kuralına uy) çok küçük. Sembolik, sakin, varlık yok."),
# 5 Dua ve müjde
(5,"","Çok eski çağ: evlerin olmadığı ıssız, kurak Mekke vadisi, sabah sisi. Ortada yeni kazılmış, taşlarla başlanmış kare bir temel."),
(5,"F5","Gün batımında yarısı yükselmiş sade taş Kâbe duvarı, örtüsüz. Önünde iki peygamber: beyaz-bej cübbeli Hz. İbrahim ve açık kahverengi cübbeli Hz. İsmail, birlikte duvara taş yerleştiriyor. Görünen her yerleri (yüz, eller, ayaklar) parlak beyaz-altın nur."),
(5,"","Aynı yarım duvarın önünde iki nurdan kişi, arkadan, elleri dua için göğe açık; eller de ışıktan. Gökyüzünde açılan altın bulutlar."),
(5,"","Yakın plan: üst üste konmuş kaba yontulmuş taşlar, yanında sade bir taş çekici ve ip; akşam güneşi."),
(5,"","Zamanın geçişi: aynı vadide önce çadırlar, sonra birkaç taş ev; uzaktan geçen kervan. Tek bir geniş manzara, bölünmüş kare değil."),
(5,"","Birinci yüzyıl Kudüs çevresi: taşlı tepeler, zeytin ağaçları, sade düz damlı köy evleri, sabah ışığı. İnsan yok."),
(5,"","Birinci yüzyıl Filistin'inde bir tepenin yamacında toplanmış dinleyen erkekler, arkadan. Baktıkları tepede kimse çizilmemiş; yalnız parlak beyaz-altın bir nur var."),
(5,"","Zeytin ağacının altında açık duran eski bir parşömen rulosu, yakın plan; yaprakların arasından ışık süzülüyor. Yazı seçilmiyor."),
(5,"","Bugünkü anlatının Mekke'si, gece: sade Kâbe (Kâbe kuralına uy) önde, arkada tek evden yayılan altın ışık; dua ile doğum aynı karede buluşuyor."),
# 6 Saray gerçekten sarsıldı mı?
(6,"","Medâin'deki büyük Sâsânî sarayının dev tuğla kemerli eyvanı, gün batımı, görkemli ve sapasağlam; önünde küçücük insan siluetleri. (Bu sahnede kemer serbest.)"),
(6,"","Sâsânî taht salonu: yüksek kemer, zengin dokuma halılar, uzaktan ve arkadan görünen tahttaki hükümdar Kisrâ; saray görevlileri iki yanda. (Kemer ve sütun serbest.)"),
(6,"","Gece, saray duvarının tepesindeki tuğla burçlar, alçak açı; bulutlu ve gergin bir gökyüzü. Yıkım yok, yalnız gerilim."),
(6,"","İran'da taş bir ateş tapınağının içi: ortadaki taş sunakta sönmek üzere olan korlar ve yükselen ince duman; beyaz kıyafetli iki görevli, arkadan."),
(6,"","Kıyısı çekilmiş geniş bir göl: çatlamış çamur, kıyıda karaya oturmuş küçük ahşap kayık, uzakta ince bir su şeridi, gri şafak."),
(6,"","Akşam, bir köy odasında ateşin başında hikâye anlatan yaşlı adam ve onu dinleyen erkekler, arkadan; yüzler gölgede."),
(6,"","Yakın plan: ahşap rahle üstünde yan yana duran iki çok kalın, eski deri ciltli el yazması kitap; kandil ışığı. Yazı yok."),
(6,"","Karanlık bir kütüphanede elinde kil kandille raflar arasında ilerleyen bir âlim, arkadan; raflar deri ciltli kitaplarla dolu."),
(6,"","Çöl yolunda arka arkaya, aralıklı yürüyen beş erkek siluet; haberin kişiden kişiye geçişini anlatıyor. En arkadaki sisin içinde neredeyse kayboluyor."),
(6,"","Kapı eşiğinde oturan, bastonuna dayanmış çok yaşlı, ak sakallı bir adam, uzaktan ve gölgede; yanında ona kulak veren orta yaşlı oğlu, arkadan."),
(6,"","Yakın plan: iki el, ince telli bir elekte kumu eliyor; altta temiz, parlayan taneler kalıyor. Sıcak yan ışık."),
(6,"","İki âlim karşılıklı oturmuş, aralarındaki açık kitap üzerinde konuşuyor; yüzleri gölgede, pencere boşluğundan gündüz ışığı."),
(6,"","Uzaktaki büyük saray sisler içinde soluk ve silik; ön planda ise sade bir Mekke evinin kapısından taşan altın ışık net ve parlak. Karşıtlık."),
(6,"","Gece, dar taş sokakta elinde meşaleyle hızlı adımlarla yürüyen bir haberci, arkadan; Mekke uyuyor."),
# 7 Dedeye giden haber
(7,"","Haberci bir evin ahşap kapısını çalıyor, arkadan; kapı aralanmış, içeriden sıcak ışık."),
(7,"","Abdülmuttalib arkadan, Kâbe'nin (Kâbe kuralına uy) gölgesinde yere oturmuş; ona doğru koşan haberci uzakta görünüyor."),
(7,"","Hatıra: Abdülmuttalib arkadan, elinde kazma, yeni açılan Zemzem kuyusundan fışkıran suyun önünde; gün ışığı suda parlıyor."),
(7,"","Hatıra: gün doğumunda ufka kadar dizilmiş yüzlerce deve; önlerinde arkadan yan yana duran yaşlı baba ve genç oğul."),
(7,"","Hatıra: Abdülmuttalib arkadan, Mekke'nin çıkışında tek başına; uzaklaşan kervanı izliyor. Uzun gölgeler, hüzün."),
(7,"F6","Sabahın ilk altın ışığında dar taş sokak. Abdülmuttalib tam arkadan, kadrajın ortasında, asasıyla ileriye doğru kararlı yürüyor. Sokağın sonundaki evin kapısından altın ışık taşıyor. Başka kimse yok."),
(7,"","Abdülmuttalib arkadan, evin eşiğinde durmuş; içeriden gelen parlak altın-beyaz ışık kıyafetinin kenarlarını aydınlatıyor. Elleri görünmüyor."),
(7,"","Sabah, geniş açı: toprak meydanda sade Kâbe'ye (Kâbe kuralına uy) doğru yürüyen Abdülmuttalib, arkadan; önünden yere yumuşak altın bir aydınlık yayılıyor. Kucağında bir şey görünmüyor."),
(7,"F7","Kâbe'nin içi: kaba taş duvarlar, toprak zemin; bomboş, direk, put ve eşya yok, tavan kadraja girmiyor. Abdülmuttalib tam arkadan, ayakta duruyor. Önünden yayılan altın-beyaz ışık taş duvarlara vuruyor; yukarıdan ince bir güneş huzmesi iniyor."),
(7,"","Kâbe'nin küçük, süssüz ahşap kapısı içeriden dışarıya doğru; açık kapıdan parlak sabah ışığı ve dağlar görünüyor."),
(7,"","Âmine evin içinde, arkadan; açık kapıya dönük. Kapıda, gün ışığının önünde Abdülmuttalib'in silueti. Aralarında yumuşak altın ışık."),
# 8 Muhammed
(8,"","Geniş taş avluda akşam ziyafeti: yere serilmiş dokuma sofralar, etrafında oturan Kureyşli erkekler, arkadan ve gölgede; ateş çanakları ve meşaleler. Zengin, sıcak kalabalık sahne."),
(8,"","Yakın plan: büyük bakır tepside et ve ekmek, kil kâselerde süt, hurmalar; buhar yükseliyor, ateş ışığı."),
(8,"","Büyük bir kazanın başında yemek hazırlayan iki erkek, arkadan; kıvılcımlar ve duman, akşam göğü."),
(8,"","Sofradaki misafirlerden biri elini kaldırıp soru soruyor, yüzü gölgede; karşısında ayakta Abdülmuttalib, arkadan. Herkes ona dönmüş."),
(8,"","Abdülmuttalib arkadan, kalabalığın önünde, bir eliyle göğü gösteriyor; üstünde yıldızlı gökyüzü."),
(8,"","Misafirler şaşkınlıkla birbirine eğilmiş konuşuyor; siluetler, ateş ışığı arkalarında."),
(8,"","Geceden gündüze dönen engin gökyüzü ve altında kıvrılan ufuk; tek bir ışık çizgisi bütün dünyayı sarıyor. İnsan ve yazı yok."),
(8,"","Günümüz: farklı ülkelerden, farklı ten renginde ve kıyafette erkekler sabah ışığında açık bir ovada yan yana saf tutmuş, arkadan. Aynı yağlı boya tarzı. Bina yok."),
(8,"F8","Gece, ziyafet sonrası taş avlu. Son misafirler uzaktaki kapıdan arkadan çıkıyor. Ön planda sönmekte olan ateş, boş kâseler ve dürülmüş sofra örtüsü."),
# 9 Onu kucaklayan eller
(9,"","Sabah, evin içi: Âmine arkadan, hasırın üzerinde oturuyor; önünden odaya sıcak altın-beyaz bir ışık yayılıyor. Çocuk görünmüyor."),
(9,"","Süveybe: koyu kahverengi bol elbiseli, tamamen kapalı bir kadın, arkadan, sabah ışığında evin kapısından giriyor."),
(9,"","Yakın plan: ahşap askıda temiz keten bezler, altında ılık su dolu bakır tas; pencere boşluğundan yumuşak ışık."),
(9,"","Çölde talim yapan, elinde yay tutan güçlü genç bir savaşçı, tam arkadan (Hz. Hamza), gün batımı; cesaret duygusu."),
(9,"","Medine, yıllar sonra: kerpiç ve hurma gövdesinden sade bir oda; hasır üzerinde kimse yok, yalnız altın-beyaz nur. Kapıda duran iki sahabe, arkadan, dinliyor."),
(9,"","Ümmü Eymen: koyu yeşil bol elbiseli, tamamen kapalı Habeşistanlı genç kadın, arkadan, kuyudan dönerken başının üstünde kil testi taşıyor; sabah."),
(9,"","Gece, evin içi: Ümmü Eymen arkadan, kil kandile yağ koyuyor; odanın içinde yumuşak altın bir aydınlık var. Şefkatli, sakin."),
(9,"","Evin avlusunda akşam: Âmine ve Ümmü Eymen yan yana, arkadan, alçak duvarın önünde oturuyor; ufukta batan güneş."),
(9,"","Fırtınalı gecede sağlam duran küçük taş ev; dışarıda kum rüzgârı, içeride sıcak altın ışık. Korunma ve barınma duygusu."),
# 10 Çölün çağrısı
(10,"","Öğle sıcağında kalabalık, dar Mekke sokağı: yüklü develer, tozlu erkek kalabalığı, titreyen sıcak hava; bunaltıcı."),
(10,"","Hac mevsimi: farklı renk ve biçimde kıyafetler giymiş, değişik bölgelerden gelen erkekler pazarda konuşuyor; yüzler gölgede."),
(10,"","Geniş, ferah çöl yaylası sabahı: siyah keçi kılından bedevî çadırları, otlayan koyunlar, temiz mavi gökyüzü."),
(10,"","Çadırın önünde akşam ateşi; bedevî erkekler oturmuş, biri ayakta şiir okuyor, siluetler. Yıldızlı gökyüzü."),
(10,"","Yakın plan: kum üzerinde tek sıra hâlinde uzaklaşan küçük deve izleri; rüzgâr kumu hafifçe savuruyor."),
(10,"F9","Akşamüstü, evin içinden dışarıya doğru: Âmine tam arkadan, açık kapının eşiğinde ayakta. Önünde, uzaklara, çöle doğru kıvrılan boş bir yol; ufukta altın ışık. Rüzgâr örtüsünün kenarını hafifçe kaldırıyor. Ayrılık duygusu."),
# 11 Çölden gelen kadınlar
(11,"","Kurak çöl: çatlamış toprak, kurumuş çalılar, zayıf birkaç koyun; soluk sarı gökyüzü."),
(11,"","Kuraklıkta bir çadırın önünde boş duran süt kabı ve kuru deri tulum, yakın plan; arkada bulanık zayıf bir deve."),
(11,"","Çölde ilerleyen küçük kafile: develer ve eşekler üzerinde tamamen kapalı Benî Sa'd kadınları, arkadan ve uzaktan; yanlarında yürüyen erkekler. Tozlu altın ışık."),
(11,"F10","Akşamüstü Mekke'nin girişi: alçak taş evlerin arasındaki geniş toprak yoldan şehre giren küçük deve kafilesi, arkadan; develerin üzerinde tamamen kapalı kadınlar. Kalkan toz güneşte altın gibi parlıyor."),
(11,"","Bir evin kapısında duran iki kapalı kadın, arkadan; kapı açılmış, içerideki kişi gölgede."),
(11,"","Son kare: alacakaranlıkta boş sokağın sonunda, kapısı kapalı tek ev; kapı altından ince altın bir ışık sızıyor. Taşlarda yaklaşan bir kadının uzun gölgesi; kadının kendisi görünmüyor."),
]
F={
1:("8","Bu evin kapısında bekleyen bir baba yoktu.","The old woven cloth hanging in the doorway sways slowly in a light wind. The warm oil-lamp glow inside flickers gently. A little dust drifts across the empty stone threshold. Nobody appears.","very slow, smooth push-in toward the empty doorway","soft evening wind, faint cloth movement"),
2:("8","Beklenen an geldi.","The stars twinkle very subtly. The single lit window opening glows and flickers softly. A thin veil of dust drifts low over the flat rooftops. All other houses stay dark.","very slow, smooth push-in toward the single lit window","quiet desert night, very distant wind"),
3:("10","O pazartesi, Mekke'de bir çocuk dünyaya geldi.","The soft golden-white light around the door and in the window openings slowly grows brighter, spreads gently over the street stones and then holds steady. Fine dust sparkles in the light. The door stays closed the whole time. No explosion, no rays shooting, no figure.","locked camera with an almost invisible push-in","deep silence, one soft breath of wind"),
4:("10","Annem, kendisinden bir nurun çıktığını ve o nurun Şam saraylarını aydınlattığını görmüştü.","A wide, soft, diffuse golden glow spreads very slowly from the lower left across the whole desert, like the first light of dawn, gently lighting the sand and one ridge after another until the far horizon has a calm warm glow. The light is broad and blurred everywhere. It is NEVER a line, beam, road, river, zigzag or lightning shape, and the path on the ground does not glow. The stars stay calm. Nothing flies, no comet, no explosion.","slow, level forward glide high above the desert","low wide desert wind"),
5:("8","Hz. İbrahim ile oğlu Hz. İsmail, Kâbe'nin duvarlarını yükseltiyordu.","The two robed figures slowly lower one stone onto the wall together and it settles into place. A little dust falls. Their heads, hands and feet remain pure bright white-gold light at all times and never turn into skin, hair or facial features. Both figures keep facing the wall with their backs to the camera, and BOTH HANDS STAY ON THE STONE until the very last frame. They never let go, never step back, never stand up straight, never turn sideways and never turn around. Each head stays a round, smooth ball of light with no beard, nose or profile outline.","completely locked camera, no zoom","one stone set on stone, light wind"),
6:("8","Abdülmuttalib geldi.","The old man walks steadily away from the camera toward the glowing doorway, his staff touching the ground with each step. His robe moves naturally. He never turns his head and his face is never visible.","one slow, continuous follow from behind at a constant distance; the framing and shot size stay the same from the first frame to the last; NO cut, NO jump to a closer view; the man is still a few steps away from the door at the end","sandal steps on dirt, staff taps, morning air"),
7:("10","Orada ayakta durdu, dua etti.","The old man stands still, seen from behind; only the edge of his robe moves slightly. Dust floats in the thin sunbeam. The soft golden-white light in front of him gently breathes on the stone walls. He never turns around. Nothing is seen in his arms. The room stays empty, with no idols or objects.","locked camera, almost invisible push-in","near silence, faint room tone"),
8:("8","Misafirler evlerine döndü.","The last guests, seen from behind, walk out through the far gate and disappear. In the foreground the fire burns low, a few embers glow and thin smoke rises. The courtyard becomes empty.","locked camera","fading footsteps, soft embers crackling, no voices"),
9:("10","Şimdi oğlu da bir yolculuğa çıkacaktı.","The woman stands still in the doorway, seen only from behind, fully covered. Her long scarf and dress move slightly in the wind. Dust drifts along the empty road and the evening light slowly fades. She never turns around. No child is visible.","very slow push-in from behind","soft evening wind, one very distant camel bell"),
10:("10","Kafile, Mekke'nin taş sokaklarına girdi.","The small camel caravan walks slowly away from the camera into the town with natural camel steps. Golden dust rises. All women stay fully covered and are seen only from behind. Nobody turns around. No babies or children are visible.","slow follow from behind at a constant distance","soft camel steps, light camel bells, wind"),
}
FL='''Animate the attached start image as ONE continuous {s}-second shot. Landscape 16:9. Use the image as the exact first frame.

STYLE LOCK: Keep the realistic cinematic oil-painting look, colors, lighting and composition of the start image for the whole clip. No style change, no flicker, no morphing.

ACTION: {a}

CAMERA: {k}. One single shot, no cuts, no shake, no angle change.

CONTENT LOCK: Do not add any new person, animal, building or object. No baby, child, cradle or swaddled cloth. No visible faces. No angels or supernatural beings. No minaret, dome, crescent moon, glass lantern or modern object. No text, letters, logo or watermark. If the Kaaba is visible, it stays a simple rough stone cube with a plain dark cloth, no gold band, no pattern.

SOUND: {w}. No speech, no singing, no recitation, no music.

ENDING: The motion slows down and the last half second is calm and still.'''
N=[f'h{i+1:03d}' for i in range(len(G))]
flow={g[1]:N[i] for i,g in enumerate(G) if g[1]}
assert sorted(flow,key=lambda x:int(x[1:]))==[f'F{i}' for i in range(1,11)]
assert len({g[2] for g in G})==len(G)
B=10; P=[list(range(i,min(i+B,len(G)))) for i in range(0,len(G),B)]
for k,ix in enumerate(P,1):
    l='\n\n'.join(f'{N[i]}) {G[i][2]}' for i in ix)
    open(f'{D}/gemini-{k:02d}.txt','w').write(ORTAK.format(n=len(ix),liste=l))
o=['# B2 Flow klipleri (Omni 1.2 Flash) — önce 360p, tutarsa 720p\n']
for n,(s,c,a,k,w) in F.items():
    o.append(f'## Klip {n} — {s} sn — başlangıç görseli: {flow[f"F{n}"]}\nMetindeki yeri: "{c}"\n\n```\n'+FL.format(s=s,a=a,k=k,w=w)+'\n```\n')
    assert n in (7,8) or c in open(f'{D}/../../senaryo/b02-dogum-gecesi-senaryo.md').read(),c  # 7 ve 8 iptal (zayıf rivayet)
open(f'{D}/flow-klipler.md','w').write('\n'.join(o))
print(len(G),'görsel',[len(x) for x in P],flow)

# Kopyalama sayfası
import html
def kutu(b,m): return f'<section><h2>{html.escape(b)}</h2><button>PROMPTU KOPYALA</button><textarea readonly>{html.escape(m)}</textarea></section>'
h=[kutu(f'Gemini {k}/{len(P)} — {N[ix[0]]}–{N[ix[-1]]} ({len(ix)} görsel)',open(f'{D}/gemini-{k:02d}.txt').read()) for k,ix in enumerate(P,1)]
h+=[kutu(f'Flow klip {n} — {s} sn — başlangıç görseli {flow[f"F{n}"]}',FL.format(s=s,a=a,k=k,w=w)) for n,(s,c,a,k,w) in F.items()]
open(f'{D}/Nur_Yolu_B2_Promptlar.html','w').write('<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Nur Yolu B2 Promptlar</title><style>body{font:17px/1.5 system-ui,sans-serif;max-width:820px;margin:auto;padding:16px;background:#14100b;color:#f3e7d0}section{border-top:1px solid #5a4526;padding:16px 0}h1,h2{margin:0 0 10px}h2{font-size:19px;color:#f0b64a}button{font:600 16px system-ui;padding:12px 18px;border:0;border-radius:8px;background:#f0b64a;color:#14100b;cursor:pointer}button:focus-visible{outline:3px solid #fff}textarea{display:block;box-sizing:border-box;width:100%;height:150px;margin-top:10px;background:#211a11;color:#f3e7d0;border:1px solid #5a4526;font:14px/1.45 monospace}</style><h1>Nur Yolu 2. Bölüm: Promptlar</h1><p>'+f'Önce {len(P)} Gemini promptu, sonra 10 Flow klibi. Her Flow klibine yazan Gemini görselini başlangıç karesi olarak ekle; önce 360p dene, tutarsa 720p al.'+'</p>'+''.join(h)+'<script>document.querySelectorAll("button").forEach(b=>b.onclick=async()=>{const t=b.nextElementSibling;t.select();try{await navigator.clipboard.writeText(t.value)}catch(e){document.execCommand("copy")}const o=b.textContent;b.textContent="KOPYALANDI";setTimeout(()=>b.textContent=o,1500)})</script></html>')

# Yalnız Flow klipleri
sayfa=open(f'{D}/Nur_Yolu_B2_Promptlar.html').read();bas=sayfa[:sayfa.index('<h1>')];son=sayfa[sayfa.index('<script>'):]
open(f'{D}/Nur_Yolu_B2_Flow_Klipler.html','w').write(bas+'<h1>Nur Yolu 2. Bölüm: 8 Flow Klibi</h1><p>Yatay 16:9 seç. Yazan görseli başlangıç karesi olarak ekle. Önce 360p dene, tutarsa 720p al.</p>'+''.join(x for i,x in enumerate(h[len(P):],1) if i not in (7,8))+son)

dz=[3,4,5]
open(f'{D}/Nur_Yolu_B2_Flow_Duzeltme.html','w').write(bas+'<h1>Nur Yolu 2. Bölüm: Düzeltilmiş 3 Klip</h1><p>Yatay 16:9. Yazan görseli başlangıç karesi olarak ekle. Klip 4 ve 5 için önce 360p dene.</p>'+''.join(h[len(P)+i] for i in dz)+son)
