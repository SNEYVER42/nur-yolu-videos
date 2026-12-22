#!/usr/bin/env python3
"""YouTube'a elle planlama için Shorts başına tek ZIP: video, kapak, Türkçe metinler ve 7 dilin klasörleri.
Kullanım: python3 tanitim/yukleme_paketi.py <çıktı klasörü>   (önce shorts-b1-diller/uret.py ve uret.py b2; ZIP'ler git'e konmaz)"""
import glob, os, sys, zipfile
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
sys.path.insert(0, K + "paylasim"); import shorts_b1 as b1, shorts_b2 as b2
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for ilk, V, bolum, link in ((2, b1.V, 1, "https://youtu.be/iMfWY3zffX8"), (9, b2.V, 2, "https://youtu.be/5kof7GoQFIk")):
    for i, (ad, gun, baslik, metin, kaynak, et, yet, yorum) in enumerate(V, ilk):
        d = b1.date.fromisoformat(gun); kl, = glob.glob(f"{K}tanitim/shorts-b{bolum}-diller/paket/{i} - *")
        isim = "".join(c for c in baslik if c.isalnum() or c in " -")
        tr = {"1 Türkçe/Türkçe başlık.txt": baslik, "1 Türkçe/Türkçe açıklama.txt": f"{metin}\n\nHikâyenin tamamı {bolum}. bölümde: {link}\nKaynak: {kaynak}\n{b1.ORTAK}\n\n{et} #shorts",
              "1 Türkçe/Türkçe etiketler.txt": yet, "1 Türkçe/Sabit yorum.txt": yorum}
        with zipfile.ZipFile(f"{out}/Shorts {i:02d} - {d.day} {b1.AY[d.month]} - {isim}.zip", "w", zipfile.ZIP_STORED) as z:
            z.write(f"{K}final/{ad}.mp4", f"Shorts {i:02d} - {isim}.mp4"); z.write(f"{K}shorts/{ad}/kapak.jpg", "Kapak.jpg")
            for a, m in tr.items(): z.writestr(a, m)
            n = [f for f in glob.glob(kl + "/*/*")]; assert len(n) == 21, (ad, len(n))
            for f in sorted(n): z.write(f, os.path.relpath(f, kl))
        print(i, ad, gun, baslik)
