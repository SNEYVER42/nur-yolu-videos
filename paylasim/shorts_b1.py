#!/usr/bin/env python3
"""1. bölüm Shorts'larının (s02–s08) paylaşım metinleri. Çalıştırınca plan.json'a ekler (varsa yeniler) ve tanitim/shorts-b1-yukleme.md yazar."""
import json, os, subprocess
from datetime import date
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
GUN = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
AY = ["", "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
BAG = "Hikâyenin tamamı 1. bölümde: https://youtu.be/iMfWY3zffX8"
ORTAK = "Görseller ve ses yapay zekâ yardımıyla üretilmiştir."
# dosya, gün, YouTube başlığı, metin, kaynak, etiketler (#), YouTube etiketleri, sabit yorum
V = [
 ("s02-ebrehe", "2026-12-23", "Ebrehe Kâbe'yi Neden Yıkmak İstedi?",
  "Ebrehe kararını verdi: Kâbe'yi yıkacaktı.\n\nSan'a'da görkemli bir kilise yaptırdı, Arapların Kâbe yerine oraya gitmesini istedi. Olmayınca önünde dev bir fil, büyük bir orduyla Mekke'ye yürüdü. Peki şehrin büyükleri ne yaptı? Devamı sıradaki videoda.",
  "Fîl Sûresi; İbn Hişâm, es-Sîre", "#nuryolu #filvakası #kabe #siyer #islamtarihi",
  "ebrehe, fil vakası, fil suresi, kabe, mekke, abdülmuttalib, siyer, islam tarihi, nur yolu", "Sizce Mekkeliler bu ordu karşısında ne yaptı? Cevabı sıradaki videoda. 🤍"),
 ("s03-sahibi", "2026-12-24", "Ebrehe, Abdülmuttalib'e Neden Şaşırdı?",
  "Kâbe'yi yıkmaya gelen Ebrehe, Abdülmuttalib'in Kâbe hakkında konuşmasını bekliyordu. O ise yalnızca develerini istedi.\n\nVe yüzyıllardır anlatılan cevabı verdi: \"Ben develerin sahibiyim. O evin de bir sahibi var; onu O koruyacaktır.\"",
  "İbn Hişâm, es-Sîre", "#nuryolu #abdülmuttalib #kabe #siyer #islamtarihi",
  "abdülmuttalib, ebrehe, fil vakası, kabe, o evin bir sahibi var, siyer, islam tarihi, nur yolu", "Bu cevabı daha önce duymuş muydunuz? 🤍"),
 ("s04-fil", "2026-12-25", "Dev Fil Kâbe'ye Neden Yürümedi?",
  "Yemen'e çevirdiler, kalkıp yürüdü. Mekke'ye çevirdiler, yere çöktü.\n\nOrdunun en büyük gücü tek bir adım atamazken gökyüzünde kuşlar belirdi. Kur'an-ı Kerim bu olayı Fîl Sûresi'nde anlatır.",
  "Fîl Sûresi, 1–5; İbn Hişâm, es-Sîre", "#nuryolu #filsuresi #kuran #kabe #islamtarihi",
  "fil suresi, ebabil kuşları, fil vakası, ebrehe, kabe, kuran, ayet, islam tarihi, nur yolu", "Fîl Sûresi'ni ezbere bilenler yoruma \"biliyorum\" yazsın. 🤍"),
 ("s05-100-deve", "2026-12-26", "Peygamberimizin Dedesi Neden 100 Deve Kurban Etti?",
  "Abdülmuttalib bir oğlunu kurban etmeye söz vermişti. Kura, Abdullah'a çıktı.\n\nOn deveyle başladılar, onar onar artırdılar. Kura her defasında yine Abdullah'ı gösterdi. Peki yüz deve yetecek miydi?",
  "İbn Hişâm, es-Sîre", "#nuryolu #abdülmuttalib #peygamberimiz #siyer #islamtarihi",
  "peygamberimizin dedesi, abdülmuttalib, abdullah, 100 deve, adak, siyer, islam tarihi, nur yolu", "Kuranın yüzüncü devede döneceğini tahmin etmiş miydiniz? 🤍"),
 ("s06-kayip-zemzem", "2026-12-27", "Zemzem Kuyusu Yüzyıllarca Neden Kayıptı?",
  "Zemzem kuyusu kapatıldı ve yeri zamanla unutuldu.\n\nYüzyıllar sonra Abdülmuttalib bir rüya gördü, kazmayı eline aldı. Kureyş itiraz etti, o vazgeçmedi. Ve bir gün kazmanın ucu eski taşlara çarptı.",
  "İbn Hişâm, es-Sîre", "#nuryolu #zemzem #mekke #siyer #islamtarihi",
  "zemzem kuyusu, zemzem, abdülmuttalib, cürhümlüler, mekke, siyer, islam tarihi, nur yolu", "Zemzem içmek nasip oldu mu? 🤍"),
 ("s07-360-put", "2026-12-28", "360 Put Vardı: Kâbe Kimin İçin Yapıldı?",
  "Kâbe'nin çevresinde bir zamanlar üç yüz altmış put vardı.\n\nPeki bu ev en başta kimin için yapılmıştı? Cevap, Hz. İbrahim ile oğlu Hz. İsmail'in duasında: \"Ey Rabbimiz! Bizden kabul buyur.\"",
  "Bakara Sûresi, 127; Buhârî, 4287", "#nuryolu #kabe #hzibrahim #kuran #islamtarihi",
  "kabe, kabedeki putlar, 360 put, hz ibrahim, hz ismail, bakara 127, dua, islam tarihi, nur yolu", "Bu duayı bugün kimin için edersiniz? 🤍"),
 ("s08-zemzem", "2026-12-29", "Hz. Hacer Safa ile Merve Arasında Neden Koştu?",
  "Bir anne, susuz kalan bebeği için iki tepe arasında yedi kez gidip geldi.\n\nBugün hac ve umrede yapılan sa'y, Hz. Hacer'in tevekkül ve gayretle dolu bu koşusunun hatırasıdır. Ve o vadide Zemzem fışkırdı.",
  "Buhârî, 3364", "#nuryolu #hzhacer #zemzem #umre #islamtarihi",
  "hz hacer, zemzem, safa merve, say, umre, hac, hz ismail, hz ibrahim, islam tarihi, nur yolu", "Bu videoyu bir anneye gönderin. 🤍"),
]


def kare(ad):
    return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", K + f"final/{ad}.mp4"], capture_output=True, text=True, check=True).stdout.strip().strip(","))


def yaz(V, bolum, md_ad, ilk, bag, plana=True):
    """yükleme paketini (md) yazar; plana=True ise plan.json'a da ekler (paylas.yml live onu Buffer'a sokar)"""
    f = K + "paylasim/plan.json"
    plan = [p for p in json.load(open(f, encoding="utf-8")) if p["dosya"] not in {v[0] + ".mp4" for v in V}]
    md = [f"# Nur Yolu — {bolum}. bölüm Shorts'ları: YouTube yükleme paketi", "", "YouTube: Studio'dan elle planlanır, 20:00. TikTok telefondan ya da TikTok Studio'dan elle (tanitim/tiktok-elle.md). Instagram 20:30 Buffer'dan otomatik.",
          f"Her videoda aynı: İlgili video = {bolum}. bölüm · Kapak = videonun son karesi · Kitle: çocuklara özel değil · Kategori: Eğitim · Yapay zekâ içeriği: Evet", ""]
    for i, (ad, gun, baslik, metin, kaynak, et, yet, yorum) in enumerate(V, ilk):
        assert len(baslik) <= 60 and len(yet) <= 500, (ad, len(baslik))
        gun, saat = (gun + "T20:00").split("T")[:2]; ig = "20:30" if saat == "20:00" else saat[:3] + "30"  # gün "2027-01-02T10:00" gibi saatli verilebilir
        d = date.fromisoformat(gun)
        if plana: plan.append({"dosya": ad + ".mp4", "instagram": f"{gun}T{ig}:00+03:00", "baslik": baslik, "kapak_ms": round((kare(ad) - 15) / 30 * 1000),
                     "metin": f"{metin.replace('Devamı 2. bölümde.', "Devamı YouTube'da: Nur Yolu, 2. bölüm.")}\n\nKaynak: {kaynak}\n{ORTAK}\n\n{et}",
                     "metin_yt": f"{metin}\n\n{bag}\nKaynak: {kaynak}\n{ORTAK}\n\n{et} #shorts"})
        md += [f"## {i}. {baslik}", "", f"**Gün:** {d.day} {AY[d.month]} {d.year} {GUN[d.weekday()]}, {saat}", "", "Başlık", "```", baslik, "```", "Açıklama", "```", metin, "",
               bag, f"Kaynak: {kaynak}", ORTAK, "", et + " #shorts", "```", "Etiketler", "```", yet, "```", "Sabit yorum", "```", yorum, "```", ""]
    plan.sort(key=lambda p: p["instagram"])  # Buffer 10 sınırına takılınca en yakın günler önce girsin
    if plana: json.dump(plan, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(K + md_ad, "w", encoding="utf-8").write("\n".join(md))
    print(*[(p["dosya"], p["instagram"], p["kapak_ms"], len(p["metin"])) for p in plan], sep="\n")


if __name__ == "__main__":
    yaz(V, 1, "tanitim/shorts-b1-yukleme.md", 2, BAG)
