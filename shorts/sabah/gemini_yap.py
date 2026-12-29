"""Sabah Shorts Gemini promptları: her bölüm tek prompt, sahneler numaralı, sonda tek ZIP isteği."""
ORTAK = """Dikey 9:16, 1440x2560, yüksek ayrıntılı, aydınlık ve sıcak ışıklı görseller üret. Görsellerde hiçbir yazı, harf ya da logo olmasın.
İKİ TARZ VAR, sahne başında hangisi olduğu yazıyor:
- [BUGÜN]: yumuşak, sıcak 3D animasyon filmi tarzı (yuvarlak hatlar, canlı ama yumuşak renkler, sinematik ışık). Bu sahnelerde hep AYNI karakter var: YUSUF, 25 yaşında Türk genç erkek, kısa siyah sakal, kısa siyah saç, koyu yeşil örgü kazak, bej pantolon, kahverengi bot. Her görselde yüzü, saçı ve kıyafeti birebir aynı.
- [KISSA]: katmanlı kâğıt-kesim dokulu illüstrasyon, sıcak turuncu-yeşil-krem tonlar, kâğıt katmanları arasında yumuşak gölge, 7. yüzyıl Arabistan'ı.
KESİN KURALLAR: Peygamber Efendimiz asla çizilmez, hiçbir biçimde gösterilmez; onun sözü geçen yerde yalnız boş bir mekândan yükselen kenarsız, yumuşak, güçlü bir nur ışıması olur (top ya da küre değil). Kıssadaki insanlar (sahabe, eski zaman insanları) yalnız arkadan ya da uzaktan siluet olarak görünür, yüzleri görünmez. Kadınlar kapalı ve sade giyimli, kamera tam arkada, yüzlerinin hiçbir yeri görünmez. Kan, korku, karanlık sahne yok."""
SON = "Tüm görselleri tek seferde, kolay indirilebilir TEK BİR ZIP dosyası olarak ver; dosya adları s01, s02, s03 … sırasıyla olsun."

B = {
"S01 Âyetelkürsî bekçisi": [
 "[BUGÜN] Gece, sıcak abajur ışığıyla aydınlanmış sade bir yatak odası. Yusuf yatağın kenarına oturmuş, telefonu komodine bırakıyor; arkasında yumuşak, koruyucu altın bir ışık halesi hafifçe beliriyor.",
 "[KISSA] Gece, Medine'de hurma yığınlarının durduğu bir avlu; ay ışığı. Uzakta arkadan görünen bir bekçi (Ebû Hüreyre) hurmaların başında duruyor.",
 "[KISSA] Aynı avlu; bir gölge, hurma yığınına eğilmiş avuçlarını dolduruyor; bekçi arkadan görünerek onun bileğini yakalıyor.",
 "[KISSA] Üçüncü gece; hırsız siluet olarak yere çökmüş, el kaldırıp konuşuyor; bekçi arkadan dinliyor, ay ışığı ikisinin arasına düşüyor.",
 "[KISSA] Sabah; Medine'nin sade kerpiç evleri, boş bir mescit girişinden yükselen kenarsız yumuşak nur ışıması; önünde arkadan görünen bekçi saygıyla bekliyor.",
 "[BUGÜN] Yusuf yatağında oturmuş, avuçlarını açmış dua ediyor; komodinde açık duran yeşil kaplı bir Kur'an, abajur ışığı.",
 "[BUGÜN] Yusuf yatmış, gözleri kapalı, huzurla uyuyor; yatağın çevresinde yumuşak altın bir ışık kubbesi onu sarıyor; pencereden mavi ay ışığı.",
 "[BUGÜN] Yakın çekim: Yusuf'un elinde telefon, yorum yazma ekranına başparmağıyla dokunuyor; ekranda yazı yok, sadece klavye ışığı.",
],
"S02 Sabah duası": [
 "[BUGÜN] Gün doğumu; Yusuf evinin kapısında, ayakkabısını giymiş, kapı kolunu tutuyor; dışarıdan altın sabah ışığı içeri vuruyor.",
 "[BUGÜN] Yusuf kapının eşiğinde durmuş, gözlerini kapatıp dudakları kapalı şekilde içinden dua ediyor; omzunun üstünde yumuşak koruyucu bir ışık.",
 "[BUGÜN] Yusuf sabah kalabalığında kaldırımda yürüyor; çevresindeki koşturmaya rağmen etrafında ince, şeffaf bir ışık kalkanı var.",
 "[BUGÜN] Yağmurlu bir sokak; Yusuf'un üstüne düşen yağmur damlaları ışık kalkanından kayıp gidiyor, o sakin.",
 "[KISSA] Gece gökyüzü ve sonsuz yıldızlar; altında küçük bir kerpiç ev, kapısından sıcak ışık sızıyor; gökle yer arasında yumuşak bir nur ışıması.",
 "[BUGÜN] Yusuf iş yerinde masasında çalışıyor, yüzünde huzurlu bir gülümseme; pencereden öğle güneşi.",
 "[BUGÜN] Akşam; Yusuf eve dönüyor, kapıdan giriyor; sokak lambaları yanmış, gökyüzü turuncu-mor.",
 "[BUGÜN] Yakın çekim: Yusuf'un elinde telefon, yorum yazma ekranına dokunuyor; ekranda yazı yok.",
],
"S03 Sabah namazı": [
 "[BUGÜN] Gün doğmadan önce, mavi alacakaranlıkta bir oda; Yusuf seccadede secdede; pencereden ilk ışık seccadeye düşüyor.",
 "[BUGÜN] Komodinde çalan bir telefon alarmı; Yusuf'un eli ertele düğmesine uzanmışken duruyor.",
 "[BUGÜN] Banyoda Yusuf soğuk suyla abdest alıyor, yüzünden su damlaları düşüyor, nefesi buhar olmuş.",
 "[BUGÜN] Sabah ezanı vakti, mahalle camisinin avlusu; Yusuf ceketini düzelterek arkadan görünen birkaç adamla birlikte içeri yürüyor; gökyüzü lacivertten pembeye dönüyor.",
 "[KISSA] Şafak vakti Medine; kerpiç bir mescidin girişinden yükselen kenarsız güçlü nur ışıması; arkadan görünen saf saf insanlar.",
 "[BUGÜN] Yusuf namaz sonrası seccadede oturmuş, ellerini açmış; arkasındaki pencerede güneş doğuyor, oda altın rengine boyanıyor.",
 "[BUGÜN] Yusuf sabah sokağına çıkıyor; çevresinde yumuşak koruyucu bir ışık halkası, şehir yeni uyanıyor.",
 "[BUGÜN] Yakın çekim: Yusuf telefonda sabaha alarm kuruyor, saat çarkı ekranda; rakam ya da yazı görünmesin.",
],
"S04 Cenazede üç şey": [
 "[BUGÜN] Sabah sisi içinde sade bir mezarlık yolu, uzun selvi ağaçları; arkadan görünen bir grup erkek omuzlarında yeşil örtülü bir tabutla yürüyor.",
 "[BUGÜN] Aynı kalabalık; kalabalığın arasında üç ışık yürüyor: biri sıcak turuncu (aile), biri altın sarısı (mal), biri yumuşak beyaz (amel).",
 "[BUGÜN] Mezar başı; arkadan görünen aile mezarın başında duruyor, sonra mezarlık kapısına doğru geri dönüyorlar.",
 "[BUGÜN] Boş bir ev odası; masada bir saat, anahtarlar, bir cüzdan; başka bir elin onları aldığı an (yalnız el görünsün).",
 "[BUGÜN] Mezarın yanında yalnız kalan yumuşak beyaz ışık; toprak kapanmış, ışık mezarın üstünde sakin duruyor.",
 "[BUGÜN] Yusuf sabah evden çıkarken kapı önüne gizlice bir ekmek poşeti bırakıyor; kimse görmüyor; arkasında yumuşak beyaz bir ışık.",
 "[BUGÜN] Yusuf yaşlı bir komşunun ağır pazar çantasını taşıyor; komşu arkadan görünüyor.",
 "[BUGÜN] Yakın çekim: Yusuf'un elinde telefon, yorum yazma ekranına dokunuyor; ekranda yazı yok.",
],
"S05 Yarım hurma": [
 "[BUGÜN] Yakın çekim: ahşap bir tabakta tek bir yarım hurma; sabah ışığı, sıcak tonlar.",
 "[BUGÜN] Yusuf mutfak tezgâhında hurma kutusunu açmış, bir hurmayı ikiye bölüyor.",
 "[KISSA] Medine pazarı; arkadan görünen bir adam, elinde yarım hurmayla yoksul birine uzanıyor; ikisi de arkadan ya da uzaktan.",
 "[KISSA] Boş bir mescit avlusundan yükselen kenarsız yumuşak nur ışıması; yerde bir hurma çekirdeği.",
 "[BUGÜN] Yusuf'un cüzdanı boş açık; ama yüzünde gülümseme var, kapıda bir yaşlıya selam veriyor.",
 "[BUGÜN] Yusuf fırında kasiyere teşekkür ediyor, ikisi de gülümsüyor (kasiyer genç bir erkek).",
 "[BUGÜN] Yusuf cami çıkışındaki yardım kutusuna küçük bir bozuk para bırakıyor; yakın çekim el ve kutu.",
 "[BUGÜN] Yakın çekim: Yusuf'un elinde telefon, yorum yazma ekranına dokunuyor; ekranda yazı yok.",
],
"S06 Yoldaki dal": [
 "[KISSA] Sabah güneşinde toprak bir yol; yolun ortasına uzanmış dikenli bir ağaç dalı; uzakta yürüyen insan siluetleri.",
 "[KISSA] Arkadan görünen bir adam yolda durmuş, dala bakıyor.",
 "[KISSA] Aynı adam arkadan görünerek dalı iki eliyle tutup yolun kenarına çekiyor; tozlar ışıkta parlıyor.",
 "[KISSA] Temizlenmiş yol; uzaktan geçen bir kervan rahatça ilerliyor; gökte yumuşak bir nur ışıması.",
 "[KISSA] Arkadan görünen aynı adam ışıklı, yeşil, nehirli bir bahçe kapısından içeri yürüyor.",
 "[BUGÜN] Yusuf kaldırımda yürürken yere düşmüş bir cam şişeyi görüyor ve eğiliyor.",
 "[BUGÜN] Yusuf şişeyi çöp kutusuna atıyor; arkasında bir anne arkadan görünerek bebek arabasını rahatça sürüyor.",
 "[BUGÜN] Yakın çekim: Yusuf'un elinde telefon, yorum yazma ekranına dokunuyor; ekranda yazı yok.",
],
"S07 Susuz köpek": [
 "[KISSA] Kızgın çölde yalnız yürüyen bir adam, arkadan; güneş tepede, toz bulutu.",
 "[KISSA] Taş örgülü eski bir kuyu; adam arkadan görünerek kuyunun kenarından aşağı iniyor.",
 "[KISSA] Kuyunun kenarında susuzluktan dilini çıkarmış, nemli toprağı yalayan zayıf bir köpek.",
 "[KISSA] Adam kuyunun içinde, arkadan görünüyor; deri ayakkabısını suyla dolduruyor, su ışıkta parlıyor.",
 "[KISSA] Adam kuyudan tırmanıyor, ayakkabıyı ağzıyla tutuyor (yüzü görünmeyecek açıdan, arkadan/yandan siluet).",
 "[KISSA] Köpek ayakkabıdaki sudan içiyor; adam arkadan diz çökmüş izliyor; üstlerinde yumuşak bir nur ışıması.",
 "[BUGÜN] Yusuf apartman önünde sokak kedisine bir kap su ve mama bırakıyor.",
 "[BUGÜN] Yakın çekim: Yusuf'un elinde telefon, yorum yazma ekranına dokunuyor; ekranda yazı yok.",
],
"S08 Terazide en ağır şey": [
 "[BUGÜN] Gökyüzünde, bulutların arasında dev, ışıklı, eski pirinç bir terazi; iki kefesi de boş.",
 "[BUGÜN] Terazinin bir kefesine seccade ve tesbih konmuş; öteki kefeye küçük parlayan bir kalp konuyor ve kefe ağır basıyor.",
 "[BUGÜN] Yusuf mutfakta annesiyle konuşuyor; annesi arkadan görünüyor, Yusuf sakin ve saygılı.",
 "[BUGÜN] Yusuf trafikte arabasında, biri önüne kırıyor; Yusuf derin nefes alıp gülümsüyor, elini kaldırıp yol veriyor.",
 "[BUGÜN] Yusuf kardeşiyle (genç erkek) koltukta, telefonunu kaptıran kardeşine kızmak yerine gülüyor.",
 "[KISSA] Kerpiç bir mescit girişinden yükselen kenarsız güçlü nur ışıması; önünde arkadan oturan insanlar dinliyor.",
 "[BUGÜN] Yusuf bir arkadaşına sarılıp özür diliyor; arkadaşı arkadan görünüyor.",
 "[BUGÜN] Yakın çekim: Yusuf'un elinde telefon, yorum yazma ekranına dokunuyor; ekranda yazı yok.",
],
"S09 Gülümseme sadakası": [
 "[BUGÜN] Sabah; Yusuf apartman kapısında yaşlı komşu amcaya gülümseyerek selam veriyor (amca yandan, sıcak).",
 "[BUGÜN] Yusuf'un yüzünden çıkan küçük altın ışık kıvılcımları, karşısındakinin göğsüne doğru süzülüyor.",
 "[BUGÜN] Yusuf yolunu soran bir turiste eliyle yolu gösteriyor.",
 "[BUGÜN] Yusuf kaldırımdaki bir taşı ayağıyla kenara itiyor.",
 "[BUGÜN] Fırında küçük bir çırak çocuk ekmek uzatıyor; Yusuf ona gülümsüyor, çocuk da gülümsüyor.",
 "[KISSA] Medine sokağında arkadan görünen iki adam karşılaşıp tebessümle selamlaşıyor; ışıklı sabah.",
 "[BUGÜN] Yusuf eve girip annesine (arkadan görünüyor) sarılıyor, yüzünde kocaman bir gülümseme.",
 "[BUGÜN] Yakın çekim: Yusuf'un elinde telefon, yorum yazma ekranına dokunuyor; ekranda yazı yok.",
],
"S10 İlk sorulacak şey": [
 "[BUGÜN] Işıklı, sonsuz beyaz bir mekânda masa üstünde kapalı, eski, büyük bir defter; üstüne yumuşak bir ışık düşüyor.",
 "[BUGÜN] Defterin ilk sayfası açılıyor; sayfadan seccade şeklinde yumuşak bir ışık yükseliyor (yazı yok).",
 "[BUGÜN] Arka planda sıra bekleyen öteki defterler: biri altın kaplı (mal), biri çanta şeklinde (iş), biri konuşma balonu şeklinde (sözler); hepsi biraz bulanık.",
 "[KISSA] Kerpiç bir mescit girişinden yükselen kenarsız güçlü nur ışıması; arkadan görünen saf saf insanlar namazda.",
 "[BUGÜN] Yusuf ofiste saate bakıyor, bilgisayarı kapatıp kalkıyor.",
 "[BUGÜN] Yusuf ofisin sessiz bir köşesinde seccadeye durmuş namaz kılıyor; pencereden öğle ışığı.",
 "[BUGÜN] Namazdan sonra Yusuf ellerini açmış, yüzünde huzur; arkasında yumuşak bir ışık.",
 "[BUGÜN] Yakın çekim: Yusuf'un elinde telefon, yorum yazma ekranına dokunuyor; ekranda yazı yok.",
],
}
out = ["# Sabah Shorts — Gemini promptları (her bölüm tek prompt)\n"]
for ad, sahneler in B.items():
    s = "\n".join(f"{i}. {x}" for i, x in enumerate(sahneler, 1))
    out.append(f"## {ad}\n\n```\n{ad} için {len(sahneler)} görsel üret.\n\n{ORTAK}\n\nSAHNELER:\n{s}\n\n{SON}\n```\n")
open("gemini-promptlari.md", "w").write("\n".join(out))
print(len(B))
