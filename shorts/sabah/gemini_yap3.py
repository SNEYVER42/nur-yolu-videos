"""Sabah Shorts S19–S28 Gemini promptları. Kurallar ve kalıp gemini_yap2.py'den gelir. Bu klasörde çalıştır.
Çıktı: gemini-promptlari-3.md + metinli, kopyalama düğmeli HTML."""
import html, re
import gemini_yap2 as g
BG = "Bu videoda sahnelerin çoğu günümüzde geçer; [KISSA] sahnelerinde dönem 7. yüzyıl Arabistan'ıdır."
A7 = "Dönem 7. yüzyıl Medine'si."
YOK = "Peygamber HİÇ GÖSTERİLMEZ: bedeni, eli, ayağı, gölgesi, silueti yok. Yerine boş mekân, eşya ve doğa çizilir."
B = {
"s19": ("Evden çıkma duası", BG, "- YOLCU: 7. yüzyıl adamı, orta boylu, krem uzun elbise, zeytin yeşili aba, beyaz sarık. Yalnız arkadan.", [
 "[BUGÜN] Yakın çekim: Yusuf'un eli evin ahşap kapısının kolunda, kapı aralık, dışarıdan altın sabah ışığı süzülüyor. Kazağının kolu görünüyor.",
 "[BUGÜN] Yusuf kapının eşiğinde durmuş, gözleri kapalı, sakin bir yüzle içinden dua ediyor; arkasında loş ev, önünde aydınlık sokak.",
 "[KISSA] Kerpiç bir evin alçak kapısından çıkan YOLCU, arkadan; önünde uzun bir çöl yolu ve gün doğumu.",
 "[KISSA] Medine'de sade bir kerpiç mescidin boş girişinden yükselen nur ışıması; önünde yere oturmuş dört adam arkadan, ışığa dönük.",
 "[KISSA] YOLCU iki yanı uçurum olan dar bir patikada güvenle yürüyor, arkadan; patika boyunca ayaklarının altında yumuşak altın bir yol aydınlanıyor.",
 "[KISSA] YOLCU'nun çevresinde kâğıt rüzgârlar ve toz fırtınası; tam bulunduğu yer dingin ve ışıklı. Kamera uzakta ve arkada.",
 "[KISSA] Koyu gri, biçimsiz kâğıt sis tabakaları ışıklı yoldan geri çekiliyor, uzaklaşıyor. İnsan, yaratık, yüz ya da göz yok.",
 "[BUGÜN] Kapının yanındaki askıda anahtarlar, bir çanta ve ekranı kapalı bir telefon; yanlarında boş bir kanca. Sabah ışığı.",
 "[BUGÜN] Yusuf kalabalık bir caddede omuzları dik, huzurlu yürüyor; üstüne sıcak ışık düşüyor.",
 "[BUGÜN] Yusuf akşam aynı kapıdan eve giriyor, yüzünde şükreden hafif bir gülümseme; dışarıda gün batımı."]),
"s20": ("Seyyidü'l-istiğfar", BG, "- KUL: orta boylu, ince, gri-mavi uzun elbise, başı açık, kısa koyu saç. Yalnız arkadan.", [
 "[KISSA] Uçsuz bucaksız yıldızlı bir gökyüzünün altında, tepede diz çökmüş KUL, arkadan, avuçları açık; çok geniş kadraj, insan küçücük.",
 "[KISSA] Dağlar, denizler, ormanlar ve yıldızlar kat kat kâğıt katmanları hâlinde açılıyor; yaratılışın genişliği. İnsan yok.",
 "[KISSA] KUL yağmur sonrası filizlenmiş bir tarlada, arkadan; topraktan yeni çıkan yeşil filizlere bakıyor.",
 "[KISSA] KUL uzun, kıvrımlı bir yolda sırtında ağır bir taş çuvalıyla yürüyor, arkadan; akşam ışığı.",
 "[KISSA] Yakın çekim: iki açık avuç; içinde ekmek parçası, su damlası ve küçük bir çiçek, üstüne ışık düşüyor. Yalnız eller.",
 "[KISSA] KUL taş çuvalını yere bırakmış, taşlar toprağa dağılmış; o diz çökmüş, omuzları hafiflemiş, arkadan.",
 "[KISSA] Dağılan taşların arasından beyaz çiçekler açıyor, yağmur taşları yıkıyor. İnsan yok.",
 "[KISSA] Gündüz ile gecenin tek karede birleştiği bir ufuk: solda altın güneş, sağda hilal olmayan dolunay ve yıldızlar; ortada ince bir yol. İnsan yok.",
 "[KISSA] Yolun sonunda ardına kadar açık, ışıklı, yemyeşil bir bahçe kapısı; KUL ona doğru yürüyor, arkadan.",
 "[BUGÜN] Yusuf gece odasında seccadesinin üstünde diz çökmüş, ayakkabısız, avuçları açık; gözleri yaşlı ama yüzü huzurlu."]),
"s21": ("Hz. Cüveyriye ve dört cümle", A7, "- HZ. CÜVEYRİYE: koyu mor-lacivert, bol uzun elbise ve aynı renk geniş baş örtüsü. Yalnız tam arkadan, baş çevrilmez.", [
 "[KISSA] Sade kerpiç bir oda, şafak vakti; HZ. CÜVEYRİYE hasır üstünde oturuyor, tam arkadan; küçük pencereden ilk ışık giriyor.",
 "[KISSA] Aynı odanın aralık kapısından dışarıdaki boş avluya vuran nur ışıması uzaklaşıyor; odada HZ. CÜVEYRİYE arkadan, yerinde oturuyor.",
 "[KISSA] Kerpiç evlerin üstünde yükselen güneş, kısalan gölgeler; sessiz Medine sabahı. İnsan yok.",
 "[KISSA] Yerdeki güneş ışığı lekesi odanın bir ucundan öbür ucuna uzanmış; HZ. CÜVEYRİYE aynı yerde, tam arkadan, aynı duruşta.",
 "[KISSA] Odanın açık kapısı kuşluk güneşiyle dolu, eşikte kenarsız nur ışıması; HZ. CÜVEYRİYE arkadan, ışığa dönük oturuyor.",
 "[KISSA] Eski, sade bir terazi: bir kefesinde binlerce küçük parlak boncuk, öbür kefesinde yalnız dört ışıklı taş; dört taşın olduğu kefe aşağıda. İnsan yok.",
 "[KISSA] Sayısız yaratılmış: kuşlar, balıklar, ağaçlar, kum taneleri ve yıldızlar tek bir geniş manzarada iç içe. İnsan yok.",
 "[KISSA] Uçsuz bucaksız gökyüzünde kat kat yükselen ışıklı bulut katmanları; büyüklük duygusu. Taht, yüz ya da insan biçimi yok.",
 "[KISSA] Mürekkep gibi lacivert bir deniz, kıyısında ağaçtan kalemler ve açık boş sayfalar; sayfalarda hiç yazı yok.",
 "[BUGÜN] Yusuf sabah otobüs durağında, elinde tesbih, dudaklarında hafif bir gülümseme; arkasında uyanan şehir."]),
"s22": ("Hz. Yûnus'un duası", g.ESKI, "- " + YOK, [
 "[KISSA] Gece denizinin derinliği: koyu lacivert kâğıt dalgaların altında dev bir balığın sakin silueti; karnında küçücük, sıcak bir ışık parlıyor. Korkutucu değil.",
 "[KISSA] Kerpiç evli eski bir şehirden uzaklaşan boş bir yol; akşam ışığı, yolda ayak izleri. İnsan yok.",
 "[KISSA] Fırtınada sallanan yelkenli eski ahşap bir gemi, dev kâğıt dalgalar; güvertede küçük, yüzü seçilmeyen denizciler arkadan.",
 "[KISSA] Denizin yüzeyinden aşağı inen hava kabarcıkları ve sönen ay ışığı; aşağısı kapkaranlık. İnsan yok.",
 "[KISSA] Dev balığın içi: kubbe gibi kıvrılan koyu mavi kâğıt katmanları, boş ve karanlık; ortada ince, sıcak bir ışık huzmesi. İnsan yok.",
 "[KISSA] Üst üste üç karanlık katman: gece göğü, deniz, balığın karnı; en alttan yukarı doğru ince altın zerreler yükseliyor.",
 "[KISSA] Altın zerreler denizin yüzeyini aşıp yıldızlı göğe ulaşıyor; su aydınlanıyor. İnsan yok.",
 "[KISSA] Dev balık şafakta sakin bir kıyıya yaklaşmış, dalgalar yumuşak; kumsal bomboş ve aydınlık.",
 "[KISSA] Kumsalda geniş yapraklı, gölge veren yemyeşil bir bitki; altında serin bir gölge, gün doğumu. İnsan yok.",
 "[BUGÜN] Yusuf gece karanlık odasında yatağının kenarında avuçlarını açmış dua ediyor; kapının altından ince sıcak bir ışık giriyor."]),
"s23": ("Keder ve borçtan sığınma", BG, "- ENES: 7. yüzyıl genci, ince, açık kahverengi elbise, krem başlık. Yalnız arkadan.", [
 "[BUGÜN] Yusuf gece yatakta uyanık, gözleri tavanda; başucunda sönük lamba, komodinde üst üste kâğıtlar. Kâğıtlarda yazı yok.",
 "[BUGÜN] Yusuf mutfak masasında başını ellerinin arasına almış, önünde boş bir cüzdan ve birkaç zarf; gece lambası.",
 "[KISSA] Sade kerpiç bir evin kapısından yükselen nur ışıması; ENES elinde su testisiyle kapının dışında, arkadan, ışığa dönük.",
 "[KISSA] Tek başına bir ağaç: yarısı fırtına bulutlarının altında, yarısı kuru yaprak dökmüş. Kaygı ve üzüntü duygusu. İnsan yok.",
 "[KISSA] Yarım kalmış bir duvar, yanında dokunulmamış taşlar ve bir kürek; güneş tepede. İnsan yok.",
 "[KISSA] Kapalı bir sandık ve üstünde kilit; hemen yanında boş bir kâse. Loş, sade oda. İnsan yok.",
 "[KISSA] Sırtında dev bir kaya taşıyan bir adam yokuş çıkıyor, tam arkadan, yüzü görünmüyor; akşam ışığı.",
 "[KISSA] Aynı kaya yol kenarına bırakılmış, üstünde filizlenen yeşil bir dal; yol aydınlık ufka uzanıyor. İnsan yok.",
 "[BUGÜN] Yusuf gece penceresinin önünde avuçlarını açmış dua ediyor, yüzünde sakinleşen bir ifade; dışarıda uyuyan şehir.",
 "[BUGÜN] Yusuf sabah güneşinde evden çıkıp işe yürüyor, omuzları dik, yüzü umutlu."]),
"s24": ("Hz. Fâtıma'nın isteği", A7, "- HZ. FÂTIMA: koyu yeşil, bol uzun elbise ve aynı renk geniş baş örtüsü. Yalnız tam arkadan, baş çevrilmez, elleri örtüsünün içinde.\n- HZ. ALİ: orta boylu, geniş omuzlu, açık kahverengi elbise, krem sarık. Yalnız arkadan.\n- HZ. ÂİŞE: kiremit rengi bol elbise ve baş örtüsü. Yalnız tam arkadan.", [
 "[KISSA] Sade kerpiç bir evde taş el değirmeni; başında HZ. FÂTIMA tam arkadan oturuyor, yerde un ve buğday taneleri.",
 "[KISSA] Yakın çekim: aşınmış taş el değirmeni ve ahşap kolu, çevresine dökülmüş un. İnsan ve el yok.",
 "[KISSA] Kapının önünde dolu su kırbası, süpürge ve odun yığını; evin bitmeyen işleri. İnsan yok.",
 "[KISSA] HZ. FÂTIMA dar bir Medine sokağında yürüyor, tam arkadan; ikindi güneşi, uzun gölgeler.",
 "[KISSA] Sade bir evin kapısında HZ. FÂTIMA ile HZ. ÂİŞE yan yana, ikisi de tam arkadan; ev boş, içeride kandil yanıyor.",
 "[KISSA] Gece, HZ. FÂTIMA ile HZ. ALİ'nin küçük evi dışarıdan; penceresinden zayıf kandil ışığı, üstünde yıldızlar.",
 "[KISSA] Evin loş içi: açık kapının eşiğinden yükselen kenarsız nur ışıması boş, düzgün serilmiş hasır döşeği aydınlatıyor. İnsan yok.",
 "[KISSA] Gece göğünde üç öbek hâlinde süzülen yüz küçük altın ışık tanesi, evin damının üstünde. İnsan yok.",
 "[KISSA] Sabah olmuş; el değirmeni pencereden giren ışığın içinde duruyor, yanında taze ekmek. Huzur. İnsan yok.",
 "[BUGÜN] Yusuf gece yatağında; telefonu komodine ekranı kapalı bırakmış, elinde tesbih, gözleri kapanmak üzere, yüzü huzurlu."]),
"s25": ("Hz. Ümmü Seleme'nin duası", A7, "- HZ. ÜMMÜ SELEME: siyah-kahverengi, bol uzun elbise ve aynı renk geniş baş örtüsü. Yalnız tam arkadan, baş çevrilmez.", [
 "[KISSA] Loş, sade bir odada HZ. ÜMMÜ SELEME tek başına oturuyor, tam arkadan; duvarda asılı boş bir erkek abası.",
 "[KISSA] Kapının yanında duran bir çift eski erkek sandaleti ve bir yolcu değneği; üstlerine akşam ışığı düşüyor. İnsan yok.",
 "[KISSA] Çölde uzaklaşan küçük bir kervan; tek deve ve yanında yürüyen küçük bir aile, çok uzakta ve arkadan.",
 "[KISSA] Sade bir kerpiç mescidin boş girişinden yükselen nur ışıması; dışarıda oturan birkaç kadın tam arkadan, ışığa dönük.",
 "[KISSA] Gece; HZ. ÜMMÜ SELEME avluda, tam arkadan, yıldızlı göğe dönük oturuyor.",
 "[KISSA] Kurumuş bir dalın ucunda tek bir yeşil tomurcuk; arkada yağmur bulutları açılıyor. İnsan yok.",
 "[KISSA] Aynı avluda mevsim geçmiş: çiçek açmış bir ağaç, yerde beyaz taç yapraklar. İnsan yok.",
 "[KISSA] Evin ahşap kapısı dışarıdan; altından ve aralıklarından içeri dolan sıcak sabah ışığı. İnsan yok.",
 "[KISSA] HZ. ÜMMÜ SELEME aydınlık kapıya doğru yürüyor, tam arkadan; önündeki avlu ışık ve çiçek dolu.",
 "[BUGÜN] Yusuf bir mezarlıkta sade bir taşın önünde, elinde çiçek, avuçları açık dua ediyor; gözleri nemli ama umutlu. Taşta yazı yok."]),
"s26": ("Hz. İbrâhim ateşe atılırken", g.ESKI, "- " + YOK + "\n- KALABALIK: koyu kırmızı ve gri kıyafetli insanlar; çok uzakta ve arkadan.", [
 "[KISSA] Geniş bir ovada dağ gibi yükselen dev bir ateş; önünde küçücük KALABALIK, arkadan. Gökyüzü turuncu.",
 "[KISSA] Ovaya yığılmış dev odun yığınları, odun taşıyan küçük insanlar arkadan; gün batımı.",
 "[KISSA] Kırılmış taş heykel parçaları yerde, sessiz ve boş eski bir tapınak avlusu. İnsan yok.",
 "[KISSA] Ateşin yakın çekimi: kat kat kâğıt alevler, uçuşan kıvılcımlar. İnsan yok.",
 "[KISSA] Aynı ateşin tam ortasında yemyeşil, serin, çiçekli bir bahçe açılmış; alevler çevresinde geri çekiliyor. İnsan yok.",
 "[KISSA] Alevlerin yerini yavaşça yeşil yapraklar ve su damlaları alıyor; turuncudan yeşile geçiş. İnsan yok.",
 "[KISSA] KALABALIK hayretle geri çekilmiş, arkadan ve uzaktan; önlerinde ışıklı yeşil bahçe.",
 "[KISSA] 7. yüzyıl Arabistan'ı: çölde gece kurulmuş bir ordugâh, uzakta sıra sıra ateşler; ön planda birkaç sahabe arkadan, sakin duruyor. Silah yok.",
 "[KISSA] Sabah; sade kıyafetli bir grup sahabe arkadan, ışıklı Medine'ye dönüyor. Silah yok, minare yok.",
 "[BUGÜN] Yusuf büyük bir binanın kapısı önünde derin bir nefes alıyor, elini kalbine koymuş; yüzünde sakin bir güven."]),
"s27": ("Habersiz edilen dua", BG, "- YUSUF'UN ANNESİ: 55 yaşında, açık mavi baş örtülü, krem uzun hırkalı. Yalnız tam arkadan.", [
 "[BUGÜN] Yusuf gece odasında avuçlarını açmış dua ediyor; başının üstünde, tavana yakın, biçimsiz, yumuşak, kenarsız sıcak bir ışık. İnsan biçimi ya da kanat yok.",
 "[KISSA] Kerpiç bir mescidin boş girişinden yükselen nur ışıması; önünde oturan dört adam arkadan, ışığa dönük.",
 "[KISSA] Birbirinden uzak iki tepede iki küçük ev, gece; birinin damından öbürüne uzanan ince altın ışık köprüsü. İnsan yok.",
 "[BUGÜN] Uzakta başka bir evde YUSUF'UN ANNESİ mutfakta, tam arkadan; pencereden içeri sıcak bir ışık doluyor, o farkında değil.",
 "[KISSA] Bir kuyudan komşunun testisine su dolduruluyor; aynı anda kuyunun yanındaki öbür testi de kendiliğinden dolmuş. Yalnız testiler, insan yok.",
 "[BUGÜN] Yusuf bir hastane koridorunda oturmuş, gözleri kapalı, ellerini birleştirmeden avuçları açık dua ediyor; sakin ışık.",
 "[KISSA] Aynı ağacın iki dalı: birine düşen yağmur öbürünü de yeşertiyor. İnsan yok.",
 "[BUGÜN] Yusuf'un elinde eski, sararmış bir fotoğraf çerçevesi; çerçevenin içi yalnız bulanık bir manzara. Yüzünde özlem.",
 "[BUGÜN] Yusuf ile bir arkadaşı kalabalık sokakta ayrı yönlere yürüyor; arkadaşı tam arkadan. Aralarında ince sıcak bir ışık.",
 "[BUGÜN] Yusuf sabah penceresinin önünde gülümsüyor, elini kalbine koymuş; dışarıda aydınlanan şehir."]),
"s28": ("Sofradan kalkarken", BG, "- ÇİFTÇİ: orta boylu, toprak rengi elbise, hasır başlık. Yalnız arkadan.", [
 "[BUGÜN] Sade bir sofra, yemek bitmiş: boş tabak, yarım ekmek, su bardağı; Yusuf ellerini açmış dua ediyor, yüzünde şükür.",
 "[KISSA] 7. yüzyıl Medine'sinde yere serilmiş sade sofra: hurma, arpa ekmeği, su testisi; çevresinde birkaç adam arkadan.",
 "[KISSA] Bulutlar kurak bir tarlanın üstüne yağmur bırakıyor; toprak koyulaşıyor. İnsan yok.",
 "[KISSA] Toprağın kesiti: karanlıkta çatlayan bir buğday tohumu, ince kök ve yukarı uzanan yeşil filiz.",
 "[KISSA] Altın başaklarla dolu uçsuz bucaksız tarla, rüzgârda eğiliyor; ÇİFTÇİ uzakta, arkadan.",
 "[KISSA] Su değirmeni ve yanında un çuvalları; sabah ışığında uçuşan un tozu. İnsan yok.",
 "[KISSA] Taş fırının içinde kabaran ekmekler, sıcak turuncu ışık. İnsan yok.",
 "[BUGÜN] Yakın çekim: Yusuf'un avucunda bir parça ekmek, üstüne pencereden ışık düşüyor; buhar tütüyor.",
 "[BUGÜN] Yusuf sofrada, yanında altı yaşında mavi kazaklı erkek yeğeni; ikisi de avuçlarını açmış, çocuk onu taklit ediyor.",
 "[BUGÜN] Akşam güneşinde toplanmış tertemiz bir masa, ortada bir vazo çiçek; Yusuf mutfaktan huzurla bakıyor."]),
}
g.B = B
metin = dict(re.findall(r"^## (S\d+) .*?\n(.*?)(?=\n## |\Z)", open("metinler-3.md", encoding="utf-8").read(), re.S | re.M))
baslik = dict(re.findall(r"^## (S\d+) (.*)$", open("metinler-3.md", encoding="utf-8").read(), re.M))
assert [k.upper() for k in B] == list(metin)
eski = open("Nur_Yolu_Sabah_8_Gemini.html", encoding="utf-8").read()
bas, son = eski[:eski.index("<h1>")].replace("8 Gemini Promptu", "10 Dua"), eski[eski.index("<script>"):]
md, kart = ["# Sabah Shorts S19–S28 — Gemini promptları (üretici: gemini_yap3.py)\n"], []
for k, (ad, _, _, s) in B.items():
    p = g.prompt(k); K = k.upper()
    assert len(s) == 10 and all(x.startswith(("[KISSA]", "[BUGÜN]")) for x in s) and "{" not in p, k
    n = len(metin[K].split("\n", 1)[1].split()); assert 95 <= n <= 150, (k, n); print(K, n, "kelime")
    md.append(f"## {K} {ad}\n\n```\n{p}\n```\n")
    kart.append(f"<section><h2>{K} · {html.escape(baslik[K])}</h2><details><summary>Metni oku</summary><p>{html.escape(metin[K].strip()).replace(chr(10), '<br><br>')}</p></details><button>Görsel promptunu kopyala</button><textarea readonly aria-label=\"{html.escape(ad)} promptu\">{html.escape(p)}</textarea></section>")
open("gemini-promptlari-3.md", "w", encoding="utf-8").write("\n".join(md))
open("Nur_Yolu_Sabah_10_Dua.html", "w", encoding="utf-8").write(bas.replace("</style>", "summary{cursor:pointer;font-weight:600;padding:8px 0}details{margin-bottom:12px}</style>") + "<h1>Nur Yolu Sabah: 10 dua</h1><p>Önce metni oku ve onayla. Sonra her video için yeni bir Gemini sohbeti aç, promptu yapıştır. Her prompt 10 görsel üretir.</p>" + "".join(kart) + "\n" + son)
print(len(B), "prompt; en uzun", max(len(g.prompt(k)) for k in B), "karakter")
