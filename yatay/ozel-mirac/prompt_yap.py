"""Miraç özel: Gemini + Flow promptları → gemini-1..4.txt, flow-klipler.md, HTML. Çalıştır: python3 prompt_yap.py"""
import html, os
D=os.path.dirname(os.path.abspath(__file__))
ORTAK='''Bir YouTube belgeseli için {n} ayrı görsel üretmeni istiyorum. Her madde AYRI bir görsel olacak; kolaj, panel ya da bölünmüş kare yapma. Hepsi aynı tarzda ve aynı kurallara uygun olsun.

ORTAK TARZ: Sinematik, gerçekçi yağlı boya tarzında epik tarih resmi; görünür fırça darbeleri, zengin ayrıntı. Yatay 16:9. Sıcak altın-amber ışık ile gece mavisi, derin gölgeler. Yedinci yüzyıl başı. Mekke: kayalık kahverengi dağlar, taş ağırlıklı alçak, düz damlı sade evler. Ana öğe net ve büyük, kadrajın ortasına yakın dursun; gece sahneleri de rahat seçilsin, çok karanlık olmasın. Görselde hiçbir yazı, harf, rakam, logo veya filigran olmasın.

EN ÖNEMLİ KURAL: Peygamber Efendimiz, diğer peygamberler, Cebrâil, melekler ve Burak hiçbir şekilde çizilmez. İnsan, hayvan, at, kanat ya da siluet biçiminde ışık da çizilmez. Yalnız biçimsiz ışık vardır; ışığın içinde şekil, yüz, gölge yoktur.

IŞIK KURALI (ışık görünen her görselde): Işık, kadrajın en parlak yeridir; sıcak altın-beyazdır, kenarları seçilir, ince siste görünür. Çevresi koyu lacivert ya da gölgedir, ışık çevreden net ayrılır.

KİŞİ KURALI: Müslümanlar ve sahabe kameraya SIRTI TAM DÖNÜK durur; başları dümdüz ileri bakar; yanak, burun, sakal ve profil HİÇ GÖRÜNMEZ. Kureyşli erkeklerin yüzü yalnız maddede yazıyorsa görünür. Hepsi yedinci yüzyıl kıyafetli: bol, uzun, sade kumaş ve sarık. Kadın çizilmez. Yüzü simsiyah boşluk gibi görünen kimse olmasın. Eller ve parmaklar doğru sayıda ve düzgün olsun.

KÂBE KURALI (Kâbe görünen her görselde): Kaba yontulmuş koyu gri taşlardan sade küp bir yapı. Örtüsü tek renk, düz, mat koyu kahverengi-siyah kumaş; örtüde HİÇBİR şerit, kuşak, bant, altın çizgi, yazı veya desen YOK. Örtü yalnız ÜST YARIYI kaplar; alt yarıda koyu gri taşlar ve kapı açıkta görünür, bu her görselde aynıdır. Kapısı küçük, süssüz, eski ahşap. Etrafı açık toprak meydan. Bugünkü Kâbe'ye benzemesin. Put çizilmez.

KUDÜS KURALI (Kudüs görünen her görselde): Çok büyük, eski, kaba kesme taş duvarların çevirdiği geniş, açık ve boş bir taş alan; etrafta zeytin ağaçlı tepeler ve alçak taş evler. Altın kubbeli yapı, kubbe, minare, haç, çan kulesi KESİNLİKLE YOK.

YASAK: Minare, kule, kubbe, hilal, ay-yıldız, cami benzeri yapı, haç, kemerli revak, mermer zemin, camlı pencere, camlı fener, mum, modern eşya. Aydınlatma yalnız kil kandil, ateş çanağı, meşale, güneş, yıldız veya dolunay. Farklı bir kural yazan maddede yalnız o maddenin izin verdiği şey serbesttir.

ÇÖZÜNÜRLÜK: Her görseli en yüksek çözünürlükte (en az 2688x1512) üret; küçültme, sıkıştırma yapma.

GÖRSELLER:

{liste}

Görselleri yukarıdaki numara sırasıyla, tek tek ver.
'''
# (ad, sahne, metindeki yeri); f1 = 1. Flow klibinin başlangıç görseli
G=[
("f1","Sabah, sade Kâbe'nin (Kâbe kuralına uy) yanındaki toprak meydanda yirmi kadar Kureyşli erkek yarım halka olmuş, çoğu sırtı dönük. Halkanın ortasında yalnız boş toprak var. Sağ önde TEK BAŞINA duran bir erkek kendi iki avucunu göğüs hizasında birbirine vuruyor, el çırpıyor; kimseye dokunmuyor, yanında bir kol boyu boşluk var, yüzü yandan görünüyor. Solda sırtı dönük bir erkek iki elini başının yanına kaldırmış. Uzun sabah gölgeleri, havada ince toz.","klip 1: O sabah Kâbe'nin yanında"),
("m01","Yakın plan, sabah ışığı: orta yaşlı Kureyşli bir erkek alaycı bir gülümsemeyle el çırpıyor. Bu maddede yüzü görünür. Arkasında bulanık kalabalık.","Kimi alayla el çırptı"),
("m02","Yakın plan, sabah ışığı: başka bir Kureyşli erkek, iki elini hayretle başının üstüne koymuş, gözleri büyümüş. Bu maddede yüzü görünür; m01'deki adamdan farklı, daha genç ve ince yüzlü. Arkasında taş evler.","Kimi hayretle ellerini başına koydu"),
("m03","Çok geniş açı, gündüz: taşlı çölde ufka kadar kıvrılan uzun, yorgun bir deve kervanı; yolun ucu sisli dağlarda kayboluyor. Yolun uzunluğu hissedilsin.","Kervanların yaklaşık bir ayda gittiği yol"),
("m04","Sabah, Kâbe'nin (Kâbe kuralına uy) önünde ayakta bekleyen kalabalık Kureyşli erkekler, hepsi tam arkadan. Hepsi ilerideki aynı boş noktaya bakıyor; o noktada toprağa vuran geniş, sıcak, biçimsiz altın-beyaz ışık.","Şimdi herkes cevabı bekliyordu"),
("f2","Sabah, sade Kâbe (Kâbe kuralına uy; örtü yalnız üst yarıda, alt yarıda koyu gri taşlar açıkta) kadrajın tam ortasında; etrafı bomboş toprak meydan, arkada kayalık Mekke dağları ve kadrajın üst yarısını kaplayan açık, geniş, bulutsuz mavi-altın sabah gökyüzü. İnsan ve hayvan yok.","klip 2: geceye dönelim"),
("m05","Akşam, sade taş evin sessiz bir köşesi, insan yok: boş bir hasır, özenle katlanmış koyu lacivert bir örtü, duvar nişinde tek kil kandil. Hüzün ve özlem duygusu.","Hz. Hatice vefat etmişti"),
("m06","Akşam, Mekke'de taş duvar dibindeki sohbet yeri, insan yok: yere serili minderler yarım halka; baş köşedeki en büyük minder boş, yanında duvara dayalı eski bir asa. Son güneş ışığı boş minderin üstünde.","Ebû Tâlib de artık yoktu"),
("m07","Alacakaranlık, dar Mekke sokağı, insan yok: iki yanda sıra sıra sıkıca kapalı ahşap kapılar, uzun gölgeler, rüzgârla savrulan toz.","Kapılar bir bir kapanıyordu"),
("m08","Gece, Mekke vadisi yukarıdan: bütün evler karanlık. Tam üstünde kara bulutlar aralanmış; aralıktan vadiye tek, net, dikey altın-beyaz ışık iniyor.","Başka bir kapı açıldı"),
("m09","Gece, çok geniş açı: sade Kâbe (Kâbe kuralına uy) uzakta, küçük, kadrajın alt ortasında; üstte kadrajın dörtte üçünü kaplayan, yıldızlarla dolu sakin lacivert gökyüzü. İnsan yok. Gökyüzü sade kalsın, üstüne sonradan yazı gelecek.","İsrâ 1 ayet kartının zemini"),

("m10","Gece, sade Kâbe'nin (Kâbe kuralına uy; koyu örtü üst yarıda MUTLAKA var, alt yarıda taşlar açıkta) yanı, insan yok. Gökten meydanın boş toprağına inen, kenarları seçilen net altın-beyaz ışık; Kâbe'nin bir yüzü bu ışıkla hafif aydınlanıyor. Işığın içinde şekil yok.","Cebrâil geldi"),
("m11","Gece, yüksek bir kayalıktan uçsuz bucaksız çöl: art arda uzanan kum ve dağ sıraları; en uzaktaki ufuk çizgisinde ince, parlak altın bir aydınlık. İnsan ve hayvan yok. Uzaklık duygusu.","Gözün görebildiği en uzak yer"),
("f5","Gece, yüksekten: Kudüs (Kudüs kuralına uy). Dev taş duvarlar ve ortasındaki geniş boş taş alan kadrajın ortasında; tepelerde zeytin ağaçları, birkaç evin penceresinde zayıf kandil ışığı, yıldızlı gökyüzü. İnsan yok.","klip 5: Kudüs'e vardılar"),
("m12","Gece, Kudüs'teki (Kudüs kuralına uy) geniş boş taş alanın içi, göz hizasından. Taş zeminin ortasına yukarıdan yumuşakça vuran geniş altın-beyaz ışık; ışık merkezde en parlak, kenarlara doğru yavaşça azalıp karanlığa karışıyor. Yerde çember, halka, çizgi, daire biçimli sınır KESİNLİKLE YOK. Eski taşların dokusu seçiliyor. İnsan yok.","Mescide girdi, iki rekât namaz kıldı"),
("m13","Yakın plan, gece: Kudüs'teki dev, eski, kaba kesme taşlardan bir duvar ve içindeki sade, düz üst taşlı büyük giriş; taşların çatlakları, aşınmış basamaklar ayrıntılı. Girişten altın ışık süzülüyor. İnsan yok.","Kureyş'in soracağı yer burasıydı"),
("m14","Gece, Kudüs'teki (Kudüs kuralına uy) geniş boş taş alanın üstünde olağanüstü parlak, sık yıldızlı gökyüzü; taş zemin baştan sona yumuşak altın ışıkla aydınlanmış. İnsan yok, insan biçimli ışık yok. Huşû duygusu.","Peygamberlere imam olduğu bildirilir"),
("m15","Yakın plan: eski bir taşın üstünde yan yana iki sade kil kap. Soldakinde koyu kırmızı içecek, sağdakinde bembeyaz süt. Sağdaki kabın üstüne sıcak altın ışık vuruyor, soldaki gölgede. El ve insan yok.","İki kap getirildi, sütü seçti"),
("m16","Gece, Kudüs'teki (Kudüs kuralına uy) boş taş alan yerden yukarı doğru bakışla: taş zeminden gökyüzüne yükselen tek, net, dikey altın-beyaz ışık sütunu bulutları delip geçiyor. İçinde şekil yok.","Asıl yükseliş başlıyordu, Mi'rac"),
("f7","Bulutların üstünde, lacivert yıldızlı gökte, tam karşıdan: ışıktan yapılmış, çok büyük, iki kanatlı, KAPALI bir kapı. Dümdüz dikdörtgen, süssüz, desensiz; kenarlarından ve iki kanadın arasındaki ince çizgiden altın-beyaz ışık sızıyor. Kemer, sütun, bina yok. İnsan ve melek yok.","klip 7: Göğün ilk kapısı"),
("m17","Bulutların üstünde, yıldızlı lacivert gökte art arda uzaklaşan, giderek küçülen, süssüz, dikdörtgen, açık ışık kapıları; en öndeki büyük, en uzaktaki parlak bir noktaya dönüşüyor, sonu görünmüyor. Kemer, sütun, bina, insan, melek yok. Sonsuzluk ve merak duygusu.","Her kapıda aynı soru soruldu"),
("m18","Bulutların üstünde sonsuz bir gök: pembe-altın ve lacivert bulut vadileri, arkada ardına kadar açık, süssüz, dikdörtgen bir ışık kapısı; içinden sıcak ışık bulutlara yayılıyor. İnsan ve melek yok. Karşılanma duygusu.","Göklerde hoş geldin diyerek karşılıyordu"),

("m19","Gece, Mekke sokağı: beş altı Kureyşli erkek tam arkadan, uzaklaşarak yürüyor. Ön planda bomboş toprak zemin; üstüne gökten çok yumuşak, soluk altın bir aydınlık düşüyor. Alev, ateş, kandil, meşale, kıvılcım KESİNLİKLE YOK. Yalnızlık duygusu.","Mekke'de kavminin yalanladığı"),
("m20","Lacivert gökte dev, yumuşak kenarlı, çok parlak beyaz-altın bir ışık merkezi; ona doğru her yönden akan ve öteki yandan çıkan sayısız minik ışık noktası, yıldız ırmakları gibi. Bina, melek, insan, kanat yok.","Beytü'l-Ma'mûr"),
("m21","Gündüz, Medine: iki yanda hurma ağaçları, ortada toprak yol. Kadrajın TAM ORTASINDA yere oturmuş tek bir sahabe; kamera dümdüz arkasında, baş ve omuzlar simetrik. Sarığının altından ensesini, kulaklarını ve omuzlarını tamamen örten geniş, bej bir örtü iniyor; yanak, burun ve SAKAL hiç görünmüyor. Tam karşısında, aynı eksende, yolun ucunda geniş, sıcak, biçimsiz altın-beyaz ışık.","Bunu ona Ebû Zer sordu"),
("m22","Yalnız ışık: lacivert karanlığın ortasında, kenarları yumuşak, çok parlak beyaz-altın saf bir nur; çevresinde ince ışık tozu. Hiçbir şekil, nesne, insan yok. Kadrajın alt üçte biri sade ve koyu kalsın, üstüne sonradan yazı gelecek.","Bir nur. O'nu nasıl görebilirim?"),
("m23","Gece, karanlık taş zeminde ufka doğru sıra sıra uzanan çok sayıda yanan kil kandil; yüzlercesi varmış gibi. Üstte yıldızlı gök. İnsan yok.","Günde elli vakit namaz"),
("m24","Akşamüstü, tarladan ve kuyudan dönen yorgun köylü erkekler, tam arkadan, omuzlarında aletleriyle taşlı yolda ağır ağır yürüyor. Gün batımı. Merhamet duygusu.","Ümmetin buna güç yetiremez"),
("m25","Gece göğünde, bulutların arasında aşağıdan yukarı uzanan geniş, sakin, altın renkli bir ışık yolu; iki ucu da parlak. İnsan, melek, merdiven, basamak yok.","Döndü, sayı azaldı"),
("m26","Yakın plan: koyu taş bir rafın üstünde yan yana TAM BEŞ yanan kil kandil, eşit aralıklı, alevleri parlak ve sakin. Çevre lacivert karanlık. Başka kandil yok.","Onlar beştir"),
("m27","Şafak öncesi, sade taş bir evin içi, insan yok: yerde kıbleye serili tek bir temiz hasır; açık kapıdan içeri ilk tan ışığı giriyor ve hasırı aydınlatıyor.","Beş vakit namaz o gece farz kılındı"),
("f9","Sabah, sade Kâbe'nin (Kâbe kuralına uy) yanı. Otuz kadar Kureyşli erkek geniş bir halka olmuş, hepsi halkanın ortasına dönük; öndekiler tam arkadan, karşı taraftakilerin yüzleri uzakta ve şaşkın. Halkanın ortasında yalnız toprağa vuran sıcak, biçimsiz altın-beyaz ışık var.","klip 9: Bize mescidi anlat"),
("m28","Loş, büyük, eski bir taş yapının içi, gece: çok sayıda taş, basamak, giriş ve niş yarı karanlıkta kayboluyor; ayrıntıları seçmek zor. İnsan yok.","Her ayrıntısını hatırlar mıydınız?"),

("m29","Sabah, yakın plan: üç Kureyşli erkek öne eğilmiş, ellerini soru sorar gibi uzatmış, ısrarla kadraj dışındaki bir noktaya bakıyor. Bu maddede yüzleri görünür: biri yaşlı ak sakallı, biri şişman kara sakallı, biri genç. Gergin hava.","Aklında tutmadığı şeyleri soruyordu"),
("m30","Sabah, sade Kâbe'nin (Kâbe kuralına uy) yanındaki alçak, yarım daire biçimli taş duvar (Hicr). Duvarın çevirdiği boş alanda net, dikey altın-beyaz ışık. İnsan yok.","Hicr'de ayağa kalktım"),
("m31","Mekke'nin sabah gökyüzünde, dağların üstünde, altın ışığın içinde beliren uzak Kudüs görüntüsü (Kudüs kuralına uy): dev taş duvarlar ve boş taş alan, net ama ışıktan örülmüş gibi. Altta küçük Mekke evleri. İnsan yok.","Allah bana Beytülmakdis'i gösterdi"),
("m32","Sabah: iki yaşlı Kureyşli tüccar yan yana, birbirine şaşkınlıkla bakıyor; birinin eli göğsünde. Bu maddede yüzleri görünür. Arkada çökmüş develer ve yük denkleri.","Tarifin doğru olduğunu söyledi"),
("m33","Gündüz, dar Mekke sokağında aceleyle koşan üç Kureyşli erkek, tam arkadan; kıyafetleri savruluyor, ayaklarından toz kalkıyor.","Koşup Hz. Ebû Bekir'e gitti"),
("m34","Gündüz, sade taş evin açık kapısının içinden dışarı bakış: kapıda dimdik, sakin duran beyaz sarıklı, bej uzun kıyafetli bir adam, kameraya SIRTI TAM DÖNÜK, tam ortada. Dışarıda, karşısında heyecanlı üç Kureyşli erkek; onların yüzü görünür.","O söylediyse, doğrudur"),
("m35","Sabah, aynı beyaz sarıklı, bej uzun kıyafetli adam tam arkadan, tek başına taşlı yolda yürüyor; yolun ucunda, tam karşısında geniş, sıcak, biçimsiz altın-beyaz ışık. Güven ve sadakat duygusu.","es-Sıddîk, görmeden inandı"),
("m36","GÜNÜMÜZ, gece: tepeden görünen bir şehir, ortada ışıkları yanan büyük bir cami; bu maddede kubbe ve minare SERBEST. Sokaklarda camiye yürüyen küçük insan siluetleri, sakin lacivert gök. Yazı ve bayrak yok.","Receb'in yirmi yedinci gecesi"),
("m37","GÜNÜMÜZ, çok yüksekten: farklı renklerde sade kıyafetler giymiş yüzlerce erkek, geniş bir meydanda düzgün saflar halinde, hepsi aynı yöne secdede; tam arkadan ve yukarıdan. Yüz yok, yazı yok. Bina görünmüyor.","Aynı kıbleye dönen milyonlar"),
("m38","GÜNÜMÜZ, sabah: sade bir odada açık kapıdan giren altın ışık, yerdeki desensiz, düz renkli bir seccadenin üstüne düşüyor. İnsan yok. Umut duygusu.","En büyük hediye, beş vakit namaz"),
("m39","Yakın plan, gece: dua için göğe açılmış iki erkek eli, arkadan ve hafif yukarıdan; avuçların üstünde yumuşak altın ışık, karşıda bulanık yıldızlı gök. Yüz görünmüyor; parmaklar düzgün ve beşer tane.","Dua ve Miraç Kandiliniz mübarek olsun"),
]
STIL="Realistic cinematic oil painting, visible brush strokes, rich detail, warm gold-amber light against deep night blue, epic historical mood."
F=[
(1,7,"f1","O sabah Kâbe'nin yanında bir haber yayıldı",
 "The man standing alone at the front right claps his own two hands together slowly, three times, in mockery. He touches nobody. The man at the front left keeps both hands raised in the air and slowly lowers them onto his turban in disbelief. Everyone else stays in place. The empty ground in the middle stays empty.",
 "very slow, smooth push-in toward the middle of the group.","morning wind, a few slow hand claps, faint distant crowd hum."),
(2,7,"f2","Birkaç saat geriye, geceye dönelim",
 "Only the sky changes: the bright morning sky smoothly turns back into deep blue night, the shadows fade and thousands of stars appear. The simple stone cube and the ground keep exactly the same shape and position, only their light changes from morning to night.",
 "completely locked, no movement.","morning wind fading into a quiet desert night."),
(3,6,None,"Mekke yıllarının en zor dönemiydi",
 "SCENE: evening inside a simple stone house in seventh-century Mecca. Rough stone wall, an empty woven mat on the floor, one clay oil lamp burning in a wall niche, an old plain woven cloth hanging in the open doorway. Nobody is there. MOVEMENT: the lamp flame trembles and shrinks a little but does not go out, and the hanging cloth moves gently in the wind.",
 "very slow, smooth push-in toward the lamp.","soft evening wind, faint cloth movement."),
(4,8,None,"Burak'ın bir adımı, gözün görebildiği en uzak yere kadardı",
 "SCENE: a vast empty Arabian desert at night seen from high above, long sand ridges and dark rocky mountains under a sky full of stars. MOVEMENT: a wide, soft, diffuse golden brightness on the ground sweeps quickly from the nearest dunes to the far horizon, like sunlight sliding over the land when clouds open. It lights one whole ridge after another across the full width of the frame, each ridge fades back to night after it passes, and at the end only the horizon keeps a calm warm glow. The brightness is only light lying on the sand, broad and blurred everywhere. It is NEVER a ribbon, line, beam, thread, smoke, snake, road, river, spark or comet, and nothing glowing floats in the air.",
 "fast but smooth, level forward glide high above the desert.","deep wide desert wind, one long soft whoosh."),
(5,7,"f5","Kudüs'e vardılar",
 "A soft golden-white glow slowly appears on the empty stone platform between the walls and holds steady. A thin night mist drifts over the hills. The walls and houses stay exactly the same.",
 "very slow, smooth descent toward the stone platform.","quiet night wind in olive trees."),
(6,6,None,"Mi'rac, asıl yükseliş",
 "SCENE: deep blue night sky among tall, soft clouds lit from inside with gold, thousands of stars above. MOVEMENT: a single clear vertical column of golden-white light rises upward through the clouds, and the clouds open softly around it. The column is only light, nothing is inside it, no figure, no stairs.",
 "slow, smooth upward movement following the light.","deep, calm air sound rising softly."),
(7,8,"f7","Göğün ilk kapısı, hoş geldin sözleriyle açıldı",
 "The two plain leaves of the gate of light open inward very slowly and evenly, and warm golden-white light flows out softly over the clouds. Behind the gate there is only bright light, nothing else.",
 "very slow, smooth push-in toward the opening gate.","deep silence, then one long, soft, warm resonance."),
(8,6,None,"Sidretü'l-Müntehâ",
 "SCENE: pure abstract light. Endless soft veils of gold, emerald, pearl white and deep blue light filling the whole frame, with fine glittering light dust. No tree, no leaves, no building, no figure, no object. MOVEMENT: the colors flow and change into each other slowly and the light dust drifts.",
 "completely locked, no movement.","very quiet, airy shimmer."),
(9,7,"f9","Bekleyen kalabalık: Bize mescidi anlat",
 "The men in the ring take one slow step closer to the middle, and two of them stretch out an open hand as if demanding an answer. Eyebrows are raised, shoulders lean forward. The light on the ground in the middle stays calm and shapeless, nobody enters it.",
 "very slow, smooth push-in toward the light in the middle.","morning wind, sandals on dry soil, low distant crowd hum."),
(10,7,None,"Günde beş kez, aynı kıbleye dönen milyonlar",
 "SCENE: present day, inside a large, simple mosque with warm morning light from tall windows on the left. The front wall is completely plain and empty: no writing, no calligraphy, no medallion, no clock. There is exactly ONE single straight row of about twelve men in modest everyday clothes, standing shoulder to shoulder on a plain single-color carpet, seen exactly from behind. Nobody stands in front of this row and nobody is behind it; the space between the row and the wall is empty carpet. MOVEMENT: all twelve men bow forward together at the same moment, slowly, hands on knees, backs level, and stay bowed until the end. Nobody stays upright. Fine dust drifts in the light rays.",
 "completely locked, no movement.","quiet large hall, soft rustle of clothes."),
]
def flow(n,sn,g,yer,olay,kam,ses):
    bas=(f"Animate the attached start image as ONE continuous {sn}-second shot. Landscape 16:9. Use the image as the exact first frame.\n\nSTYLE LOCK: Keep the look, colors, lighting and composition of the start image for the whole clip. {STIL}"
         if g else f"Create ONE continuous {sn}-second shot. Landscape 16:9.\n\nSTYLE LOCK: {STIL}")
    kilit=("No new person, animal, building or object appears; nobody and nothing jumps to another place or vanishes. No angel, wing, horse, animal or human shape made of light. No women. "
      +("No text, letters, logo or watermark." if n==10 else "No minaret, dome, crescent, cross, glass lantern or modern object. No text, letters, logo or watermark.")
      +(" The Kaaba stays a simple rough stone cube with a plain dark cloth, no gold band, no pattern." if n in(1,2,9) else "")
      +(" The walls surround an open stone platform; no dome and no golden building ever appears." if n==5 else ""))
    return f"{bas} No style change, no flicker, no morphing.\n\nACTION: {olay}\n\nCAMERA: {kam} One single shot, no cuts, no shake.\n\nCONTENT LOCK: {kilit}\n\nSOUND: Only {ses} No music.\n\nENDING: The motion slows down and the last half second is calm and still."
def yaz(ad,s): open(os.path.join(D,ad),"w",encoding="utf-8").write(s)
paket=[G[i:i+11] for i in range(0,len(G),11)]
bol=[]
DUZ=["f1","f2","m10","m12","m17","m19","m21"]
duz=[g for g in G if g[0] in DUZ]
yaz("Nur_Yolu_Mirac_Duzeltme_7_Gorsel.txt",ORTAK.format(n=len(duz),liste="\n\n".join(f"{a}) {s}" for a,s,_ in duz)))
for i,p in enumerate(paket,1):
    t=ORTAK.format(n=len(p),liste="\n\n".join(f"{a}) {s}" for a,s,_ in p)); yaz(f"gemini-{i}.txt",t)
    bol.append((f"Gemini {i}. paket: {p[0][0]} – {p[-1][0]} ({len(p)} görsel)",t))
fl=[(f"Flow klip {k[0]}: {k[1]} sn, "+(f"başlangıç görseli {k[2]}" if k[2] else "görsel yükleme, yalnız metin"),k[3],flow(*k)) for k in F]
yaz("flow-klipler.md","# Miraç özel: Flow klipleri\n\n"+"\n\n".join(f"## {b}\nMetindeki yeri: {y}\n\n```\n{t}\n```" for b,y,t in fl)+"\n")
yaz("gorsel-liste.md","# Miraç özel: görsel → metindeki yeri\n\n"+"\n".join(f"- {a}: {y}" for a,_,y in G)+"\n\nf1, f2, f5, f7, f9 yalnız Flow başlangıç karesi; videoda ayrıca kullanılmaz.\n")
CSS="body{font:17px/1.5 system-ui,sans-serif;max-width:820px;margin:auto;padding:16px;background:#14100b;color:#f3e7d0}section{border-top:1px solid #5a4526;padding:16px 0}h1,h2,p{margin:0 0 10px}h2{font-size:19px;color:#f0b64a}button{font:600 16px system-ui;padding:12px 18px;border:0;border-radius:8px;background:#f0b64a;color:#14100b;cursor:pointer}button:focus-visible{outline:3px solid #fff}textarea{display:block;box-sizing:border-box;width:100%;height:150px;margin-top:10px;background:#211a11;color:#f3e7d0;border:1px solid #5a4526;font:14px/1.45 monospace}"
JS='document.querySelectorAll("button").forEach(b=>b.onclick=async()=>{const t=b.nextElementSibling;t.select();try{await navigator.clipboard.writeText(t.value)}catch(e){document.execCommand("copy")}b.textContent="KOPYALANDI";setTimeout(()=>b.textContent="PROMPTU KOPYALA",1500)})'
sec=lambda b,y,t:f"<section><h2>{html.escape(b)}</h2>"+(f"<p>{html.escape(y)}</p>" if y else "")+f"<button>PROMPTU KOPYALA</button><textarea readonly>{html.escape(t)}</textarea></section>"
yaz("Nur_Yolu_Mirac_Promptlar.html",f'<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Nur Yolu Miraç Promptlar</title><style>{CSS}</style><h1>Miraç Özel: Gemini ve Flow</h1><p>Önce 4 Gemini paketi. f1, f2, f5, f7 ve f9 Flow kliplerinin başlangıç görselidir. Flow\'da yatay 16:9 seç, önce 360p dene, tutarsa 720p al.</p>'+"".join(sec(b,"",t) for b,t in bol)+"".join(sec(b,"Metindeki yeri: "+y,t) for b,y,t in fl)+f"<script>{JS}</script></html>")
assert len(G)==44 and len({g[0] for g in G})==44 and all(k[2] is None or k[2] in {g[0] for g in G} for k in F)
print(len(paket),[len(p) for p in paket],sum(k[1] for k in F),"sn")
