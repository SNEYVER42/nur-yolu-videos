#!/usr/bin/env python3
"""Studio'da planlama sırasında tarayıcının okuduğu veri: tanitim/studio.json (Shorts 2–16: başlık, açıklama, etiket, yorum, gün, 7 dil)."""
import glob, json, os, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
sys.path.insert(0, K + "paylasim"); import shorts_b1 as b1, shorts_b2 as b2
out = {}
for ilk, V, bolum, link in ((2, b1.V, 1, "https://youtu.be/iMfWY3zffX8"), (9, b2.V, 2, "https://youtu.be/5kof7GoQFIk")):
    for i, (ad, gun, baslik, metin, kaynak, et, yet, yorum) in enumerate(V, ilk):
        kl, = glob.glob(f"{K}tanitim/shorts-b{bolum}-diller/paket/{i} - *"); dil = {}
        for d in sorted(glob.glob(kl + "/*")):
            a = os.path.basename(d).split(" ", 1)[1]; o = lambda s: open(f"{d}/{a} {s}", encoding="utf-8").read().strip()
            dil[a] = {"baslik": o("başlık.txt"), "aciklama": o("açıklama.txt"), "srt": o("altyazı.srt") + "\n"}
        assert len(dil) == 7, ad
        out[i] = {"ad": ad, "gun": gun, "bolum": bolum, "baslik": baslik, "aciklama": f"{metin}\n\nHikâyenin tamamı {bolum}. bölümde: {link}\nKaynak: {kaynak}\n{b1.ORTAK}\n\n{et} #shorts", "etiket": yet, "yorum": yorum, "dil": dil}
json.dump(out, open(K + "tanitim/studio.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
