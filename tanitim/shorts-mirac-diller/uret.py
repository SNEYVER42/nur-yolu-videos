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
        assert ic or not any(x < b and a < y for x, y, _ in ks), ("satır kesimle bölünüyor", tr)
        if ic: out.append([a + ic[0][2], b + ic[0][2], s])
    for x, y in zip(out, out[1:]): x[1] = min(x[1] + .3, y[0])
    return "\n".join(f"{n}\n{zaman(a)} --> {zaman(b)}\n{s}\n" for n, (a, b, s) in enumerate(out, 1))


if __name__ == "__main__":
    out = {}
    for ad, gun, baslik, metin, kaynak, et, yet, yorum in V:
        if ad not in META: continue
        assert len(META[ad]) == 7
        out[ad] = {"gun": gun, "baslik": baslik, "aciklama": f"{metin}\n\n{BAG}\nKaynak: {kaynak}\n{ORTAK}\n\n{et} #shorts", "etiket": yet, "yorum": yorum, "srt": srt(ad, "tr"),
                   "dil": {d: {"baslik": META[ad][d][0], "aciklama": f"{META[ad][d][1]}\n\n{bag}: https://youtu.be/jhh_Avp8kzw\n{kay}: {META[ad][d][2]}\n{ai}\n\n{tag}", "srt": srt(ad, f)} for d, (f, bag, kay, ai, tag) in DIL.items()}}
        assert all(len(x["baslik"]) <= 100 for x in out[ad]["dil"].values())
    json.dump(out, open(K + "tanitim/studio-mirac-shorts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print({a: (len(v["dil"]), v["srt"][-160:]) for a, v in out.items()})
