"""2. bölüm "Annesi ne gördü?" kapağının diğer dilleri. Depo kökünde: python3 tanitim/b02-thumb/uret_diller.py <x2 görsel klasörü> <çıktı klasörü>"""
import sys; sys.path.insert(0, "tools")
from thumb2 import *
G, C = sys.argv[1:3]
D = {"2 İngilizce": ("WHAT DID HIS", "MOTHER SEE?", "EPISODE 2", "Montserrat", 1.08, 540),
     "3 Arapça": ("ماذا رأت", "أمه؟", "الحلقة 2", "Cairo", 1.2, 400),
     "4 Endonezce": ("APA YANG", "IBUNYA LIHAT?", "EPISODE 2", "Montserrat", 1.08, 540),
     "5 Urduca": ("والدہ نے", "کیا دیکھا؟", "قسط 2", "Cairo", 1.2, 400),
     "6 Bengalce": ("তাঁর মা", "কী দেখেছিলেন?", "পর্ব ২", "NotoSansBengali", 1.2, 480),
     "7 Fransızca": ("QU'A VU", "SA MÈRE ?", "ÉPISODE 2", "Montserrat", 1.08, 540),
     "8 Hintçe": ("उनकी माँ ने", "क्या देखा?", "एपिसोड 2", "NotoSansDevanagari", 1.2, 480)}
for ad, (a, b, r, f, ar, y) in D.items():
    kapak(f"{G}/h005.jpg", f"{C}/Nur Yolu 2. Bölüm - Kapak {ad}.jpg", (.2, .02, 1, .82), [(a, 200, BEYAZ), (b, 200, SARI)], (1860, y), "r",
          isik=[(1270, 440, 150, .85), (1270, 440, 430, .35)], karart=(1450, 760, 900, 330, .65), rozet=r, yazitipi=f, en=1130, aralik=ar)
