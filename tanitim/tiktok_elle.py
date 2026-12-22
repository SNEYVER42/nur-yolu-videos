#!/usr/bin/env python3
"""TikTok'a elle paylaşım: Shorts 2–16 için açıklamalar (tanitim/tiktok-elle.md) + video ve kapak kopyaları.
Kullanım: python3 tanitim/tiktok_elle.py <çıktı klasörü>"""
import os, shutil, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
sys.path.insert(0, K + "paylasim"); import shorts_b1 as b1, shorts_b2 as b2
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
md = ["# Nur Yolu — TikTok elle paylaşım (Shorts 2–16)", "", "Önerilen saat 21:15. Kapak = videonun son karesi (ayrıca Kapak.jpg). Herkese açık, yapay zekâ etiketi açık.", ""]
for i, (ad, gun, baslik, metin, kaynak, et, yet, yorum) in enumerate([*b1.V, *b2.V], 2):
    d = b1.date.fromisoformat(gun); isim = "".join(c for c in baslik if c.isalnum() or c in " -")
    metin = metin.replace("Devamı 2. bölümde.", "Devamı YouTube'da: Nur Yolu, 2. bölüm.")  # TikTok'ta uzun bölüm yok
    assert "bölümde" not in metin and et.count("#") == 5, ad
    md += [f"## {i}. {baslik}", f"{d.day} {b1.AY[d.month]} {b1.GUN[d.weekday()]}", "```", f"{metin}\n\nKaynak: {kaynak}\n{b1.ORTAK}\n\n{et}", "```", ""]
    shutil.copy(f"{K}final/{ad}.mp4", f"{out}/TikTok {i:02d} - {d.day} {b1.AY[d.month]} - {isim}.mp4"); shutil.copy(f"{K}shorts/{ad}/kapak.jpg", f"{out}/TikTok {i:02d} - Kapak.jpg")
open(K + "tanitim/tiktok-elle.md", "w", encoding="utf-8").write("\n".join(md))
