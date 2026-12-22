#!/usr/bin/env python3
"""Shorts dil paketini üretir (python3 uret.py [b2]; b2 metinleri tanitim/shorts-b2-diller/ceviri.py): paket/<gün - video>/<dil>/başlık-açıklama.txt + altyazı.srt ve zip. Süreler shorts/<ad>/ses.json'dan."""
import json, os, shutil, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/"
sys.path.insert(0, K + "paylasim"); import shorts_b1 as sb
from ceviri_1 import TR, C as C1
from ceviri_2 import C as C2
C = {**C1, **C2}
BAG = {"2 İngilizce": "Watch the full story in Episode 1: ", "3 Arapça": "القصة كاملة في الحلقة الأولى: ", "4 Endonezce": "Kisah lengkapnya di Episode 1: ", "5 Urduca": "پوری کہانی پہلی قسط میں: ",
       "6 Bengalce": "পুরো কাহিনি প্রথম পর্বে: ", "7 Fransızca": "L'histoire complète dans l'épisode 1 : ", "8 Hintçe": "पूरी कहानी पहले एपिसोड में: "}
YZ = {"2 İngilizce": "Images and narration were produced with AI assistance.", "3 Arapça": "أُنتجت الصور والتعليق الصوتي بمساعدة الذكاء الاصطناعي.", "4 Endonezce": "Gambar dan narasi dibuat dengan bantuan AI.",
      "5 Urduca": "تصاویر اور آواز مصنوعی ذہانت کی مدد سے تیار کی گئیں۔", "6 Bengalce": "ছবি ও কণ্ঠ কৃত্রিম বুদ্ধিমত্তার সাহায্যে তৈরি।", "7 Fransızca": "Images et narration réalisées avec l'aide de l'IA.", "8 Hintçe": "तस्वीरें और आवाज़ कृत्रिम बुद्धिमत्ता (AI) की मदद से तैयार की गई हैं।"}
KL = {"2 İngilizce": ("Sources: ", "Surah al-Fil", "Ibn Hisham, al-Sirah", "al-Baqarah 127", "al-Bukhari"), "3 Arapça": ("المصادر: ", "سورة الفيل", "ابن هشام، السيرة النبوية", "البقرة 127", "البخاري"),
      "4 Endonezce": ("Sumber: ", "Surah Al-Fil", "Ibnu Hisyam, As-Sirah", "Al-Baqarah 127", "Al-Bukhari"), "5 Urduca": ("ماخذ: ", "سورۃ الفیل", "ابن ہشام، السیرۃ", "البقرہ 127", "بخاری"),
      "6 Bengalce": ("সূত্র: ", "সূরা ফীল", "ইবনে হিশাম, আস-সীরাহ", "সূরা বাকারা ১২৭", "বুখারি"), "7 Fransızca": ("Sources : ", "sourate al-Fîl", "Ibn Hichâm, as-Sîra", "al-Baqara 127", "al-Boukhârî"),
      "8 Hintçe": ("स्रोत: ", "सूरह अल-फ़ील", "इब्ने हिशाम, अस-सीरत", "अल-बक़रा 127", "बुख़ारी")}
# kaynak sırası: 1 Fîl, 2 İbn Hişâm, 3 Bakara 127, 4 Buhârî + numara
KAY = {"s02-ebrehe": [1, 2], "s03-sahibi": [2], "s04-fil": [1, 2], "s05-100-deve": [2], "s06-kayip-zemzem": [2], "s07-360-put": [3, (4, "4287")], "s08-zemzem": [(4, "3364")]}

LINK, ILK = "https://youtu.be/iMfWY3zffX8", 2
if sys.argv[1:] == ["b2"]:
    sys.path.insert(0, K + "tanitim/shorts-b2-diller"); import ceviri as m, shorts_b2
    TR, C, BAG, KL, KAY, V, LINK, ILK = m.TR, m.C, m.BAG, m.AD, m.KAY, shorts_b2.V, "https://youtu.be/5kof7GoQFIk", 9
else:
    V = sb.V


def zaman(t):
    m = round(t * 1000); return f"{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}"


def sureler(ad):
    ws = json.load(open(K + f"shorts/{ad}/ses.json", encoding="utf-8"))["words"]; i, out = 0, []
    for s in TR[ad]:
        n = len(s.split()); assert " ".join(w["text"] for w in ws[i:i + n]) == s, (ad, s, [w["text"] for w in ws[i:i + n]])
        out.append([ws[i]["start"], ws[i + n - 1]["end"]]); i += n
    assert i == len(ws), ad
    for a, b in zip(out, out[1:]): a[1] = min(a[1] + 0.3, b[0])
    return out


pk = os.path.join(K, f"tanitim/shorts-{'b2' if ILK == 9 else 'b1'}-diller/paket"); shutil.rmtree(pk, ignore_errors=True)
for i, v in enumerate(V, ILK):
    ad, gun = v[0], sb.date.fromisoformat(v[1]); sr = sureler(ad)
    kl = f"{pk}/{i} - {gun.day} {sb.AY[gun.month]} - {v[2].replace('?', '').replace(':', '').replace(chr(39), '')}"
    for dil, c in C.items():
        c = c[ad]; assert len(c["a"]) == len(sr) and len(c["t"]) <= 100, (ad, dil)
        os.makedirs(f"{kl}/{dil}"); k = KL[dil]
        kay = k[0] + ("، " if dil in ("3 Arapça", "5 Urduca") else "; ").join(k[x] if isinstance(x, int) else f"{k[x[0]]} {x[1]}".strip() for x in KAY[ad])
        ac = f"{c['d']}\n\n{BAG[dil]}{LINK}\n{kay}\n{YZ[dil]}\n\n#NurYolu #Islam #Seerah #shorts"
        ad2 = dil.split()[1]
        open(f"{kl}/{dil}/{ad2} başlık.txt", "w", encoding="utf-8").write(c["t"]); open(f"{kl}/{dil}/{ad2} açıklama.txt", "w", encoding="utf-8").write(ac)
        open(f"{kl}/{dil}/{ad2} altyazı.srt", "w", encoding="utf-8").write("\n".join(f"{n}\n{zaman(a)} --> {zaman(b)}\n{m}\n" for n, ((a, b), m) in enumerate(zip(sr, c["a"]), 1)))
shutil.make_archive(pk, "zip", pk)
print("paket:", sum(len(f) for *_, f in os.walk(pk)), "dosya")
