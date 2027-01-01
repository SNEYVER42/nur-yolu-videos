#!/usr/bin/env python3
"""Özel film "Kabirde İlk Gece" yayın paketi: metinler (TR + 7 dil), 4 Shorts planı -> yayin-paketi.html; kapak + altyazı + metin -> zip.
Çalıştır: python3 tanitim/kabir/uret.py"""
import html, json, os, re, shutil
D = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(os.path.dirname(D)); F = f"{K}/yatay/ozel-kabir"

BASLIK = "Kabirde İlk Gece Ne Olur?"
BOLUM = [("0:00", "Son kürek toprak"), ("0:23", "Kerem'in sabahı"), ("0:47", "Bir müminin son anı"), ("1:18", "Ardından giden üç şey"), ("1:48", "Berzah"), ("2:02", "Hz. Osman neden ağlardı?"),
         ("2:21", "İki melek gelir"), ("2:37", "Üç soru"), ("3:05", "Bir soru daha"), ("3:21", "Cevap veremeyen"), ("3:46", "Kabrin genişlemesi"), ("4:14", "Güzel yüzlü misafir"),
         ("5:01", "İki kabir ve hurma dalı"), ("5:56", "Ölen için ne yapılabilir?"), ("6:27", "Selamdan önce okunan dua"), ("6:47", "Hâlâ vakit var")]
ACIKLAMA = """Son kürek toprak atılır, yakınları geri döner. Kabre konulan kişi uzaklaşan ayak seslerini işitir. Bunu bize Peygamber Efendimiz haber veriyor.

Bu filmde kabirdeki ilk geceyi âyet ve hadislerle anlattık: gelen iki melek, sorulan üç soru ve ardından gelen bir soru daha. Filmdeki Kerem gerçek biri değil, bir örnek.

Bölümler
""" + "\n".join(f"{a} {b}" for a, b in BOLUM) + """

Kaynaklar
Kur'an-ı Kerim: İbrâhim 27, Mü'minûn 99-100
Buhârî: Cenâiz 67 ve 89, Rikāk 42, Vudû 55
Müslim: Cennet 65 ve 70, Zühd 5, Vasiyyet 14, Mesâcid 128
Ebû Dâvûd: Sünnet 27, Cenâiz 69
Tirmizî: Zühd 5
Ahmed bin Hanbel, Müsned: 18534

Görüntüler ve seslendirme yapay zekâ yardımıyla hazırlandı. Peygamber Efendimiz ve melekler çizilmedi.

En doğrusunu Allah celle celâlühû bilir.

#kabirhayatı #ahiret #berzah #hadis #nuryolu"""
ETIKET = "kabirde ilk gece, kabir hayatı, kabir sorgusu, kabirde sorulan sorular, münker nekir, berzah, berzah alemi, kabir azabı, ölümden sonra ne olur, ölüm, ahiret, ahiret hayatı, salih amel, hadis, sahih hadisler, kabir duası, islami film, dini belgesel, nur yolu"
YORUM = """Filmde geçen, selamdan önce okunan dua (Müslim, Mesâcid 128):

"Allah'ım! Cehennem azabından, kabir azabından, hayatın ve ölümün fitnesinden, Mesih Deccâl'in fitnesinden sana sığınırım."

Bugün ertelediğiniz hangi işi yapacaksınız?"""

DIL = {
"İngilizce": ("What Happens on the First Night in the Grave?", """The last shovel of earth is thrown and the family walks away. The one left in the grave hears their footsteps fading. It is the Prophet ﷺ who tells us this.

This film follows the first night in the grave through the Qur'an and hadith: the two angels who come, the three questions they ask, and one more question after them. Kerem, the man in the film, is not a real person. He is an example.

Sources: Qur'an 14:27, 23:99-100; Bukhari; Muslim; Abu Dawud; Tirmidhi; Musnad Ahmad 18534.

Images and narration were made with the help of AI. The Prophet ﷺ and the angels are not depicted.
Allah knows best."""),
"Arapça": ("ماذا يحدث في أول ليلة في القبر؟", """يُهال آخر التراب ويعود الأهل إلى بيوتهم، ومن وُضع في قبره يسمع وقع نعالهم وهم ينصرفون. هكذا أخبرنا النبي ﷺ.

يعرض هذا الفيلم أول ليلة في القبر من خلال القرآن الكريم والحديث الشريف: الملكان، والأسئلة الثلاثة، وسؤال آخر يأتي بعدها. أما كرم المذكور في الفيلم فليس شخصًا حقيقيًا، بل هو مثال.

المصادر: القرآن الكريم (إبراهيم ٢٧، المؤمنون ٩٩-١٠٠)؛ صحيح البخاري؛ صحيح مسلم؛ سنن أبي داود؛ سنن الترمذي؛ مسند أحمد ١٨٥٣٤.

أُعدّت الصور والتعليق الصوتي بمساعدة الذكاء الاصطناعي، ولم يُصوَّر النبي ﷺ ولا الملائكة.
والله أعلم."""),
"Endonezce": ("Apa yang Terjadi pada Malam Pertama di Alam Kubur?", """Tanah terakhir ditimbunkan, lalu keluarga pulang. Orang yang ada di dalam kubur mendengar langkah kaki mereka yang menjauh. Hal ini dikabarkan oleh Nabi ﷺ.

Film ini menceritakan malam pertama di alam kubur berdasarkan Al-Qur'an dan hadis: dua malaikat yang datang, tiga pertanyaan, dan satu pertanyaan lagi sesudahnya. Kerem dalam film ini bukan orang sungguhan, melainkan contoh.

Sumber: Al-Qur'an (Ibrahim 27, Al-Mu'minun 99-100); Bukhari; Muslim; Abu Dawud; Tirmidzi; Musnad Ahmad 18534.

Gambar dan narasi dibuat dengan bantuan AI. Nabi ﷺ dan para malaikat tidak digambarkan.
Wallahu a'lam."""),
"Urduca": ("قبر کی پہلی رات کیا ہوتا ہے؟", """آخری مٹی ڈالی جاتی ہے اور گھر والے لوٹ جاتے ہیں۔ قبر میں رکھا گیا شخص ان کے جاتے ہوئے قدموں کی آواز سنتا ہے۔ یہ خبر ہمیں نبی کریم ﷺ نے دی ہے۔

اس فلم میں قبر کی پہلی رات قرآن اور حدیث کی روشنی میں بیان کی گئی ہے: آنے والے دو فرشتے، تین سوال اور ان کے بعد ایک اور سوال۔ فلم کا کردار کرم کوئی حقیقی شخص نہیں، صرف ایک مثال ہے۔

ماخذ: قرآن کریم (ابراہیم 27، المؤمنون 99-100)؛ صحیح بخاری؛ صحیح مسلم؛ سنن ابی داؤد؛ جامع ترمذی؛ مسند احمد 18534۔

تصاویر اور آواز مصنوعی ذہانت کی مدد سے تیار کی گئی ہیں۔ نبی کریم ﷺ اور فرشتوں کی تصویر نہیں بنائی گئی۔
واللہ اعلم۔"""),
"Bengalce": ("কবরের প্রথম রাতে কী হয়?", """শেষ মাটিটুকু দেওয়া হয়, আপনজনেরা ফিরে যায়। কবরে রাখা মানুষটি তাদের দূরে সরে যাওয়া পায়ের শব্দ শুনতে পায়। এ কথা আমাদের জানিয়েছেন নবীজি ﷺ।

এই ছবিতে কুরআন ও হাদিসের আলোকে কবরের প্রথম রাতের কথা বলা হয়েছে: দুজন ফেরেশতা, তিনটি প্রশ্ন এবং তারপর আরও একটি প্রশ্ন। ছবির কেরেম কোনো বাস্তব মানুষ নন, একটি উদাহরণ।

সূত্র: কুরআন (ইবরাহিম ২৭, আল-মুমিনুন ৯৯-১০০); বুখারি; মুসলিম; আবু দাউদ; তিরমিজি; মুসনাদে আহমাদ ১৮৫৩৪।

ছবি ও কণ্ঠ কৃত্রিম বুদ্ধিমত্তার সাহায্যে তৈরি। নবীজি ﷺ ও ফেরেশতাদের আঁকা হয়নি।
আল্লাহই সবচেয়ে ভালো জানেন।"""),
"Fransızca": ("Que se passe-t-il la première nuit dans la tombe ?", """La dernière pelletée de terre tombe, puis les proches repartent. Celui qui est dans la tombe entend leurs pas s'éloigner. C'est le Prophète ﷺ qui nous l'apprend.

Ce film raconte la première nuit dans la tombe à partir du Coran et des hadiths : les deux anges, les trois questions, puis une question de plus. Kerem n'est pas une personne réelle, c'est un exemple.

Sources : Coran (14:27, 23:99-100) ; Boukhari ; Mouslim ; Abou Daoud ; Tirmidhi ; Mousnad Ahmad 18534.

Les images et la narration ont été réalisées avec l'aide de l'IA. Le Prophète ﷺ et les anges ne sont pas représentés.
Allah sait mieux."""),
"Hintçe": ("क़ब्र की पहली रात क्या होता है?", """आख़िरी मिट्टी डाली जाती है और घर वाले लौट जाते हैं। क़ब्र में रखा गया इंसान उनके दूर जाते क़दमों की आवाज़ सुनता है। यह ख़बर हमें नबी ﷺ ने दी है।

इस फ़िल्म में क़ुरआन और हदीस की रोशनी में क़ब्र की पहली रात बताई गई है: आने वाले दो फ़रिश्ते, तीन सवाल और उनके बाद एक और सवाल। फ़िल्म का करम कोई असली इंसान नहीं, एक मिसाल है।

स्रोत: क़ुरआन (इब्राहीम 27, अल-मोमिनून 99-100); बुख़ारी; मुस्लिम; अबू दाऊद; तिर्मिज़ी; मुसनद अहमद 18534।

तस्वीरें और आवाज़ AI की मदद से तैयार की गई हैं। नबी ﷺ और फ़रिश्तों की तस्वीर नहीं बनाई गई।
अल्लाह बेहतर जानता है।"""),
}

# Shorts: ses ve görüntü filmden; kes = filmin saniyeleri
SHORTS = [
 dict(gun="17 Ocak Pazar 19:30", baslik="Annesine \"Akşam Ararım\" Dedi", kapak="AKŞAM OLMADI", kes=[(29.4, 46.9), (411.7, 424.8)],
      konu="Kerem'in ertelediği üç iş, sonra izleyiciye dönüş. Başta küçük \"Temsilî hikâye\" yazısı.",
      metin="Kerem o sabah annesini, borcunu ve namazını akşama bıraktı. Kerem gerçek biri değil, bir örnek. Ama sabahı çoğumuza tanıdık."),
 dict(gun="18 Ocak Pazartesi 19:30", baslik="Peygamberimiz İki Kabrin Yanında Neden Durdu?", kapak="İKİ KABİR", kes=[(306.5, 351.2)],
      konu="Küçük görülen iki şey ve yaş hurma dalı.",
      metin="Peygamber Efendimiz iki kabrin yanından geçerken ikisinin de azap gördüğünü söyledi. Sebep, insanların küçük gördüğü iki şeydi.\nKaynak: Buhârî, Vudû 55"),
 dict(gun="19 Ocak Salı 19:30", baslik="Kabirde Üç Sorudan Sonra Ne Sorulur?", kapak="BİR SORU DAHA", kes=[(17.9, 22.6), (157.5, 199.4)],
      konu="Üç soru ve ardından gelen \"Bunu nereden biliyorsun?\"",
      metin="Rabbin kim, dinin ne, size gönderilen bu zat kimdir? Ebû Dâvûd'daki rivayette melekler bir şey daha sorar.\nKaynak: Ebû Dâvûd, Sünnet 27; Ahmed bin Hanbel, 18534"),
 dict(gun="20 Ocak Çarşamba 19:30", baslik="Kabre Gelen Güzel Yüzlü Kişi Kim?", kapak="O KİM?", kes=[(255.2, 293.8)],
      konu="Salih amel ve kötü amel, sonunda Efendimiz'in uyarısı.",
      metin="Müminin kabrine güzel yüzlü, güzel kokulu biri gelir. Mümin ona kim olduğunu sorar.\nKaynak: Ahmed bin Hanbel, 18534; Ebû Dâvûd, Sünnet 27"),
]
SON = "\n\nFilmin tamamı kanalda: Kabirde İlk Gece Ne Olur?\n\nGörüntüler ve seslendirme yapay zekâ yardımıyla hazırlandı.\n\n#kabirhayatı #hadis #nuryolu"



def altyazi():
    """Cümle cümle SRT (motorun ürettiği her virgülde bölüyor, "Hz. Osman"ı ayırıyor). Filmde ses 1,84 sn sonra başlar."""
    W = [w for w in json.load(open(f"{F}/ses.json", encoding="utf-8"))["words"] if w["text"].strip()]; C, s = [], []
    for w in W:
        s.append(w)
        if re.search(r'[.?!:]["”]?$', w["text"]) and w["text"] != "Hz.":
            C.append(s); s = []
    assert not s
    L = []
    while C:
        c = C.pop(0); m = " ".join(w["text"] for w in c)
        if len(m) > 84:  # en ortadaki virgülden, yoksa boşluktan böl
            aday = [i for i in range(1, len(c)) if c[i - 1]["text"].endswith(",")] or range(1, len(c)); u = lambda i: len(" ".join(w["text"] for w in c[:i]))
            i = min(aday, key=lambda i: abs(u(i) - len(m) / 2)); C[:0] = [c[:i], c[i:]]; continue
        if len(m) > 42:
            i = min((x.start() for x in re.finditer(" ", m)), key=lambda x: abs(x - len(m) / 2)); m = m[:i] + "\n" + m[i + 1:]
        L.append([c[0]["start"] + 1.84, c[-1]["end"] + 1.84, m])
    for a, b in zip(L, L[1:] + [[441.0]]):
        a[1] = min(max(a[1] + .3, a[0] + 1.0), b[0] - .03); assert a[1] > a[0] + .3, a
    z = lambda t: f"{int(t // 3600):02d}:{int(t // 60) % 60:02d}:{int(t) % 60:02d},{int(t % 1 * 1000):03d}"
    return "\n".join(f"{i}\n{z(a)} --> {z(b)}\n{m}\n" for i, (a, b, m) in enumerate(L, 1))


if __name__ == "__main__":
    import subprocess
    sn = lambda t: int(t.split(":")[0]) * 60 + int(t.split(":")[1])
    S = [s["bas"] for s in json.load(open(f"{F}/plan.json", encoding="utf-8"))["sahneler"]]
    Z = [sn(a) for a, _ in BOLUM]; assert Z[0] == 0 and all(b - a >= 10 for a, b in zip(Z, Z[1:])), "YouTube bölümü en az 10 sn"
    for z in Z: assert min(abs(z - s) for s in S) < 1.1, z  # her bölüm bir sahne başına denk gelir
    assert len(ETIKET) <= 500 and len(ACIKLAMA) < 5000 and all(len(b) <= 100 and len(a) < 5000 for b, a in DIL.values())
    P = f"{D}/paket"; shutil.rmtree(P, ignore_errors=True); os.makedirs(P)
    for i, k in enumerate(("21-yarin-yoktu", "11-daralir-genisler", "07-herkes-gitti"), 1):
        h = f"{P}/Kapak {i}.jpg"; shutil.copy(f"{F}/kapak/{k}.jpg", h); assert os.path.getsize(h) < 2e6
    open(f"{P}/Türkçe Altyazı.srt", "w", encoding="utf-8").write(altyazi())
    yaz = lambda ad, t: open(f"{P}/{ad}", "w", encoding="utf-8").write(t)
    yaz("Türkçe Metinler.txt", f"BAŞLIK\n{BASLIK}\n\nAÇIKLAMA\n{ACIKLAMA}\n\nETİKETLER\n{ETIKET}\n\nSABİT YORUM\n{YORUM}\n")
    yaz("7 Dil Başlık ve Açıklama.txt", "\n\n\n".join(f"=== {d} ===\nBAŞLIK\n{b}\n\nAÇIKLAMA\n{a}" for d, (b, a) in DIL.items()) + "\n")
    shutil.make_archive(f"{D}/Kabirde İlk Gece - Kapaklar ve Altyazı", "zip", P); shutil.rmtree(P)

    css = re.search(r"<style>.*?</style>", open(f"{F}/kalan-isler.html", encoding="utf-8").read(), re.S)[0].replace("</style>", ".uz pre{max-height:none}ol{padding-left:22px}li{margin:6px 0}b{color:#2f5d46}</style>")
    e = html.escape
    kut = lambda ad, t, yon="ltr": f'<section><h2>{e(ad)}</h2><pre dir="{yon}">{e(t)}</pre><button>Kopyala</button></section>'
    H = ['<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kabirde İlk Gece: yayın paketi</title>', css,
         "<h1>Kabirde İlk Gece: yayın paketi</h1><p>Önerilen yayın: <b>14 Ocak Perşembe 20:00</b></p>",
         '<p class="git"><a href="#a">Film metinleri</a><a href="#b">Studio ayarları</a><a href="#c">4 Shorts</a><a href="#d">7 dil</a></p>',
         '<h1 id="a">1. Film metinleri</h1>', kut("Başlık", BASLIK), kut("Açıklama", ACIKLAMA), kut("Etiketler", ETIKET), kut("Sabit yorum (film yayına girince)", YORUM),
         '<h1 id="b">2. Studio ayarları</h1><section><ol><li>Kapak: "Test ve karşılaştır" ile üçü birden. Kapak 1, Kapak 2, Kapak 3 ZIP\'te.</li><li>Kitle: çocuklara özel değil.</li><li>Değiştirilmiş veya yapay içerik: <b>Evet</b>.</li><li>Dil: Türkçe. Kategori: Eğitim.</li>'
         '<li>Altyazı: "Dosya yükle", "Zamanlama ile", Türkçe Altyazı.srt.</li><li>Bitiş ekranı: 7:14 ile 7:21 arası, abone ol düğmesi ve 1. bölüm. Ekranın alt yarısına koy, yazıyı kapatmasın.</li><li>Planla: 14 Ocak 2027, 20:00.</li></ol></section>',
         '<h1 id="c">3. Dört Shorts planı</h1><p>Hepsi filmin kendi sesi ve görüntüsünden kesilir, kredi gitmez. Her birinin "ilgili video"su bu film olur.</p>']
    dk = lambda t: f"{int(t // 60)}:{t % 60:04.1f}".replace(".", ",")
    for i, s in enumerate(SHORTS, 1):
        sure = sum(b - a for a, b in s["kes"]) + 2.5; assert 25 <= sure <= 60 and len(s["baslik"]) <= 50, (s["baslik"], sure)
        H.append(f'<section><h2>{i}. {e(s["baslik"])}</h2><p><b>{s["gun"]}</b>, yaklaşık {sure:.0f} sn<br>Filmden: {" ve ".join(f"{dk(a)}–{dk(b)}" for a, b in s["kes"])}<br>Kapak yazısı: {e(s["kapak"])}<br>{e(s["konu"])}</p>'
                 f'<pre>{e(s["baslik"])}\n\n{e(s["metin"] + SON)}</pre><button>Başlık ve açıklamayı kopyala</button></section>')
        print(i, s["baslik"], round(sure, 1))
    H.append('<h1 id="d">4. Yedi dilde başlık ve açıklama</h1><p>Çevirileri ben yaptım, ana dili konuşan biri kontrol etmedi.</p>')
    for d, (b, a) in DIL.items():
        y = "rtl" if d in ("Arapça", "Urduca") else "ltr"; H += [kut(f"{d} başlık", b, y), kut(f"{d} açıklama", a, y)]
    H.append("""<script>document.querySelectorAll('button').forEach(b=>b.onclick=()=>{const p=b.parentNode.querySelector('pre'),y=b.textContent,t=document.createElement('textarea');t.value=p.textContent;document.body.append(t);t.select();
const o=document.execCommand('copy');t.remove();(o?Promise.resolve():navigator.clipboard.writeText(p.textContent)).then(()=>b.textContent='Kopyalandı',()=>b.textContent='Kopyalanamadı, yazıyı elle seç').then(()=>setTimeout(()=>b.textContent=y,1800))})</script></html>""")
    open(f"{D}/yayin-paketi.html", "w", encoding="utf-8").write("".join(H))
