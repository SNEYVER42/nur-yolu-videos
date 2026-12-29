#!/usr/bin/env python3
"""Sabah Shorts: Studio'ya yüklenecek renkli altyazı (.ytt, YouTube srv3) + dil başına başlık/açıklama.
Altyazı ekranın üstünde durur (gömülü altyazıyla binmesin), anahtar kelimeler sarı.
Kullanım: python3 tanitim/shorts-sabah-diller/uret.py  -> tanitim/shorts-sabah-diller/<ad>/<dil>.ytt + metin.json"""
import json, os, html
D = os.path.dirname(os.path.abspath(__file__)) + "/"

# her Short: satır başlangıçları (sn, ses.json'dan), son satır bitişi, dil başına (başlık, açıklama, satırlar, sarı kelimeler)
V = {"sabah-s01-ayetelkursi": {
 "bas": [0.0, 3.2, 6.48, 9.52, 12.24, 16.64, 22.72, 24.96, 28.24, 29.6, 32.56, 34.96, 37.92], "son": 40.1,
 "dil": {
  "tr": ("Ebû Hüreyre'nin Yakaladığı Hırsız Ona Ne Öğretti?",
         "Ebû Hüreyre zekât hurmalarını bekliyordu. Üç gece üst üste bir hırsız yakaladı. Üçüncü gece hırsız, bırakılmak için ona yatmadan okunacak bir âyet öğretti. Efendimiz duyunca \"Kendisi yalancı, ama sana doğru söylemiş\" buyurdu.",
         ["Bu gece sabaha kadar başında bir bekçi durabilir.", "Ama önce bir hırsızı dinlemen gerek.", "Ebû Hüreyre zekât hurmalarını bekliyordu.",
          "Üç gece üst üste bir hırsız yakaladı.", "Üçüncü gece hırsız dedi ki: Bırak beni, sana bir şey öğreteyim.",
          "Yatağına girince Âyetelkürsî'yi oku. Sabaha kadar Allah'tan bir bekçi başında durur.", "Efendimiz bunu duyunca buyurdu:",
          "Kendisi yalancı, ama sana doğru söylemiş.", "O şeytandı.", "Peki sen bu gece başına kimi bırakacaksın?",
          "Yatmadan Âyetelkürsî'yi oku.", "En doğrusunu Allah celle celâlühû bilir.", "Yoruma Âmin yaz. Çünkü..."],
         ["Âyetelkürsî'yi", "bekçi", "Allah'tan", "Allah", "Efendimiz", "Âmin", "hırsız", "şeytandı."]),
  "en": ("What Did the Thief Teach Abu Hurayrah?",
         "Abu Hurayrah was guarding the zakat dates. Three nights in a row he caught a thief. On the third night the thief, to be set free, taught him a verse to recite before sleep. When the Prophet ﷺ heard it, he said: \"He is a liar, but he told you the truth.\"",
         ["Tonight, a guardian can stand by you until morning.", "But first, you need to listen to a thief.", "Abu Hurayrah was guarding the zakat dates.",
          "Three nights in a row, he caught a thief.", "On the third night the thief said: Let me go, and I will teach you something.",
          "When you go to bed, recite Ayat al-Kursi. A guardian from Allah will stay with you until morning.", "When the Prophet ﷺ heard this, he said:",
          "He is a liar, but he told you the truth.", "That was Satan.", "So who will you leave by your side tonight?",
          "Recite Ayat al-Kursi before you sleep.", "And Allah knows best.", "Write Ameen in the comments. Because..."],
         ["Ayat", "al-Kursi", "al-Kursi.", "guardian", "Allah", "Allah.", "Prophet", "Ameen", "thief", "thief.", "Satan."]),
  "ar": ("ماذا علّم اللصُّ أبا هريرة؟",
         "كان أبو هريرة يحرس تمر الزكاة، فأمسك لصًّا ثلاث ليالٍ متتالية. وفي الليلة الثالثة علّمه اللص آية يقرؤها قبل النوم ليطلقه. فلما سمع النبي ﷺ قال: «صدقك وهو كذوب».",
         ["الليلة يمكن أن يبقى عندك حارس حتى الصباح.", "لكن عليك أولًا أن تستمع إلى لص.", "كان أبو هريرة يحرس تمر الزكاة.",
          "ثلاث ليالٍ متتالية أمسك لصًّا.", "وفي الليلة الثالثة قال اللص: دعني أعلّمك شيئًا.",
          "إذا أويت إلى فراشك فاقرأ آية الكرسي، لن يزال عليك من الله حافظ حتى تصبح.", "فلما سمع النبي ﷺ ذلك قال:",
          "صدقك وهو كذوب.", "ذاك شيطان.", "فمن ستترك عندك هذه الليلة؟",
          "اقرأ آية الكرسي قبل أن تنام.", "والله أعلم.", "اكتب آمين في التعليقات. لأن..."],
         ["آية", "الكرسي،", "الكرسي", "حارس", "حافظ", "الله", "النبي", "آمين", "لص.", "اللص:", "شيطان."]),
  "id": ("Apa yang Diajarkan Pencuri kepada Abu Hurairah?",
         "Abu Hurairah menjaga kurma zakat. Tiga malam berturut-turut ia menangkap seorang pencuri. Pada malam ketiga, agar dilepaskan, pencuri itu mengajarinya ayat untuk dibaca sebelum tidur. Ketika Nabi ﷺ mendengarnya, beliau bersabda: \"Dia pendusta, tetapi kali ini ia berkata benar kepadamu.\"",
         ["Malam ini seorang penjaga bisa menemanimu sampai pagi.", "Tapi dengarkan dulu seorang pencuri.", "Abu Hurairah menjaga kurma zakat.",
          "Tiga malam berturut-turut ia menangkap seorang pencuri.", "Pada malam ketiga pencuri itu berkata: Lepaskan aku, akan kuajari sesuatu.",
          "Saat hendak tidur, bacalah Ayat Kursi. Penjaga dari Allah akan bersamamu sampai pagi.", "Ketika Nabi ﷺ mendengarnya, beliau bersabda:",
          "Dia pendusta, tetapi ia berkata benar kepadamu.", "Itu adalah setan.", "Lalu siapa yang akan kau biarkan menjagamu malam ini?",
          "Bacalah Ayat Kursi sebelum tidur.", "Dan Allah lebih mengetahui.", "Tulis Amin di kolom komentar. Karena..."],
         ["Ayat", "Kursi.", "Kursi", "Penjaga", "penjaga", "Allah", "Nabi", "Amin", "pencuri.", "pencuri", "setan."]),
  "ur": ("چور نے ابو ہریرہؓ کو کیا سکھایا؟",
         "حضرت ابو ہریرہؓ زکوٰۃ کی کھجوروں کی حفاظت کر رہے تھے۔ تین راتیں لگاتار انہوں نے ایک چور پکڑا۔ تیسری رات چور نے چھوٹنے کے لیے سونے سے پہلے پڑھنے کی ایک آیت سکھائی۔ نبی کریم ﷺ نے سنا تو فرمایا: وہ جھوٹا ہے مگر تم سے سچ کہہ گیا۔",
         ["آج رات صبح تک ایک نگہبان تمہارے پاس رہ سکتا ہے۔", "لیکن پہلے ایک چور کی بات سنو۔", "حضرت ابو ہریرہؓ زکوٰۃ کی کھجوروں کی حفاظت کر رہے تھے۔",
          "تین راتیں لگاتار انہوں نے ایک چور پکڑا۔", "تیسری رات چور نے کہا: مجھے چھوڑ دو، میں تمہیں کچھ سکھاتا ہوں۔",
          "بستر پر جاؤ تو آیت الکرسی پڑھو، صبح تک اللہ کی طرف سے ایک نگہبان تمہارے پاس رہے گا۔", "نبی کریم ﷺ نے یہ سنا تو فرمایا:",
          "وہ جھوٹا ہے مگر تم سے سچ کہہ گیا۔", "وہ شیطان تھا۔", "تو آج رات تم اپنے پاس کس کو چھوڑو گے؟",
          "سونے سے پہلے آیت الکرسی پڑھو۔", "اور اللہ بہتر جانتا ہے۔", "کمنٹ میں آمین لکھو۔ کیونکہ..."],
         ["آیت", "الکرسی", "نگہبان", "اللہ", "نبی", "آمین", "چور", "شیطان"]),
  "bn": ("চোর আবু হুরায়রাকে কী শিখিয়েছিল?",
         "আবু হুরায়রা যাকাতের খেজুর পাহারা দিচ্ছিলেন। পরপর তিন রাত তিনি এক চোরকে ধরলেন। তৃতীয় রাতে ছাড়া পাওয়ার জন্য চোরটি তাঁকে ঘুমানোর আগে পড়ার একটি আয়াত শেখাল। নবীজি ﷺ শুনে বললেন: “সে মিথ্যাবাদী, কিন্তু তোমাকে সত্য বলেছে।”",
         ["আজ রাতে সকাল পর্যন্ত একজন পাহারাদার তোমার পাশে থাকতে পারে।", "কিন্তু আগে একজন চোরের কথা শোনো।", "আবু হুরায়রা যাকাতের খেজুর পাহারা দিচ্ছিলেন।",
          "পরপর তিন রাত তিনি এক চোরকে ধরলেন।", "তৃতীয় রাতে চোর বলল: আমাকে ছেড়ে দাও, তোমাকে একটা জিনিস শেখাই।",
          "বিছানায় গেলে আয়াতুল কুরসি পড়ো। সকাল পর্যন্ত আল্লাহর পক্ষ থেকে একজন পাহারাদার থাকবে।", "নবীজি ﷺ এ কথা শুনে বললেন:",
          "সে মিথ্যাবাদী, কিন্তু তোমাকে সত্য বলেছে।", "সে ছিল শয়তান।", "তাহলে আজ রাতে তুমি পাশে কাকে রাখবে?",
          "ঘুমানোর আগে আয়াতুল কুরসি পড়ো।", "আর আল্লাহই ভালো জানেন।", "কমেন্টে আমিন লেখো। কারণ..."],
         ["আয়াতুল", "কুরসি", "কুরসি।", "পাহারাদার", "আল্লাহর", "আল্লাহই", "নবীজি", "আমিন", "চোর", "চোরের", "শয়তান।"]),
  "fr": ("Qu'a enseigné le voleur à Abou Hourayra ?",
         "Abou Hourayra gardait les dattes de la zakat. Trois nuits de suite, il attrapa un voleur. La troisième nuit, pour être relâché, le voleur lui apprit un verset à réciter avant de dormir. En l'apprenant, le Prophète ﷺ dit : « Il est menteur, mais il t'a dit la vérité. »",
         ["Cette nuit, un gardien peut veiller sur toi jusqu'au matin.", "Mais d'abord, écoute un voleur.", "Abou Hourayra gardait les dattes de la zakat.",
          "Trois nuits de suite, il attrapa un voleur.", "La troisième nuit, le voleur dit : Laisse-moi partir, je vais t'apprendre quelque chose.",
          "Quand tu te couches, récite Ayat al-Kursi. Un gardien d'Allah veillera sur toi jusqu'au matin.", "En l'apprenant, le Prophète ﷺ dit :",
          "Il est menteur, mais il t'a dit la vérité.", "C'était Satan.", "Alors, qui laisseras-tu veiller sur toi cette nuit ?",
          "Récite Ayat al-Kursi avant de dormir.", "Et Allah sait mieux.", "Écris Amine en commentaire. Parce que..."],
         ["Ayat", "al-Kursi.", "al-Kursi", "gardien", "d'Allah", "Allah", "Prophète", "Amine", "voleur.", "voleur", "Satan."]),
  "hi": ("चोर ने अबू हुरैरा को क्या सिखाया?",
         "अबू हुरैरा ज़कात की खजूरों की रखवाली कर रहे थे। लगातार तीन रातें उन्होंने एक चोर को पकड़ा। तीसरी रात छूटने के लिए चोर ने उन्हें सोने से पहले पढ़ने की एक आयत सिखाई। नबी ﷺ ने सुना तो फ़रमाया: “वह झूठा है, मगर तुमसे सच कह गया।”",
         ["आज रात सुबह तक एक निगहबान तुम्हारे पास रह सकता है।", "लेकिन पहले एक चोर की बात सुनो।", "अबू हुरैरा ज़कात की खजूरों की रखवाली कर रहे थे।",
          "लगातार तीन रातें उन्होंने एक चोर को पकड़ा।", "तीसरी रात चोर ने कहा: मुझे छोड़ दो, मैं तुम्हें कुछ सिखाता हूँ।",
          "बिस्तर पर जाओ तो आयतुल कुर्सी पढ़ो। सुबह तक अल्लाह की ओर से एक निगहबान तुम्हारे पास रहेगा।", "नबी ﷺ ने यह सुना तो फ़रमाया:",
          "वह झूठा है, मगर तुमसे सच कह गया।", "वह शैतान था।", "तो आज रात तुम अपने पास किसे छोड़ोगे?",
          "सोने से पहले आयतुल कुर्सी पढ़ो।", "और अल्लाह बेहतर जानता है।", "कमेंट में आमीन लिखो। क्योंकि..."],
         ["आयतुल", "कुर्सी", "निगहबान", "अल्लाह", "नबी", "आमीन", "चोर", "शैतान"]),
 }}}

AD = {"tr": "Türkçe", "en": "İngilizce", "ar": "Arapça", "id": "Endonezce", "ur": "Urduca", "bn": "Bengalce", "fr": "Fransızca", "hi": "Hintçe"}


def ytt(bas, son, satirlar, sari):
    """srv3: wp1 ekranın üstü (gömülü altyazı altta), pen 1 beyaz, pen 2 sarı, yarı saydam siyah zemin"""
    sari = set(sari)
    out = ['<?xml version="1.0" encoding="utf-8"?><timedtext format="3"><head>',
           '<pen id="1" b="1" fc="#FFFFFF" fo="254" bc="#000000" bo="150" et="3" ec="#000000"/>',
           '<pen id="2" b="1" fc="#FFD400" fo="254" bc="#000000" bo="150" et="3" ec="#000000"/>',
           '<wp id="1" ap="1" ah="50" av="12"/></head><body>']
    for i, s in enumerate(satirlar):
        t0 = bas[i]; t1 = bas[i + 1] if i + 1 < len(bas) else son
        par = "".join(f'<s p="{2 if w in sari else 1}">{html.escape(w)} </s>' for w in s.split())
        out.append(f'<p t="{int(t0 * 1000)}" d="{int((t1 - t0) * 1000) - 40}" wp="1">{par}</p>')
    out.append("</body></timedtext>")
    return "\n".join(out)


for ad, v in V.items():
    kl = D + ad + "/"; os.makedirs(kl, exist_ok=True); meta = {}
    for k, (bas_, ack, sat, sari) in v["dil"].items():
        assert len(sat) == len(v["bas"]), (ad, k, len(sat))
        open(f"{kl}{k}.ytt", "w", encoding="utf-8").write(ytt(v["bas"], v["son"], sat, sari))
        meta[AD[k]] = {"baslik": bas_, "aciklama": ack}
    json.dump(meta, open(kl + "metin.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(ad, len(v["dil"]), "dil")
