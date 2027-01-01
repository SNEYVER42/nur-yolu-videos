"""2. tur (hedef en az 8 puan): 3 yeni görsel + 8 yeni Flow klibi sayfası. Çıktı: 2-tur.html"""
import html, re
t = open("kalan-isler.html").read(); BAS = t[:t.index("<h1>")]; BAS = re.sub(r"<title>.*?</title>", "<title>Kabirde İlk Gece: 2. tur</title>", BAS)
SCRIPT = t[t.rindex("<script"):]
TARZ = "Sinematik, gerçekçi yağlı boya tarzında belgesel resmi; görünür ama ince fırça dokusu, zengin ayrıntı, doğal malzeme. Renkler: koyu gece laciverdi, toprak kahvesi, sıcak amber ve krem. Işık yumuşak ve yönlü; gölgeler derin ama içindeki ayrıntı seçilir."
YASAK = "Ceset, kefen, tabut, iskelet, kan, hayalet, melek, kanatlı varlık, insan biçiminde ışık, ışık topu, hale yok. Yazı, harf, rakam, logo, filigran yok."
G = [
 ("k03-yeni", "Ayakta duran bir insanın göz hizasından aşağı doğru bakış: boş toprak yolda yeni geçmiş iki kişinin yan yana ayak izleri. İzler gerçek insan ayağı boyunda, yolun genişliğine göre küçük; en yakındaki iz bile kadraj genişliğinin en fazla on ikide biri kadar. İzler sığ, kenarları hafif dağılmış, taban deseni belli belirsiz. Her kişi sağ sol, sağ sol diye düzenli adım atmış. Yol ufka doğru kıvrılıyor, kenarlarda kuru otlar, uzakta birkaç selvi. Alçak amber güneş. İnsan yok."),
 ("kapak-b-yeni", "Aynı toprak yolun daha geniş ve daha karanlık görünüşü, güneş batmak üzere, gökyüzü koyu lacivert. Yol kadrajın ortasından ufka uzanıyor. Üzerinde iki kişinin yan yana, düzenli ve gerçek boyutta ayak izleri uzaklaştıkça küçülüyor. En yakındaki iz kadraj genişliğinin en fazla on ikide biri. İzler sığ ve doğal, dev bot izi yok, derin kabartma taban deseni yok. Ufukta ince amber ışık. İnsan, ayak, bina, mezar taşı yok."),
 ("k50-yeni", "Gündüz, büyük bir şehirde vapur iskelesine doğru yürüyen kalabalık, yerden insan boyu yükseklikten. Kalabalıktaki HERKES kameraya sırtı dönük, aynı yöne, denize doğru yürüyor; hiçbir yüz, profil ya da yanak görünmüyor. Ortada koyu kahverengi paltolu, gri bereli tek bir adam kıpırdamadan duruyor, o da tam arkadan. Çevresindeki insanlar yürürken hafif hareket bulanıklığında, o net. Erkekler mont ve palto giymiş. Birkaç kadın var, onlar da arkadan, uzun bol palto ve başörtülü. Arkada deniz, vapur ve açık gri gökyüzü."),
]
gp = ("Bu mesajda 3 ayrı görsel var. Her birini AYRI bir görsel olarak üret, toplam 3 görsel. Kolaj, panel ya da bölünmüş kare yapma. Hepsi yatay 16:9, en yüksek çözünürlükte.\n\n"
      + "\n\n".join(f"GÖRSEL {i} ({ad})\nSAHNE: {s}\nTARZ: {TARZ}\nYASAK: {YASAK}" for i, (ad, s) in enumerate(G, 1))
      + "\n\nÜç görseli yukarıdaki sırayla, tek tek ver.")
Y, K = "realistic cinematic oil-painting look", "layered paper-cut look with visible paper texture"
GENEL = "Nothing new appears and nothing disappears. Every object keeps its exact place, shape and size. No angel, ghost, winged being, human-shaped light, light ball, halo or light beam. No corpse, no shroud, no blood. No text, letters, numbers, logo or watermark."
F = [
 ("f9", "k16", 4, Y, "Tül perde rüzgârda kıpırdar", "The thin white lace curtain moves softly in a light breeze, it lifts a little and falls back. The evening light on the floor changes slightly with the curtain.", "The room stays empty. No person, no shadow of a person behind the curtain. The window, the frame and the wall do not move.", "soft fabric rustle, very light evening breeze", "The curtain is still moving gently."),
 ("f10", "k23", 6, Y, "Cemaat ağaçlı yolda yürür", "The distant crowd of men, seen only from behind, walks slowly and calmly away from the camera along the tree-lined road. Thin morning mist drifts very slowly between the trees.", "All people stay far away, small and seen from behind. No face is visible at any moment, nobody turns around. The green covered shape stays level above the shoulders. Trees and gravestones do not move.", "many slow footsteps on a dirt road far away, light wind in cypress trees", "The crowd is a little farther away, still walking."),
 ("f11", "k48", 5, K, "Kandil alevi titrer", "The small flame of the clay oil lamp flickers gently. Its warm light trembles softly on the table and on the closed book.", "The book stays closed, the pen and the jar do not move. No hand, no person. The flame stays small and keeps its place.", "very quiet night room, faint soft flame crackle", "The flame keeps burning calmly."),
 ("f12", "k50-yeni", 4, Y, "Kalabalık akar, tek adam durur", "The crowd walks past on both sides of the man and moves away toward the ferry pier. The man in the dark brown coat and grey beanie in the center stands completely still, looking at the sea.", "Everybody is seen only from behind. No face, no profile at any moment, nobody turns around or walks toward the camera. The man in the center never moves his feet.", "busy footsteps and distant city crowd murmur without any understandable word, faint seagulls", "The man is still standing, the crowd is still moving away."),
 ("f13", "k54", 4, Y, "Açıklıktaki yeşillik rüzgârda dalgalanır", "Outside the opening the green grass and the leaves of the trees sway softly in a fresh morning breeze, the small stream glitters gently. Inside, tiny dust grains float slowly in the soft light.", "The walls, the opening and the floor do not move or change shape. Nobody enters. The light does not become stronger.", "fresh light breeze over grass, very faint stream", "The grass keeps swaying calmly."),
 ("f14", "k73", 5, K, "Terazi ağır ağır dengesini bulur", "The old scale swings very slightly. The pan with the small dark stone sinks a little lower and settles on the heavy side, the pan with the dry palm leaves rises a little. Then the scale becomes still.", "The stone stays small and stays in its pan. The palm leaves stay in their pan, no leaf falls. No hand, no person. The wooden post does not move.", "soft creak of old wood and rope, light desert breeze", "The scale is still, the small stone is the heavier side."),
 ("f15", "k74", 4, K, "Kaptaki su dalgalanır", "The clean water in the clay bowl ripples softly and a small sun reflection moves on it. The palm leaves sway very gently.", "The water does not overflow. The jug, the bowl and the folded cloth do not move. No hand, no person.", "gentle clean water ripple, dry palm leaves, light breeze", "The water is almost calm."),
 ("f16", "k90", 4, Y, "Çayın buharı yükselir", "Thin steam rises slowly and naturally from the glass of tea. The warm sunlight on the wooden table moves very slightly, as if a curtain moves somewhere outside the frame.", "The phone stays face down and dark. The glass, the saucer and the spoon do not move. The tea level does not change. No hand, no person.", "very quiet morning room, faint birds far outside", "The steam is still rising gently."),
]


def bolum(bas, ust, metin):
    return f"<section><h2>{bas}</h2><p>{ust}</p><details><summary>Promptu göster</summary><pre>{html.escape(metin)}</pre></details><button>Kopyala</button></section>"


h = BAS + "<h1>1. Önce 3 görsel</h1><p>Flow'da Agent açıkken tek seferde yapıştır, 3 ayrı görsel verir. Kredi gitmiyor.</p>"
h += bolum("3 görsel: k03-yeni, kapak-b-yeni, k50-yeni", "Ek yok.", gp)
h += "<h1>2. Sonra 8 klip</h1><p>Kırmızı yazan görseli ilk kare olarak ekle, süreyi ayarla, promptu yapıştır. Önce 360p üret. Kopyalanan düğme kırmızı olur.</p>"
for no, ref, sn, tarz, ad, hareket, kilit, ses, son in F:
    p = f"""DURATION: {sn} seconds. FORMAT: horizontal 16:9.
REFERENCE: Use the attached image '{ref}' as the exact first frame.

STYLE LOCK: Keep the {tarz}, colors, light and composition of the attached image for the whole clip. No style change, no flicker, no morphing.

ACTION: {hareket}

CAMERA: Locked shot. One continuous shot. No cuts, no shake, no zoom jumps.

CONTENT LOCK: {kilit} {GENEL}

SOUND: Only natural sound: {ses}. No speech, no voices, no singing, no music.

ENDING: {son}"""
    h += bolum(f"{no}: {ad}", f'Flow, <b>{sn} saniye</b>, ek: <b class="ref">{ref}</b>' + (" (1. bölümde ürettiğin yeni görsel)" if "yeni" in ref else ""), p)
open("2-tur.html", "w").write(h + SCRIPT)
assert h.count("<button>") == 9
