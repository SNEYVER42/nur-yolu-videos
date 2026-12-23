#!/usr/bin/env python3
"""1. bölümden kesilen Shorts'ların planı (s03–s08). Kullanım: python3 shorts/plan_b1.py [ad ...]
Her Short için: kesim.json + ses (tools/kes.py), 9:16 kırpılmış görseller (gorsel/gemini/), sahneler.json, kapak.jpg (x4 görsel inince).
Sahne: (metin, görsel, ek). Aynı görselin iki ayrı kadrajı "g76@sag" gibi yazılır."""
import json, os, subprocess, sys
import cv2
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(K, "tools"))
B1, B2 = "yatay/b01/gorsel/", "yatay/b02/gorsel/gemini/"
ANA = "yatay/b01"  # kesimlerin alındığı bölüm (plan_b2.py değiştirir)
EK = lambda m: {"kaynak": "shorts/ek-b1", "metin": m}
S = lambda t: round(int(t.split(":")[0]) * 60 + float(t.split(":")[1]), 2)
ar = lambda a, meal, kay: {"tip": "ayet", "boy": 1.2, "arapca": a, "meal": meal, "kaynak": kay}
yazi = lambda m, y, boy, **k: {"yazi": [{"metin": m, "y": y, "boy": boy, **k}]}

# kadraj: (yatay merkez, yakınlık, dikey merkez)
KADRAJ = {
 "s03-sahibi": {"s10": (.34, 1, .5), "g36": (.3, 1, .5), "g79": (.45, 1, .5), "g78": (.5, 1, .5), "g75": (.5, 1, .5), "g76@sag": (.645, 1.7, .5), "g76@sol": (.37, 1, .5), "g77": (.56, 1, .5), "g54": (.5, 1, .5), "g37": (.4, 1, .5), "g13": (.62, 1, .5), "g02": (.5, 1, .5)},
 "s04-fil": {"g81": (.36, 1, .5), "g07": (.62, 1, .5), "g08": (.4, 1, .5), "g82": (.58, 1, .5), "g83": (.5, 1, .5), "g85": (.42, 1, .5), "s11": (.5, 1, .5), "g39": (.62, 1, .5), "g38": (.5, 1, .5)},
 "s05-100-deve": {"g60": (.36, 1, .5), "g17": (.5, 1, .5), "h126": (.4, 1, .5), "g62": (.55, 1, .5), "g18": (.7, 1, .5), "g63": (.5, 1, .5), "g64": (.44, 1, .5), "g65": (.68, 1, .5), "h125": (.5, 1, .5)},
 "s06-kayip-zemzem": {"g56": (.3, 1, .5), "g20": (.7, 1, .5), "g14": (.5, 1, .5), "g93": (.62, 1, .5), "g57": (.42, 1, .5), "h123": (.5, 1, .5), "g29": (.41, 1, .5), "g15": (.5, 1, .5), "g58": (.68, 1, .5), "g19": (.5, 1, .5), "g80": (.38, 1, .5), "g16": (.5, 1, .5), "h124": (.5, 1, .5)},
 "s07-360-put": {"g11": (.27, 1, .5), "g55": (.28, 1, .5), "g10": (.6, 1, .5), "g42": (.5, 1, .5), "h137": (.5, 1, .5), "h136": (.36, 1, .5)},
 "s08-zemzem": {"g26": (.39, 1, .5), "g43": (.5, 1, .5), "g92": (.6, 1, .5), "g45": (.72, 1, .5), "g46": (.74, 1, .5), "g51": (.2, 1.75, .36), "g47": (.62, 1, .5), "g09": (.62, 1, .5), "g87": (.62, 1, .5), "g48": (.68, 1, .5), "g49": (.76, 1, .5), "g12": (.33, 1, .5), "g50": (.5, 1, .5)},
}
FIL = "Fîl Sûresi, "
P = {
 "s03-sahibi": dict(kesim=[[S("0:00.00"), S("0:04.72")], [S("7:18.59"), S("8:02.87")]], sahne=[
  ("Bir ordu, yeryüzünün en kutsal evini yıkmak için yola çıkmıştı.", "s10", {}),
  ("Ebrehe'nin askerleri Mekke'nin çevresindeki develere el koydu.", "g36", {}),
  ("Bunların arasında Abdülmuttalib'in iki yüz devesi de vardı.", "g79", yazi("200 DEVE", 330, 190, an=1.2, renk="sari")),
  ("Siyer kaynaklarına göre Abdülmuttalib, Ebrehe'nin karargâhına gitti.", "g78", {}),
  ("Ebrehe onu huzuruna kabul etti ve ne istediğini sordu.", "g75", {}),
  ("Ebrehe, Kâbe hakkında konuşmasını bekliyordu.", "g54", {}),
  ("Ama o yalnızca develerinin geri verilmesini istedi.", "g76@sol", {}),
  ("Ebrehe şaşırdı. \"Seni görünce gözümde büyümüştün,\" dedi.", "g77", {"gecis": 0.15}),
  ("\"Ama atalarının dinine ait evi yıkmaya geldim, sen bana develerinden söz ediyorsun.\"", "g76@sag", {}),
  ("Abdülmuttalib'in cevabı, yüzyıllar boyunca anlatılacaktı:", "g37", {}),
  ("\"Ben develerin sahibiyim.", "g13", {}),
  ("O evin de bir sahibi var; onu O koruyacaktır.\"", "g02", {})],
  efekt=[["fil_adim", 0, 0, "olay"], ["vurgu_yukselen_darbe", 0, 0, "olay"], ["deve_suru", 1, 0, "hafif"], ["col_ruzgari", 3, 0, "hafif"], ["mesale", 4, 0, "ortam"], ["vurgu_gizem", 6, 0, "hafif"],
         ["vurgu_darbe_uzun", 7, -0.1, "olay"], ["gece_col", 9, 0, "ortam"], ["vurgu_ilahi_isik", 11, -0.1, "hafif"]],
  kapak=("g75", ["EBREHE NEDEN", "ŞAŞIRDI?"])),
 "s04-fil": dict(kesim=[[S("8:37.71"), S("8:41.31")], [S("8:20.79"), S("8:37.29")], [S("8:41.39"), S("9:01.63")], [S("9:08.02"), S("9:19.50")]], sahne=[
  ("Ordunun en büyük gücü, tek bir adım bile atamıyordu.", "g81", {}),
  ("Ebrehe ordusunu hazırladı ve fili Mekke'ye doğru sürdü.", "g07", {}),
  ("Siyer kaynaklarına göre Mahmud adlı fil, Mekke yönüne çevrildiğinde yere çöktü ve ilerlemedi.", "g08", {}),
  ("Yemen yönüne çevirdiklerinde kalkıp yürüdü.", "g82", {}),
  ("Mekke'ye çevirdiler; yine çöktü.", "g83", {}),
  ("Ve tam o anda, gökyüzünde kuşlar belirdi.", "g85", {}),
  ("Kur'an-ı Kerim bu olayı Fil Sûresi'nde şöyle anlatır:", "s11", {}),
  ("Rabbinin fil sahiplerine neler yaptığını görmedin mi? Onların tuzaklarını boşa çıkarmadı mı?", ar(["أَلَمْ تَرَ كَيْفَ فَعَلَ رَبُّكَ بِأَصْحَابِ الْفِيلِ", "أَلَمْ يَجْعَلْ كَيْدَهُمْ فِي تَضْلِيلٍ"], "“Rabbinin fil sahiplerine neler yaptığını görmedin mi? Onların tuzaklarını boşa çıkarmadı mı?”", FIL + "1–2"), {}),
  ("Üzerlerine sürü sürü kuşlar gönderdi. Onlara siccîlden taşlar atıyorlardı.", ar(["وَأَرْسَلَ عَلَيْهِمْ طَيْرًا أَبَابِيلَ", "تَرْمِيهِمْ بِحِجَارَةٍ مِنْ سِجِّيلٍ"], "“Üzerlerine sürü sürü kuşlar gönderdi. Onlara siccîlden taşlar atıyorlardı.”", FIL + "3–4 · siccîl: pişmiş çamur"), {}),
  ("Böylece onları yenilip çiğnenmiş ekin yaprakları gibi yaptı.", ar(["فَجَعَلَهُمْ كَعَصْفٍ مَأْكُولٍ"], "“Böylece onları yenilip çiğnenmiş ekin yaprakları gibi yaptı.”", FIL + "5"), {}),
  ("Kâbe'yi yıkmaya gelen ordu bozguna uğradı.", "g39", {}),
  ("Allah, kutsal evini saldırganların planından korudu.", "g38", {})],
  efekt=[["vurgu_darbe_uzun", 0, 0, "olay"], ["fil_adim", 1, 0, "olay"], ["ordu_yuruyus", 1, 0.5, "hafif"], ["fil_bogurmesi", 2, 4.6, "hafif"], ["fil_adim", 3, 0, "hafif"], ["vurgu_darbe_uzun", 4, 1.3, "olay"],
         ["kus_suru", 5, 0.3, "olay"], ["gok_gurultusu", 6, 0, "hafif"], ["kus_suru", 8, 0, "hafif"], ["col_ruzgari", 10, 0, "hafif"], ["vurgu_ilahi_isik", 11, -0.1, "hafif"]],
  kapak=("g81", ["FİL NEDEN", "YÜRÜMEDİ?"])),
 "s05-100-deve": dict(kesim=[EK("Peygamber Efendimiz'in dedesi, bir oğlunu kurban etmeye söz vermişti."), [S("4:30.55"), S("4:49.89")], [S("4:54.61"), S("5:18.27")], [S("5:25.17"), S("5:29.57")]], sahne=[
  ("Peygamber Efendimiz'in dedesi, bir oğlunu kurban etmeye söz vermişti.", "g60", {}),
  ("Yıllar geçti. Oğulları çoğaldı, sayıları ona ulaştı ve babalarını koruyabilecek yaşa geldiler.", "g17", yazi("Kaynak: İbn Hişâm, es-Sîre", 250, 54, renk="krem", font="Cardo", an=0.6)),
  ("Abdülmuttalib verdiği sözü hatırladı.", "h126", {}),
  ("Oğullar arasında oklarla kura çekildi.", "g62", {}),
  ("Kura, Abdullah'a çıktı.", "g18", yazi("ABDULLAH", 330, 190, an=0.7, renk="sari")),
  ("Ailesi ve Kureyş'in ileri gelenleri buna karşı çıktı.", "g63", {}),
  ("Ve başka bir yol arandı.", "g64", {}),
  ("O dönemde diyet olarak kabul edilen on deveyle işe başlandı.", {"tip": "sayac", "adimlar": [[7, 0.0, 0, ""]] + [[7, 0.5 + .28 * i, i + 1, ""] for i in range(10)]}, {}),
  ("Kura Abdullah ile on deve arasında çekildi. Ve yine Abdullah çıktı.", "g65", {}),
  ("Deve sayısı onar onar artırıldı. Ama kura her defasında Abdullah'ı gösterdi. Peki yüz deve yetecek miydi? Sayı yüze ulaştığında kura bu kez develere çıktı.",
   {"tip": "sayac", "adimlar": [[9, -1, 10, "KURA: ABDULLAH"]] + [[9, 0.6 + .56 * i, 20 + 10 * i, "KURA: ABDULLAH"] for i in range(8)] + [[9, "yüze", 100, ""], [9, "develere", 100, "KURA: DEVELER"]]}, {}),
  ("Abdullah kurtulmuştu. Onun yerine yüz deve kurban edildi.", "h125", {})],
  efekt=[["vurgu_yukselen_darbe", 0, 0, "olay"], ["mesale", 0, 0, "ortam"], ["col_ruzgari", 1, 0, "hafif"], ["vurgu_huzun", 2, 0, "hafif"], ["kura_oklari", 3, 0.8, "olay"], ["vurgu_darbe_uzun", 4, 0.6, "olay"],
         ["kalabalik", 5, 0, "hafif"], ["deve_suru", 7, 0, "hafif"], ["kura_oklari", 8, 0.4, "olay"], ["deve_suru", 9, 0, "ortam"], ["vurgu_gizem", 9, 3.5, "hafif"], ["vurgu_darbe_uzun", 9, "develere", "olay"], ["vurgu_ilahi_isik", 10, 0, "hafif"]],
  kapak=("h125", ["NEDEN", "100 DEVE?"])),
 "s06-kayip-zemzem": dict(kesim=[EK("Zemzem kuyusu, yüzyıllar boyunca kayıptı."), [S("3:18.99"), S("3:30.61")], [S("3:31.53"), S("3:35.17")], [S("3:41.47"), S("4:11.83")]], sahne=[
  ("Zemzem kuyusu, yüzyıllar boyunca kayıptı.", "g56", {}),
  ("Rivayete göre Cürhümlüler şehirden ayrılırken", "g20", {}),
  ("Zemzem kuyusunu kapattı.", "g14", {}),
  ("Kuyunun yeri zamanla unutuldu.", "g93", {}),
  ("Peki bu kayıp kuyuyu, yüzyıllar sonra kim bulacaktı?", "g57", {}),
  ("Mekke'nin en saygın adamlarından biri Abdülmuttalib'di.", "h123", {}),
  ("Siyer kaynaklarının anlattığına göre, Abdülmuttalib gördüğü bir rüya üzerine", "g29", {}),
  ("Zemzem kuyusunun yerini aramaya başladı.", "g15", {}),
  ("O sırada tek oğlu olan Hâris'in yardımıyla kazmaya başladı.", "g58", {}),
  ("Kureyşliler kazıya itiraz etti; kuyunun kime ait olacağı tartışma konusu oldu.", "g19", {}),
  ("Ama Abdülmuttalib kararlılığından vazgeçmedi.", "g80", {}),
  ("Ve bir gün kazmanın ucu eski taşlara çarptı. Kuyunun ağzı ortaya çıktı.", "g16", {}),
  ("Zemzem kuyusu, yüzyıllar sonra yeniden bulunmuştu.", "h124", {})],
  efekt=[["vurgu_gizem", 0, 0, "olay"], ["col_ruzgari", 1, 0, "hafif"], ["tas_yerlestirme_uzun", 2, 0, "hafif"], ["vurgu_gizem", 4, 0, "hafif"], ["gece_col", 6, 0, "ortam"], ["kazma_tas", 8, 1.2, "olay"], ["kazma_tas", 8, 2.6, "olay"],
         ["kalabalik", 9, 0, "hafif"], ["kazma_tas", 11, 1.6, "vurgu"], ["vurgu_darbe_uzun", 11, 3.2, "olay"], ["su_fiskirma", 12, 0, "hafif"]],
  kapak=("g16", ["ZEMZEM NASIL", "KAYBOLDU?"])),
 "s07-360-put": dict(kesim=[EK("Kâbe'nin çevresinde bir zamanlar üç yüz altmış put vardı."), [S("1:11.02"), S("1:17.18")], [S("1:23.38"), S("1:26.74")],
   EK("Hz. İbrahim ile oğlu Hz. İsmail, bu evi Allah'a kulluk için yükseltirken şöyle dua etmişti:"), [S("3:05.03"), S("3:12.55")]], sahne=[
  ("Kâbe'nin çevresinde bir zamanlar üç yüz altmış put vardı.", "g11", yazi("360", 330, 420, say=1.6, an=0.5, renk="sari")),
  ("Mekke müşrikleri bu putlara kurbanlar sunuyor,", "g55", {}),
  ("onların kendilerini Allah'a yaklaştıracağına inanıyordu.", "g10", {}),
  ("Peki, bu ev en başta kimin için yapılmıştı?", "g42", {}),
  ("Hz. İbrahim ile oğlu Hz. İsmail,", "h137", {}),
  ("bu evi Allah'a kulluk için yükseltirken şöyle dua etmişti:", "h136", {}),
  ("Ey Rabbimiz! Bizden kabul buyur. Şüphesiz Sen hakkıyla işitensin, hakkıyla bilensin.", ar(["رَبَّنَا تَقَبَّلْ مِنَّا", "إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ"], "“Ey Rabbimiz! Bizden kabul buyur. Şüphesiz Sen hakkıyla işitensin, hakkıyla bilensin.”", "Bakara Sûresi, 127"), {})],
  efekt=[["vurgu_yukselen_darbe", 0, 0, "olay"], ["mesale", 0, 0, "ortam"], ["kalabalik", 1, 0, "hafif"], ["vurgu_gizem", 3, 0, "hafif"], ["tas_yerlestirme_uzun", 4, 0, "olay"], ["vurgu_ilahi_isik", 5, 0, "hafif"], ["vurgu_ilahi_isik", 6, 2.0, "hafif"]],
  kapak=("g11", ["KÂBE'DEKİ", "360 PUT"])),
 "s08-zemzem": dict(kesim=[EK("Bir anne, susuz kalan bebeği için yedi kez koştu."), EK("Hz. İbrahim, Allah'ın emriyle eşi Hz. Hacer'i ve bebek oğlu Hz. İsmail'i ıssız bir vadide bıraktı."), [S("1:39.04"), S("1:47.52")],
   EK("Hz. İsmail susuzluktan ağlamaya başladı."), EK("Hz. Hacer önce Safa tepesine çıktı, etrafa baktı."), [S("1:55.34"), S("2:11.08")], EK("Hz. Hacer Merve'deyken bir ses işitti."), [S("2:14.22"), S("2:22.06")]], sahne=[
  ("Bir anne, susuz kalan bebeği için yedi kez koştu.", "g26", {}),
  ("Hz. İbrahim, Allah'ın emriyle eşi Hz. Hacer'i ve bebek oğlu Hz. İsmail'i ıssız bir vadide bıraktı.", "g43", {}),
  ("O sırada burada yerleşmiş insanlar yoktu, ulaşabilecekleri bir su da yoktu.", "g92", {}),
  ("Yanlarındaki az miktardaki su kısa sürede tükendi.", "g45", {}),
  ("Hz. İsmail susuzluktan ağlamaya başladı.", "g46", {}),
  ("Hz. Hacer önce Safa tepesine çıktı, etrafa baktı. Kimse yoktu.", "g51", {}),
  ("Sonra Merve'ye koştu. Yine kimse yoktu.", "g47", {}),
  ("Su bulmak umuduyla bu iki tepe arasında yedi kez gidip geldi.", {"tip": "sa'y"}, {}),
  ("Bugün hac ve umrede yapılan sa'y, işte", "g09", {}),
  ("bu annenin tevekkül ve gayretle dolu koşusunun hatırasıdır.", "g87", {}),
  ("Hz. Hacer Merve'deyken bir ses işitti.", "g48", {}),
  ("Bebeğinin yanına döndüğünde, Allah'ın gönderdiği meleğin kazdığı yerden", "g49", {}),
  ("suyun fışkırdığını gördü.", "g12", {}),
  ("Bu su, Zemzem'di.", "g50", {})],
  efekt=[["vurgu_gizem", 0, 0, "olay"], ["col_ruzgari", 1, 0, "hafif"], ["vurgu_huzun", 3, 0, "hafif"], ["col_ruzgari", 5, 0, "hafif"], ["vurgu_gizem", 7, 0, "hafif"], ["vurgu_ilahi_isik", 10, 0, "olay"], ["su_fiskirma", 12, -0.2, "vurgu"], ["vurgu_ilahi_isik", 13, -0.1, "hafif"]],
  kapak=("g49", ["HZ. HACER", "NEDEN KOŞTU?"])),
}


def kaynak(n):
    n = n.split("@")[0]
    if n[0] == "m":
        return os.path.join(K, "yatay/ozel-mirac/gorsel/gemini", n + ".png")
    return os.path.join(K, B2 + n + ".png" if n[0] == "h" else B1 + n + ".jpg" if n[0] == "s" else B1 + "gemini/" + n + ".png")


def dosya(n):
    return ("g_" if n[0] == "s" else "") + n.replace("@", "-")


def yap(ad):
    p, kl = P[ad], os.path.join(K, "shorts", ad)
    os.makedirs(os.path.join(kl, "gorsel", "gemini"), exist_ok=True)
    json.dump({"kaynak": ANA, "ara": 0.35, "bas": p.get("bas", 0), "kesimler": p["kesim"], "parcalar": [s[0] for s in p["sahne"]]}, open(os.path.join(kl, "kesim.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(K, "tools", "kes.py"), kl], check=True)
    import dikey
    ws, pb = dikey.zamanla(kl, {"tts": f"shorts/{ad}/parcalar.json"})
    kelime = lambda i, k: k if not isinstance(k, str) else next(w["start"] for w in ws if w["start"] >= pb[i] and w["text"].startswith(k)) - pb[i]  # "develere" gibi kelimenin anı
    kul = [s[1] for s in p["sahne"] if isinstance(s[1], str)]
    assert len(set(kul)) == len(kul) and set(kul) == set(KADRAJ[ad]), set(kul) ^ set(KADRAJ[ad])
    out = []
    for i, (m, g, ek) in enumerate(p["sahne"]):
        sure = (pb[i + 1] if i + 1 < len(pb) else ws[-1]["end"] + .8) - (pb[i] if i else 0)
        if isinstance(g, str):
            z = min(0.012 * sure, 0.055)
            s = {"parca": i, "tip": "gorsel", "dosya": f"gorsel/x4/{dosya(g)}.jpg", "z": [1.0, round(1 + z, 3)] if i % 3 != 1 else [round(1 + z, 3), 1.0]}
        else:
            s = {"parca": i, **g}
            if g["tip"] == "klip":  # Flow klibi: kareleri tools/klip_kare.py çıkarır, netlestir.yml büyütür
                s.update(dosya=f"gorsel/x4/{g['ad']}-%04d.jpg", kare=int(sure * 30) + 6)
            if "adimlar" in s:
                s["adimlar"] = [[a, round(kelime(a, k), 2), n, t] for a, k, n, t in s["adimlar"]]
        if "yazi" in ek:  # "an": "Hayır" gibi kelime verilebilir
            ek = {**ek, "yazi": [{**y, "an": round(kelime(i, y["an"]), 2)} if "an" in y else y for y in ek["yazi"]]}
        out.append({**s, **ek})
    json.dump({"tts": f"shorts/{ad}/parcalar.json", "kapak": "kapak.jpg", "fon_kis": 0.35, **p.get("plan", {}), "sahneler": out, "efekt": [[a, i, round(kelime(i, k), 2), v] for a, i, k, v in p["efekt"]]},
              open(os.path.join(kl, "sahneler.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for n, (cx, z, cy) in KADRAJ[ad].items():
        im = cv2.imread(kaynak(n)); h, w = im.shape[:2]; ch = h / z; cw = ch * 9 / 16
        x, y = min(max(cx * w - cw / 2, 0), w - cw), min(max(cy * h - ch / 2, 0), h - ch)
        im = im[int(y):int(y + ch), int(x):int(x + cw)]
        if im.shape[0] > 1000:  # x4 sonrası 4000 satır yeter; netleştirme süresi kısalır
            im = cv2.resize(im, (round(im.shape[1] * 1000 / im.shape[0]), 1000), interpolation=cv2.INTER_AREA)
        cv2.imwrite(os.path.join(kl, "gorsel", "gemini", dosya(n) + ".png"), im)


def kapak(ad):
    import thumb2 as t
    os.chdir(K); t.W, t.H = 1440, 2560
    g, (a, b) = P[ad]["kapak"]; kl = f"shorts/{ad}/"
    t.kapak(kl + f"gorsel/x4/{dosya(g)}.jpg", kl + "kapak.jpg", (0, 0, 1, 1), [(a, 250, t.BEYAZ), (b, 250, t.SARI)], (720, 1560), hiza="m", en=1240, karart=(720, 1850, 1000, 520, .72), rozet=None)


if __name__ == "__main__":
    kp = "--kapak" in sys.argv
    for ad in [a for a in sys.argv[1:] if a[0] != "-"] or P:
        kapak(ad) if kp else yap(ad)
