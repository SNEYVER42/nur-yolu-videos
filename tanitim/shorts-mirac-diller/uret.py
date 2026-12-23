import re
#!/usr/bin/env python3
"""Miraç Shorts'ları için Studio verisi: tanitim/studio-mirac-shorts.json. Altyazı, mirac-diller/<dil>.txt satırlarından kesim zamanlarıyla çıkar.
Yeni Short için META'ya 7 dilde (başlık, metin) ekle."""
import json, os, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/"
sys.path[:0] = [K + "paylasim", K + "tanitim/mirac-diller"]
from shorts_mirac import V, BAG; from shorts_b1 import ORTAK
D = K + "tanitim/mirac-diller/"
oku = lambda d: open(f"{D}{d}.txt", encoding="utf-8").read().strip().split("\n")
W = json.load(open(K + "yatay/ozel-mirac/ses.json", encoding="utf-8"))["words"]
# dil: (dosya, "Miraç özel videosu (2 Ocak 20.00)", "Kaynak", yapay zekâ notu, etiketler)
DIL = {
 "İngilizce": ("en", "Full Mi'raj special (2 January, 8 pm Türkiye)", "Sources", "Images and voice were made with the help of AI.", "#NurYolu #Islam #Miraj #shorts"),
 "Arapça": ("ar", "الحلقة الخاصة بالمعراج (2 يناير، 8 مساءً بتوقيت تركيا)", "المصادر", "أُنتجت الصور والصوت بمساعدة الذكاء الاصطناعي.", "#NurYolu #الإسراء_والمعراج #السيرة_النبوية #shorts"),
 "Endonezce": ("id", "Edisi khusus Mikraj (2 Januari, pukul 20.00 waktu Turki)", "Sumber", "Gambar dan suara dibuat dengan bantuan AI.", "#NurYolu #Islam #IsraMikraj #shorts"),
 "Urduca": ("ur", "معراج کی خصوصی قسط (2 جنوری، ترکی کے وقت رات 8 بجے)", "ماخذ", "تصاویر اور آواز مصنوعی ذہانت کی مدد سے تیار کی گئیں۔", "#NurYolu #معراج #سیرت #shorts"),
 "Bengalce": ("bn", "মিরাজের বিশেষ পর্ব (২ জানুয়ারি, তুরস্ক সময় রাত ৮টা)", "সূত্র", "ছবি ও কণ্ঠ কৃত্রিম বুদ্ধিমত্তার সাহায্যে তৈরি।", "#NurYolu #Islam #Miraj #shorts"),
 "Fransızca": ("fr", "L'épisode spécial Mi'râj (2 janvier, 20 h, heure de Turquie)", "Sources", "Images et voix réalisées à l'aide de l'IA.", "#NurYolu #Islam #Miraj #shorts"),
 "Hintçe": ("hi", "मेराज का विशेष एपिसोड (2 जनवरी, तुर्की समय रात 8 बजे)", "स्रोत", "तस्वीरें और आवाज़ AI की मदद से बनाई गई हैं।", "#NurYolu #Islam #Miraj #shorts"),
}
META = {"s17-sabah": {
 "İngilizce": ("What Happened in Makkah the Morning After Mi'raj?", "That morning, news spread beside the Kaaba: the Prophet ﷺ had said he was taken from Makkah to Jerusalem in a single night.\n\nSome clapped in mockery, some put their hands on their heads in amazement. Then came a hard question: “If you really went, describe it to us.”", "Qur'an 17:1; Sahih Muslim, Iman 278"),
 "Arapça": ("ماذا حدث في مكة صباح ليلة المعراج؟", "في ذلك الصباح انتشر خبر عند الكعبة: أخبر النبي ﷺ أنه أُسري به من مكة إلى بيت المقدس في ليلة واحدة.\n\nفمنهم من صفّق ساخرًا، ومنهم من وضع يديه على رأسه متعجبًا. ثم جاء السؤال الصعب: إن كنت قد ذهبت حقًّا فصفه لنا.", "الإسراء 1؛ صحيح مسلم، الإيمان 278"),
 "Endonezce": ("Apa yang Terjadi di Makkah pada Pagi Setelah Mikraj?", "Pagi itu sebuah kabar menyebar di dekat Ka'bah: Nabi ﷺ mengatakan bahwa beliau diperjalankan dari Makkah ke Yerusalem dalam satu malam.\n\nAda yang bertepuk tangan mengejek, ada yang memegang kepala karena heran. Lalu datang pertanyaan sulit: “Kalau engkau benar-benar pergi, gambarkan tempat itu kepada kami.”", "Al-Isra 1; Sahih Muslim, Iman 278"),
 "Urduca": ("شبِ معراج کی صبح مکہ میں کیا ہوا؟", "اس صبح کعبہ کے پاس ایک خبر پھیل گئی: نبی کریم ﷺ نے بتایا کہ آپ کو ایک ہی رات میں مکہ سے بیت المقدس لے جایا گیا۔\n\nکسی نے مذاق اڑاتے ہوئے تالی بجائی، کسی نے حیرت سے سر پر ہاتھ رکھ لیے۔ پھر ایک مشکل سوال آیا: اگر آپ واقعی گئے تھے تو ہمیں اس جگہ کا حال بتائیں۔", "الاسراء 1؛ صحیح مسلم، ایمان 278"),
 "Bengalce": ("মিরাজের পরের সকালে মক্কায় কী ঘটেছিল?", "সেই সকালে কাবার পাশে একটি খবর ছড়িয়ে পড়ল: নবীজি ﷺ বলেছিলেন, তাঁকে এক রাতেই মক্কা থেকে জেরুজালেমে নেওয়া হয়েছে।\n\nকেউ উপহাস করে হাততালি দিল, কেউ বিস্ময়ে মাথায় হাত দিল। তারপর এল কঠিন প্রশ্ন: “সত্যিই যদি গিয়ে থাকেন, তবে আমাদের সেই জায়গার বর্ণনা দিন।”", "সূরা ইসরা ১; সহিহ মুসলিম, ঈমান ২৭৮"),
 "Fransızca": ("Que s'est-il passé à La Mecque au matin du Mi'râj ?", "Ce matin-là, une nouvelle se répandit près de la Kaaba : le Prophète ﷺ avait dit avoir été emmené de La Mecque à Jérusalem en une seule nuit.\n\nCertains applaudirent par moquerie, d'autres portèrent les mains à leur tête. Puis vint une question difficile : « Si tu y es vraiment allé, décris-nous ce lieu. »", "Coran 17:1 ; Sahih Muslim, Iman 278"),
 "Hintçe": ("मेराज की रात के बाद की सुबह मक्का में क्या हुआ?", "उस सुबह काबा के पास एक ख़बर फैल गई: नबी ﷺ ने बताया कि उन्हें एक ही रात में मक्का से यरूशलम ले जाया गया।\n\nकिसी ने मज़ाक़ में ताली बजाई, किसी ने हैरत से सिर पर हाथ रख लिए। फिर एक मुश्किल सवाल आया: “अगर आप सच में गए थे, तो हमें उस जगह का हाल बताइए।”", "क़ुरआन 17:1; सहीह मुस्लिम, ईमान 278"),
},
"s18-namaz": {
 "İngilizce": ("How Did 50 Daily Prayers Become 5?", "On the night of Mi'raj, fifty prayers a day were commanded. On the way back, Moses said: “Your community will not be able to bear it.”\n\nIn the end five remained, with the reward of fifty: “They are five, and they are fifty.”", "Sahih al-Bukhari, Salah 1; Sahih Muslim, Iman 259, 263"),
 "Arapça": ("كيف صارت الصلوات الخمسون خمسًا؟", "في ليلة المعراج فُرضت خمسون صلاة في اليوم. وفي طريق العودة قال موسى عليه السلام: إن أمتك لا تطيق ذلك.\n\nثم بقيت خمس صلوات بأجر خمسين: هي خمس وهي خمسون.", "صحيح البخاري، الصلاة 1؛ صحيح مسلم، الإيمان 259 و263"),
 "Endonezce": ("Bagaimana 50 Salat Menjadi 5 Waktu?", "Pada malam Mikraj, diperintahkan lima puluh salat sehari. Dalam perjalanan kembali, Nabi Musa berkata: “Umatmu tidak akan sanggup.”\n\nAkhirnya tersisa lima waktu dengan pahala lima puluh: “Lima, dan itu lima puluh.”", "Sahih al-Bukhari, Salat 1; Sahih Muslim, Iman 259, 263"),
 "Urduca": ("پچاس نمازیں پانچ کیسے ہوئیں؟", "شبِ معراج دن میں پچاس نمازوں کا حکم ہوا۔ واپسی پر حضرت موسیٰؑ نے کہا: آپ کی امت اس کی طاقت نہیں رکھے گی۔\n\nآخرکار پانچ نمازیں رہ گئیں اور ثواب پچاس کا: یہ پانچ ہیں اور یہ پچاس ہیں۔", "صحیح بخاری، نماز 1؛ صحیح مسلم، ایمان 259، 263"),
 "Bengalce": ("পঞ্চাশ ওয়াক্ত নামাজ কীভাবে পাঁচ হলো?", "মিরাজের রাতে দিনে পঞ্চাশ ওয়াক্ত নামাজের আদেশ হলো। ফেরার পথে হযরত মূসা বললেন: “আপনার উম্মত এটা পারবে না।”\n\nশেষে পাঁচ ওয়াক্ত রইল, সওয়াব পঞ্চাশের: “এগুলো পাঁচ, আর এগুলোই পঞ্চাশ।”", "সহিহ বুখারি, সালাত ১; সহিহ মুসলিম, ঈমান ২৫৯, ২৬৩"),
 "Fransızca": ("Comment 50 prières sont-elles devenues 5 ?", "La nuit du Mi'râj, cinquante prières par jour furent prescrites. Au retour, Moïse dit : « Ta communauté ne pourra pas le supporter. »\n\nFinalement il en resta cinq, avec la récompense de cinquante : « Elles sont cinq, et elles sont cinquante. »", "Sahih al-Bukhari, Salat 1 ; Sahih Muslim, Iman 259, 263"),
 "Hintçe": ("पचास नमाज़ें पाँच कैसे हुईं?", "मेराज की रात दिन में पचास नमाज़ों का हुक्म हुआ। वापसी में हज़रत मूसा ने कहा: “आपकी उम्मत यह नहीं कर पाएगी।”\n\nआख़िर में पाँच नमाज़ें रह गईं, सवाब पचास का: “ये पाँच हैं और ये पचास हैं।”", "सहीह बुख़ारी, सलात 1; सहीह मुस्लिम, ईमान 259, 263"),
},
"s19-kapilar": {
 "İngilizce": ("Who Was in the Seven Heavens on the Night of Mi'raj?", "At the first gate of heaven a voice asked: “Who is it?” The same question was asked at every gate, and behind every gate was a prophet.\n\nFrom Adam to Abraham: who welcomed the Prophet ﷺ in which heaven?", "Sahih Muslim, Iman 259"),
 "Arapça": ("من كان في السماوات السبع ليلة المعراج؟", "عند باب السماء الأولى سأل صوت: من هذا؟ وتكرر السؤال نفسه عند كل باب، وخلف كل باب نبي.\n\nمن آدم إلى إبراهيم عليهم السلام: من رحّب بالنبي ﷺ في كل سماء؟", "صحيح مسلم، الإيمان 259"),
 "Endonezce": ("Siapa Saja di Tujuh Langit pada Malam Mikraj?", "Di pintu langit pertama terdengar suara: “Siapa itu?” Pertanyaan yang sama diajukan di setiap pintu, dan di balik setiap pintu ada seorang nabi.\n\nDari Nabi Adam hingga Nabi Ibrahim: siapa yang menyambut Nabi ﷺ di setiap langit?", "Sahih Muslim, Iman 259"),
 "Urduca": ("شبِ معراج سات آسمانوں میں کون کون تھے؟", "پہلے آسمان کے دروازے پر آواز آئی: کون ہے؟ ہر دروازے پر یہی سوال ہوا اور ہر دروازے کے پیچھے ایک نبی تھے۔\n\nحضرت آدمؑ سے حضرت ابراہیمؑ تک: کس آسمان پر کس نے نبی کریم ﷺ کا استقبال کیا؟", "صحیح مسلم، ایمان 259"),
 "Bengalce": ("মিরাজের রাতে সাত আসমানে কারা ছিলেন?", "প্রথম আসমানের দরজায় একটি কণ্ঠ জিজ্ঞেস করল: “কে?” প্রতিটি দরজায় একই প্রশ্ন, আর প্রতিটি দরজার ওপারে ছিলেন একজন নবী।\n\nহযরত আদম থেকে হযরত ইবরাহীম: কোন আসমানে কে নবীজি ﷺ-কে স্বাগত জানিয়েছিলেন?", "সহিহ মুসলিম, ঈমান ২৫৯"),
 "Fransızca": ("Qui était dans les sept cieux la nuit du Mi'râj ?", "À la première porte du ciel, une voix demanda : « Qui est là ? » La même question fut posée à chaque porte, et derrière chacune se trouvait un prophète.\n\nD'Adam à Abraham : qui accueillit le Prophète ﷺ dans chaque ciel ?", "Sahih Muslim, Iman 259"),
 "Hintçe": ("मेराज की रात सात आसमानों में कौन-कौन थे?", "पहले आसमान के दरवाज़े पर एक आवाज़ ने पूछा: “कौन है?” हर दरवाज़े पर यही सवाल हुआ और हर दरवाज़े के पीछे एक नबी थे।\n\nहज़रत आदम से हज़रत इब्राहीम तक: किस आसमान पर किसने नबी ﷺ का स्वागत किया?", "सहीह मुस्लिम, ईमान 259"),
},
"s20-mescid": {
 "İngilizce": ("How Did the Prophet ﷺ Describe Jerusalem to Quraysh?", "Quraysh asked the Prophet ﷺ for details of the mosque he had entered at night. Some of them had seen it themselves.\n\nHe said he had never felt such distress. Then Allah showed him Bayt al-Maqdis, and he described it while looking at it.", "Sahih Muslim, Iman 278"),
 "Arapça": ("كيف وصف النبي ﷺ بيت المقدس لقريش؟", "سألت قريش النبي ﷺ عن تفاصيل المسجد الذي دخله ليلًا، وكان فيهم من رآه.\n\nذكر أنه كُرب كربًا لم يُكرب مثله قط، ثم أراه الله بيت المقدس فأخذ يصفه لهم وهو ينظر إليه.", "صحيح مسلم، الإيمان 278"),
 "Endonezce": ("Bagaimana Nabi ﷺ Menggambarkan Yerusalem kepada Quraisy?", "Quraisy menanyakan rincian masjid yang dimasuki Nabi ﷺ pada malam hari. Di antara mereka ada yang pernah melihatnya.\n\nBeliau berkata belum pernah merasa sesusah itu. Lalu Allah memperlihatkan Baitul Maqdis, dan beliau menggambarkannya sambil melihatnya.", "Sahih Muslim, Iman 278"),
 "Urduca": ("نبی کریم ﷺ نے قریش کو بیت المقدس کا حال کیسے بتایا؟", "قریش نے نبی کریم ﷺ سے اس مسجد کی تفصیل پوچھی جس میں آپ رات کو داخل ہوئے تھے۔ ان میں اسے دیکھنے والے بھی تھے۔\n\nآپ ﷺ نے فرمایا کہ ایسی پریشانی پہلے کبھی نہ ہوئی تھی۔ پھر اللہ نے بیت المقدس دکھا دیا اور آپ دیکھ کر بتاتے گئے۔", "صحیح مسلم، ایمان 278"),
 "Bengalce": ("নবীজি ﷺ কুরাইশকে জেরুজালেমের বর্ণনা কীভাবে দিয়েছিলেন?", "কুরাইশরা নবীজি ﷺ-কে রাতে প্রবেশ করা মসজিদের খুঁটিনাটি জিজ্ঞেস করল। তাদের মধ্যে কেউ কেউ সেটি দেখেছিল।\n\nতিনি বলেছেন, এমন কষ্ট আগে কখনো পাননি। তারপর আল্লাহ তাঁকে বাইতুল মাকদিস দেখালেন, আর তিনি দেখে দেখে বর্ণনা দিলেন।", "সহিহ মুসলিম, ঈমান ২৭৮"),
 "Fransızca": ("Comment le Prophète ﷺ décrivit-il Jérusalem à Quraych ?", "Quraych demanda au Prophète ﷺ les détails de la mosquée où il était entré de nuit. Certains d'entre eux l'avaient vue.\n\nIl dit n'avoir jamais ressenti une telle angoisse. Puis Allah lui montra Bayt al-Maqdis, et il la décrivit en la regardant.", "Sahih Muslim, Iman 278"),
 "Hintçe": ("नबी ﷺ ने क़ुरैश को यरूशलम का हाल कैसे बताया?", "क़ुरैश ने नबी ﷺ से उस मस्जिद की बारीकियाँ पूछीं जिसमें वे रात को दाख़िल हुए थे। उनमें कुछ लोग उसे देख चुके थे।\n\nउन्होंने बताया कि ऐसी परेशानी पहले कभी नहीं हुई थी। फिर अल्लाह ने उन्हें बैतुल मक़्दिस दिखाया और वे देखकर बताते गए।", "सहीह मुस्लिम, ईमान 278"),
},
"s21-siddik": {
 "İngilizce": ("What Did Abu Bakr Say When He Heard About Mi'raj?", "Some people ran to Abu Bakr: “Your friend says he went to Jerusalem and back in a single night.”\n\nHis answer went down in history: “If he said it, it is true.” That is why he was called as-Siddiq, the one who affirms the truth without hesitation.", "Ibn Hisham, as-Sirah; al-Hakim, al-Mustadrak 4407"),
 "Arapça": ("ماذا قال أبو بكر حين سمع خبر المعراج؟", "أسرع بعضهم إلى أبي بكر: إن صاحبك يقول إنه ذهب إلى بيت المقدس وعاد في ليلة واحدة.\n\nفكان جوابه الذي خلّده التاريخ: إن كان قاله فقد صدق. ولهذا سُمّي الصدّيق، أي الذي يصدّق بلا تردد.", "ابن هشام، السيرة؛ الحاكم، المستدرك 4407"),
 "Endonezce": ("Apa Kata Abu Bakar Saat Mendengar Kabar Mikraj?", "Beberapa orang berlari menemui Abu Bakar: “Sahabatmu berkata bahwa ia pergi ke Yerusalem dan kembali dalam satu malam.”\n\nJawabannya tercatat dalam sejarah: “Jika ia yang mengatakannya, itu benar.” Karena itu ia dijuluki Ash-Shiddiq, yang membenarkan tanpa ragu.", "Ibnu Hisyam, as-Sirah; al-Hakim, al-Mustadrak 4407"),
 "Urduca": ("معراج کی خبر سن کر حضرت ابو بکرؓ نے کیا کہا؟", "کچھ لوگ دوڑ کر حضرت ابو بکرؓ کے پاس گئے: آپ کے ساتھی کہتے ہیں کہ وہ ایک رات میں بیت المقدس جا کر واپس آ گئے۔\n\nان کا جواب تاریخ بن گیا: اگر انہوں نے کہا ہے تو سچ ہے۔ اسی لیے انہیں الصدیق کہا گیا، یعنی بلا جھجک تصدیق کرنے والے۔", "ابن ہشام، السیرۃ؛ الحاکم، المستدرک 4407"),
 "Bengalce": ("মিরাজের খবর শুনে হযরত আবু বকর কী বলেছিলেন?", "কিছু লোক দৌড়ে হযরত আবু বকরের কাছে গেল: “আপনার বন্ধু বলছেন, তিনি এক রাতে জেরুজালেমে গিয়ে ফিরে এসেছেন।”\n\nতাঁর উত্তর ইতিহাস হয়ে আছে: “তিনি যদি বলে থাকেন, তবে তা সত্য।” তাই তাঁকে আস-সিদ্দিক বলা হয়, যিনি নিঃসংকোচে সত্য বলে মানেন।", "ইবনে হিশাম, আস-সিরাহ; আল-হাকিম, আল-মুস্তাদরাক ৪৪০৭"),
 "Fransızca": ("Que dit Abou Bakr en apprenant le Mi'râj ?", "Certains coururent chez Abou Bakr : « Ton ami dit être allé à Jérusalem et revenu en une seule nuit. »\n\nSa réponse est entrée dans l'histoire : « S'il l'a dit, c'est vrai. » C'est pourquoi on l'appela as-Siddiq, celui qui confirme sans hésiter.", "Ibn Hicham, as-Sira ; al-Hakim, al-Mustadrak 4407"),
 "Hintçe": ("मेराज की ख़बर सुनकर हज़रत अबू बक्र ने क्या कहा?", "कुछ लोग दौड़कर हज़रत अबू बक्र के पास गए: “आपके साथी कहते हैं कि वे एक रात में यरूशलम जाकर लौट आए।”\n\nउनका जवाब इतिहास बन गया: “अगर उन्होंने कहा है, तो सच है।” इसी लिए उन्हें अस-सिद्दीक़ कहा गया, यानी बिना झिझक तस्दीक़ करने वाले।", "इब्ने हिशाम, अस-सीरत; अल-हाकिम, अल-मुस्तदरक 4407"),
}}


def zaman(t):
    m = round(t * 1000); return f"00:{m // 60000:02d}:{m // 1000 % 60:02d},{m % 1000:03d}"


def srt(ad, dil):
    """kesimlerin içinde kalan satırlar, Short'un kendi zamanına kaydırılmış"""
    k = json.load(open(f"{K}shorts/{ad}/kesim.json", encoding="utf-8")); t0, ks = k.get("bas", 0), []
    for a, b in k["kesimler"]:
        a0 = max(a - .04, 0); ks.append((a, b, t0 - a0)); t0 += b + .04 - a0 + k["ara"] - .08
    out, i = [], 0
    for tr, s in zip(oku("tr"), oku(dil)):
        n = len(tr.split()); a, b = W[i]["start"], W[i + n - 1]["end"]; i += n
        ic = [q for q in ks if q[0] - .02 <= a and b <= q[1] + .02]
        if not ic and any(x < b and a < y for x, y, _ in ks):
            # kesim satırın ilk cümlesinden sonra: her dilde yalnız ilk cümle kalır
            ilk = lambda m: re.split(r"(?<!Hz\.)(?<=[.।۔])\s", m)[0]
            b = W[i - n + len(ilk(tr).split()) - 1]["end"]; s = ilk(s)
            s = s.split("، ")[0] + "." if dil == "ar" else s  # Arapçada cümleler virgülle bağlı
            ic = [q for q in ks if q[0] - .02 <= a and b <= q[1] + .02]
            assert ic, ("satır kesimle bölünüyor", tr)
        if ic: out.append([a + ic[0][2], b + ic[0][2], s])
    for x, y in zip(out, out[1:]): x[1] = min(x[1] + .3, y[0])
    return "\n".join(f"{n}\n{zaman(a)} --> {zaman(b)}\n{s}\n" for n, (a, b, s) in enumerate(out, 1))


if __name__ == "__main__":
    out = {}
    for ad, gun, baslik, metin, kaynak, et, yet, yorum in V:
        if ad not in META: continue
        assert len(META[ad]) == 7
        out[ad] = {"gun": gun, "baslik": baslik, "aciklama": f"{metin}\n\n{BAG}\nKaynak: {kaynak}\n{ORTAK}\n\n{et} #shorts", "etiket": yet, "yorum": yorum, "srt": srt(ad, "tr"),
                   "dil": {d: {"baslik": META[ad][d][0], "aciklama": f"{META[ad][d][1]}\n\n{bag if ad == "s17-sabah" else bag.split(" (")[0]}: https://youtu.be/jhh_Avp8kzw\n{kay}: {META[ad][d][2]}\n{ai}\n\n{tag}", "srt": srt(ad, f)} for d, (f, bag, kay, ai, tag) in DIL.items()}}
        assert all(len(x["baslik"]) <= 100 for x in out[ad]["dil"].values())
    json.dump(out, open(K + "tanitim/studio-mirac-shorts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print({a: (len(v["dil"]), v["srt"][-160:]) for a, v in out.items()})
