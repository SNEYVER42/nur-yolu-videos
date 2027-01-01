"""Üç kapak (A/B testi). Depo kökünden: python3 yatay/ozel-kabir/kapak_yap.py <x2 görsel klasörü> (Release ozel-kabir gorsel_x2.zip)"""
import sys
sys.path.insert(0, "tools")
import thumb2 as t
X, C = sys.argv[1], "yatay/ozel-kabir/kapak/"
o = dict(rozet=None, hiza="l")
t.kapak(f"{X}/k01.jpg", C + "a-bir-soru-daha.jpg", (.10, 0, 1, .90), [("BİR SORU", 210, t.SARI), ("DAHA", 210, t.BEYAZ)], (70, 560), karart=(450, 800, 900, 420, .6), isik=[(1010, 270, 190, .22)], **o)
t.kapak(f"{X}/kapak-b.jpg", C + "b-ayak-sesleri.jpg", (0, 0, 1, 1), [("AYAK", 230, t.SARI), ("SESLERİ", 230, t.BEYAZ)], (70, 50), karart=(500, 250, 900, 380, .45), isik=[(1420, 365, 170, .5)], **o)
t.kapak(f"{X}/k14.jpg", C + "c-aksam-olmadi.jpg", (.14, .16, .98, 1), [("AKŞAM", 220, t.SARI), ("OLMADI", 220, t.BEYAZ)], (70, 40), karart=(520, 260, 900, 380, .6), isik=[(900, 820, 260, .25)], **o)
