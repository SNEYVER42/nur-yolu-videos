#!/usr/bin/env python3
"""Miraç özel dil paketi: <dil>.txt (92 satır) + Türkçe SRT zamanları → paket/<dil>/ + zip."""
import os, re, shutil
D = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(os.path.dirname(D))
# her satırın kapsadığı son Türkçe altyazı numarası
SON = [1,3,5,6,8,11,13,15,17,18,20,22,24,25,28,30,32,34,36,37,39,41,44,46,48,51,54,57,59,62,63,67,69,71,73,75,80,84,88,90,92,93,95,96,98,100,101,103,105,107,109,110,112,115,118,121,123,127,129,130,132,134,136,139,141,144,148,149,151,155,157,159,161,162,164,166,168,170,172,175,179,180,182,185,187,190,192,194,196,199,200,201]
bl = [b.split("\n") for b in open(f"{K}/yatay/ozel-mirac/cikti/nur_yolu_mirac.tr.srt", encoding="utf-8").read().strip().split("\n\n")]
assert len(SON) == 92 and len(bl) == 201
Z, TR, a = [], [], 0
for b in SON:
    Z.append(bl[a][1].split(" --> ")[0] + " --> " + bl[b - 1][1].split(" --> ")[1]); TR.append(" ".join(" ".join(x[2:]) for x in bl[a:b])); a = b
META = {
"2 İngilizce": ("en", "One Night to Jerusalem: What Happened on the Night of Mi'raj?", """That morning, news spread beside the Kaaba: the Prophet ﷺ had been taken from Makkah to Jerusalem in a single night. What really happened that night? Whom did he meet in the heavens? How did fifty prayers become five? And why was Abu Bakr called as-Siddiq? Sources: the Qur'an (17:1, 53:13-18), al-Bukhari, Muslim, Ibn Hisham, TDV Encyclopedia of Islam. Images and narration were produced with AI assistance; prophets and angels are not depicted."""),
"3 Arapça": ("ar", "إلى القدس في ليلة واحدة: ماذا حدث ليلة المعراج؟", """في ذلك الصباح انتشر خبر عند الكعبة: أُسري بالنبي ﷺ من مكة إلى بيت المقدس في ليلة واحدة. ماذا حدث حقًّا في تلك الليلة؟ بمن التقى في السماوات؟ وكيف صارت الصلوات الخمسون خمسًا؟ ولماذا سُمّي أبو بكر بالصدّيق؟ المصادر: القرآن الكريم (الإسراء 1، النجم 13-18)، البخاري، مسلم، ابن هشام، موسوعة الإسلام التركية. أُنتجت الصور والتعليق الصوتي بمساعدة الذكاء الاصطناعي، ولا يُصوَّر الأنبياء ولا الملائكة."""),
"4 Endonezce": ("id", "Semalam ke Yerusalem: Apa yang Terjadi pada Malam Isra Mikraj?", """Pagi itu sebuah kabar menyebar di dekat Ka'bah: Nabi ﷺ diperjalankan dari Makkah ke Yerusalem dalam satu malam. Apa yang sebenarnya terjadi? Siapa yang beliau temui di langit? Bagaimana lima puluh salat menjadi lima? Dan mengapa Abu Bakar dijuluki Ash-Shiddiq? Sumber: Al-Qur'an (Al-Isra 1, An-Najm 13-18), Al-Bukhari, Muslim, Ibnu Hisyam, Ensiklopedia Islam TDV. Gambar dan narasi dibuat dengan bantuan AI; para nabi dan malaikat tidak digambarkan."""),
"5 Urduca": ("ur", "ایک رات میں بیت المقدس: شبِ معراج کیا ہوا؟", """اس صبح کعبہ کے پاس ایک خبر پھیلی: نبی کریم ﷺ کو ایک ہی رات میں مکہ سے بیت المقدس لے جایا گیا۔ اس رات حقیقت میں کیا ہوا؟ آسمانوں میں کن سے ملاقات ہوئی؟ پچاس نمازیں پانچ کیسے ہوئیں؟ اور حضرت ابو بکرؓ کو الصدیق کیوں کہا گیا؟ ماخذ: قرآن کریم (الاسراء 1، النجم 13-18؛ ترجمہ: فتح محمد جالندھری)، بخاری، مسلم، ابن ہشام، ٹی ڈی وی اسلامی انسائیکلوپیڈیا۔ تصاویر اور آواز مصنوعی ذہانت کی مدد سے تیار کی گئیں؛ انبیاء اور فرشتوں کی تصویر کشی نہیں کی گئی۔"""),
"6 Bengalce": ("bn", "এক রাতে জেরুজালেম: মিরাজের রাতে কী ঘটেছিল?", """সেই সকালে কাবার পাশে একটি খবর ছড়িয়ে পড়ল: নবীজি ﷺ-কে এক রাতেই মক্কা থেকে জেরুজালেমে নেওয়া হয়েছে। সেই রাতে আসলে কী ঘটেছিল? আসমানে তিনি কাদের সঙ্গে সাক্ষাৎ করেছিলেন? পঞ্চাশ ওয়াক্ত নামাজ কীভাবে পাঁচ হলো? আর হযরত আবু বকরকে কেন আস-সিদ্দিক বলা হয়? সূত্র: কুরআনুল কারিম (ইসরা ১, নাজম ১৩-১৮; অনুবাদ: আবু বকর যাকারিয়া), বুখারি, মুসলিম, ইবনে হিশাম, TDV ইসলামি বিশ্বকোষ। ছবি ও কণ্ঠ কৃত্রিম বুদ্ধিমত্তার সাহায্যে তৈরি; নবী ও ফেরেশতাদের চিত্রায়ণ করা হয় না।"""),
"7 Fransızca": ("fr", "Une nuit jusqu'à Jérusalem : que s'est-il passé la nuit du Mi'râj ?", """Ce matin-là, une nouvelle se répandit près de la Kaaba : le Prophète ﷺ avait été emmené de La Mecque à Jérusalem en une seule nuit. Que s'est-il vraiment passé ? Qui a-t-il rencontré dans les cieux ? Comment cinquante prières sont-elles devenues cinq ? Et pourquoi Abou Bakr fut-il appelé as-Siddiq ? Sources : le Coran (17:1, 53:13-18 ; traduction : Muhammad Hamidullah), al-Bukhari, Muslim, Ibn Hicham, Encyclopédie de l'Islam TDV. Images et narration réalisées à l'aide de l'IA ; les prophètes et les anges ne sont pas représentés."""),
"8 Hintçe": ("hi", "एक रात में यरूशलम: मेराज की रात क्या हुआ था?", """उस सुबह काबा के पास एक ख़बर फैली: नबी ﷺ को एक ही रात में मक्का से यरूशलम ले जाया गया। उस रात सच में क्या हुआ था? आसमानों में उनकी मुलाक़ात किनसे हुई? पचास नमाज़ें पाँच कैसे हुईं? और हज़रत अबू बक्र को अस-सिद्दीक़ क्यों कहा गया? स्रोत: क़ुरआन करीम (17:1, 53:13-18; अनुवाद: मौलाना अज़ीज़ुल हक़ उमरी), बुख़ारी, मुस्लिम, इब्ने हिशाम, TDV इस्लामी विश्वकोश। तस्वीरें और आवाज़ AI की मदद से बनाई गई हैं; नबियों और फ़रिश्तों का चित्रण नहीं किया जाता।"""),
}
def iki(s):  # uzun satırı ortasına en yakın boşluktan böler
    if len(s) <= 46: return s
    i = min((m.start() for m in re.finditer(" ", s)), key=lambda x: abs(x - len(s) / 2)); return s[:i] + "\n" + s[i + 1:]
P = f"{D}/paket"; shutil.rmtree(P, ignore_errors=True)
def yaz(kl, ad, srt, baslik, metin):
    k = f"{P}/{kl}"; os.makedirs(k); assert len(srt) == 92 and all(srt) and len(baslik) <= 100
    open(f"{k}/{ad} Altyazı.srt", "w", encoding="utf-8").write("\n".join(f"{i}\n{z}\n{iki(s)}\n" for i, (z, s) in enumerate(zip(Z, srt), 1)))
    open(f"{k}/{ad} Başlık ve Açıklama.txt", "w", encoding="utf-8").write(metin)
md = open(f"{K}/tanitim/mirac-yukleme.md", encoding="utf-8").read()
yaz("1 Türkçe", "Türkçe", TR, "x", md)
for kl, (d, b, a) in META.items():
    yaz(kl, kl[2:], open(f"{D}/{d}.txt", encoding="utf-8").read().strip().split("\n"), b, f"BAŞLIK\n{b}\n\nAÇIKLAMA\n{a}\n")
os.makedirs(f"{P}/Kapaklar")
for i, k in enumerate(["Elli Vakitten Beşe", "Miraç Gecesi Ne Oldu", "Göğün Yedi Kapısı"], 1): shutil.copy(f"{K}/tanitim/mirac-thumb/m{i}.jpg", f"{P}/Kapaklar/Kapak {i} - {k}.jpg")
shutil.make_archive(f"{D}/Nur Yolu Mirac - 8 Dil Paketi", "zip", P)
if __name__ == "__main__":
    en = open(f"{D}/en.txt", encoding="utf-8").read().split("\n")
    for i, (z, t) in enumerate(zip(Z, TR)): print(i + 1, z[3:8], t, "||", en[i])
