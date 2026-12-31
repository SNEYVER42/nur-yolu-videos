#!/usr/bin/env python3
"""9–16 Ocak 2027 Shorts'ları: Studio'ya yüklenecek renkli .ytt (tr, ar, id, fr) + dil başına başlık/açıklama.
Altyazı gömülü yazının hemen üstünde durur (üstteki başlığa ve âyet kartına binmesin). Türkçe satırlar kelime zamanlarından bölünür; ceviri_*.txt satırları onlarla birebir sırada.
Kullanım (depo kökünde): python3 tanitim/shorts-ocak-diller/uret.py -> <ad>/<dil>.ytt + diller.json"""
import json, os, re, html, glob, subprocess
D = os.path.dirname(os.path.abspath(__file__)) + "/"
SARI = {"tr": r"Allah|Efendimiz|Âmin|Rabb", "ar": r"الله|لله|اللهم|بالله|النبي|آمين|رب", "id": r"Allah|Nabi|Rasulullah|Amin|Rabb", "fr": r"Allah|Prophète|Amine|Seigneur"}
YZ = {"ar": "أُعدّت الصور والصوت بمساعدة الذكاء الاصطناعي.", "id": "Gambar dan suara dibuat dengan bantuan kecerdasan buatan.", "fr": "Images et voix réalisées avec l'aide de l'intelligence artificielle."}
KAY = {"ar": "المصدر: ", "id": "Sumber: ", "fr": "Source : "}
TAM = {"ar": "القصة كاملة (بالتركية مع ترجمة): ", "id": "Kisah lengkapnya (bahasa Turki, ada takarir): ", "fr": "L'histoire complète (en turc, sous-titrée) : "}
AD = {"Buhârî": ("البخاري", "Bukhari", "Boukhari"), "Müslim, Îmân": ("مسلم، الإيمان", "Muslim, Iman", "Mouslim, Iman"), "Müslim": ("مسلم", "Muslim", "Mouslim"),
      "Tirmizî": ("الترمذي", "Tirmidzi", "Tirmidhi"), "Ebû Dâvûd, Libâs": ("أبو داود، اللباس", "Abu Dawud, Libas", "Abou Dawoud, Libas"), "Ebû Dâvûd": ("أبو داود", "Abu Dawud", "Abou Dawoud"),
      "İbn Mâce": ("ابن ماجه", "Ibnu Majah", "Ibn Majah"), "İbn Hişâm, es-Sîre": ("ابن هشام، السيرة", "Ibnu Hisyam, as-Sirah", "Ibn Hicham, as-Sira"),
      "TDV İslâm Ansiklopedisi, Bilâl-i Habeşî": ("موسوعة TDV الإسلامية، بلال الحبشي", "Ensiklopedia Islam TDV, Bilal", "Encyclopédie de l'islam TDV, Bilal"),
      "Bakara Sûresi": ("سورة البقرة", "Surah Al-Baqarah", "Sourate al-Baqara"), "Saff Sûresi": ("سورة الصف", "Surah As-Saff", "Sourate as-Saff"),
      "Enbiyâ Sûresi": ("سورة الأنبياء", "Surah Al-Anbiya", "Sourate al-Anbiya"), "Sâd Sûresi": ("سورة ص", "Surah Shad", "Sourate Sad"),
      "Âl-i İmrân Sûresi": ("سورة آل عمران", "Surah Ali 'Imran", "Sourate Al 'Imran"), " ve ": (" و", " dan ", " et ")}
DIL = ["ar", "id", "fr"]


def satirlar(ad):
    k = f"shorts/{ad}/"; f = k + ("ses.json" if os.path.exists(k + "ses.json") else "ses_tam.json")
    w = [x for x in json.load(open(f, encoding="utf-8"))["words"] if x.get("type", "word") == "word"]
    sure = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"final/{ad}.mp4"], text=True))
    u = [i for i, x in enumerate(w) if x["text"].endswith("…")]
    if f.endswith("tam.json") and len(u) > 1: w = w[:u[-2] + 1]  # videonun sesi burada kesilir (tools/hareket.py ses_kes)
    L, c = [], []
    for x in w:
        c.append(x); t = x["text"]
        if (t[-1] in ".?!:…" or t[-2:] in ('."', '?"', '!"')) and t != "Hz." or len(c) >= 11 and t[-1] in ",;": L.append(c); c = []
    if c: L.append(c)
    M = []
    for c in L:
        b = " ".join(y["text"] for y in c); a = c[0]["start"]
        if M and len(M[-1][1]) + len(b) < 62 and min(len(b), len(M[-1][1])) < 24 and M[-1][1][-1] != ":": M[-1][1] += " " + b
        else: M.append([a, b])
    M[0][0] = 0.0
    return M, min(sure, w[-1]["end"] + .3)


def ytt(bas, son, sat, dil):
    o = ['<?xml version="1.0" encoding="utf-8"?><timedtext format="3"><head>',
         '<pen id="1" b="1" fc="#FFFFFF" fo="254" bc="#000000" bo="150" et="3" ec="#000000"/>', '<pen id="2" b="1" fc="#FFD400" fo="254" bc="#000000" bo="150" et="3" ec="#000000"/>',
         '<wp id="1" ap="7" ah="50" av="67"/></head><body>']
    for i, s in enumerate(sat):
        t0, t1 = bas[i], bas[i + 1] if i + 1 < len(bas) else son
        assert t1 - t0 > .2, (s, t0, t1)
        o.append(f'<p t="{int(t0 * 1000)}" d="{int((t1 - t0) * 1000) - 40}" wp="1">' + "".join(f'<s p="{2 if re.search(SARI[dil], w) else 1}">{html.escape(w)} </s>' for w in s.split()) + "</p>")
    return "\n".join(o + ["</body></timedtext>"])


C = {}
for f in sorted(glob.glob(D + "ceviri_*.txt")):
    for s in open(f, encoding="utf-8").read().splitlines():
        if s[:1] == "@": v = C.setdefault(s[1:], {})
        elif s[:1] == "#": k, b, a = s[1:].split("|"); v[k] = {"baslik": b, "aciklama": a, "sat": []}; cur = v[k]["sat"]
        elif s.strip(): cur.append(s.strip())
J = {}
for v in json.load(open("tanitim/studio-s11-s35.json", encoding="utf-8")):
    ad = v["ad"]; M, son = satirlar(ad); bas = [a for a, _ in M]; os.makedirs(D + ad, exist_ok=True); J[ad] = {}
    open(f"{D}{ad}/tr.ytt", "w", encoding="utf-8").write(ytt(bas, son, [b for _, b in M], "tr"))
    kay = re.search(r"Kaynak: (.*)", v["a"])[1]; url = re.search(r"https://youtu\.be/\S+", v["a"])
    for n, k in enumerate(DIL):
        c = C[ad][k]; assert len(c["sat"]) == len(M), (ad, k, len(c["sat"]), len(M))
        assert len(c["baslik"]) <= 100, c["baslik"]
        open(f"{D}{ad}/{k}.ytt", "w", encoding="utf-8").write(ytt(bas, son, c["sat"], k))
        q = kay
        for a, b in AD.items(): q = q.replace(a, b[n])
        assert not re.search(r"[ıİğşŞâîû]", q), q
        J[ad][k] = {"baslik": c["baslik"], "aciklama": c["aciklama"] + (f"\n\n{TAM[k]}{url[0]}" if url else "") + f"\n\n{KAY[k]}{q}\n{YZ[k]}"}
json.dump(J, open(D + "diller.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(J), "video", sum(map(len, J.values())), "çeviri, tr dahil", len(glob.glob(D + "*/*.ytt")), "altyazı")
