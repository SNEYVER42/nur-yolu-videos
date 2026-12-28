#!/usr/bin/env python3
"""Nur Yolu ses üretici (ElevenLabs, kelime zamanlı).

Kullanım:
  python3 tools/tts.py tts/b01.json            # sesi üret -> yatay/<ad>/ses.mp3 + ses.json
  python3 tools/tts.py tts/b01.json --kuru     # API çağırmaz; parça sayısı ve tahmini kredi yazar

tts/<ad>.json:
{
  "ad": "b01",
  "model": "eleven_v4",                       # isteğe bağlı
  "parcalar": [
    {"ses": "anlatici", "metin": "Bir ordu ...", "bosluk": 0.6},
    {"ses": "anlatici", "metin": "Peygamber Efendimiz", "bosluk": 0.35},
    {"ses": "alinti",   "metin": "Allah, İsmail'in annesine ...", "bosluk": 0.35},
    {"ses": "anlatici", "metin": "diye buyurmuştur. ...", "bosluk": 0.6}
  ]
}
"bosluk": parçadan SONRA eklenecek sessizlik (sn). Varsayılan 0.45.
Üretilen her parça yatay/<ad>/ses_parca/ altında saklanır; tekrar çalıştırmada metni değişmeyen parça
yeniden üretilmez (kredi harcamaz, "tek take" korunur).
"""
import base64, hashlib, json, os, subprocess, sys, tempfile, urllib.request, urllib.error, wave
import glob, shutil

SESLER = {"anlatici": "9IVUOktoy2pc7WdsXQgd", "alinti": "J17lijyP1BHYcM7ld0Rg"}
SR = 44100


def kelimelere(al, kayma):
    """ElevenLabs karakter hizalamasını kelime listesine çevirir; zamanlara kayma ekler."""
    ch, bas, son = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    out, cur, t0, t1 = [], "", None, None
    for c, s, e in zip(ch, bas, son):
        if c.isspace():
            if cur:
                out.append({"text": cur, "start": round(t0 + kayma, 3), "end": round(t1 + kayma, 3), "type": "word"})
            cur, t0 = "", None
            continue
        if t0 is None:
            t0 = s
        cur += c
        t1 = e
    if cur:
        out.append({"text": cur, "start": round(t0 + kayma, 3), "end": round(t1 + kayma, 3), "type": "word"})
    return out


def iste(ses_id, metin, model, ayar, anahtar):
    govde = {"text": metin, "model_id": model}
    if ayar:
        govde["voice_settings"] = ayar
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{ses_id}/with-timestamps?output_format=mp3_44100_192",
        data=json.dumps(govde).encode(), method="POST",
        headers={"xi-api-key": anahtar, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs hata {e.code}: {e.read().decode()[:500]}")


def sure(yol):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", yol],
                       capture_output=True, text=True, check=True)
    return float(o.stdout.strip())


def wav_yap(mp3, wav):
    """mp3'ü mono 44.1k wav'a açar; gerçek süreyi örnek sayısından döndürür (mp3 dolgu kaymasını önler)."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", str(SR), wav], check=True)
    with wave.open(wav) as w:
        return w.getnframes() / SR


def karma(p, model):
    return hashlib.sha1(f'{p["ses"]}|{model}|{p["metin"]}|{json.dumps(p.get("ayar"), sort_keys=True)}'.encode()).hexdigest()[:10]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    is_ = json.load(open(sys.argv[1], encoding="utf-8"))
    ad, model = is_["ad"], is_.get("model", "eleven_v4")
    parcalar = is_["parcalar"]
    for i, p in enumerate(parcalar):
        assert p.get("ses") in SESLER or len(p.get("ses", "")) == 20, f"parça {i}: ses 'anlatici', 'alinti' ya da ElevenLabs ses kimliği olmalı"
        assert p.get("metin", "").strip(), f"parça {i}: metin boş"
    toplam = sum(len(p["metin"]) for p in parcalar)
    print(f"{ad}: {len(parcalar)} parça, {toplam} karakter (≈ {toplam} kredi, model {model})")
    pdir_ = os.path.join(is_.get("klasor", os.path.join("yatay", ad)), "ses_parca")
    yeni = [p for p in parcalar if not glob.glob(os.path.join(pdir_, "*_" + karma(p, model) + ".mp3"))]
    print(f"yeni üretilecek: {len(yeni)} parça, ≈ {sum(len(p['metin']) for p in yeni)} kredi")
    if "--kuru" in sys.argv:
        return

    ak = "ELEVEN_API_KEY2" if is_.get("hesap") == 2 else "ELEVEN_API_KEY"  # 2: yabancı dil dublajı hesabı
    anahtar = os.environ.get(ak) or sys.exit(f"{ak} yok")
    klasor = is_.get("klasor", os.path.join("yatay", ad))  # Shorts: "shorts/<ad>"
    pdir = os.path.join(klasor, "ses_parca")
    os.makedirs(pdir, exist_ok=True)

    tmp = tempfile.mkdtemp()
    liste, kelime, t = [], [], 0.0
    for i, p in enumerate(parcalar):
        anah = karma(p, model)
        mp3, js = os.path.join(pdir, f"{i:03d}_{anah}.mp3"), os.path.join(pdir, f"{i:03d}_{anah}.json")
        for yol in (mp3, js):  # araya parça girince numara kayar: aynı metnin eski sesini yeni numarayla kullan (kredi harcama)
            eski = [] if os.path.exists(yol) else sorted(glob.glob(os.path.join(pdir, f"*_{anah}{os.path.splitext(yol)[1]}")))
            if eski:
                shutil.copy(eski[0], yol)
        if not (os.path.exists(mp3) and os.path.exists(js)):
            print(f"  üret {i:03d} [{p['ses']}] {p['metin'][:50]}…")
            r = iste(SESLER.get(p["ses"], p["ses"]), p["metin"], model, p.get("ayar") or is_.get("ayar"), anahtar)
            open(mp3, "wb").write(base64.b64decode(r["audio_base64"]))
            json.dump(r.get("alignment") or r.get("normalized_alignment"), open(js, "w"), ensure_ascii=False)
        else:
            print(f"  hazır {i:03d}")
        kelime += kelimelere(json.load(open(js)), t)
        bos = float(p.get("bosluk", 0.45))
        wav = os.path.join(tmp, f"{i:03d}.wav")
        d = wav_yap(mp3, wav)
        liste.append((wav, bos))
        t += d + bos

    gecerli = {f"{i:03d}_{karma(p, model)}{u}" for i, p in enumerate(parcalar) for u in (".mp3", ".json")}
    for f in os.listdir(pdir):  # metni değişen parçanın eski sesi kalırsa parça sayısı kayar
        if f not in gecerli:
            os.remove(os.path.join(pdir, f))

    # birleştir: her parça + ardından sessizlik
    girdi, filtre = [], []
    for k, (wav, bos) in enumerate(liste):
        girdi += ["-i", wav]
        filtre.append(f"[{k}:a]apad=pad_dur={bos}[a{k}]")
    filtre.append("".join(f"[a{k}]" for k in range(len(liste))) + f"concat=n={len(liste)}:v=0:a=1[o]")
    cikti = os.path.join(klasor, "ses.mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *girdi, "-filter_complex", ";".join(filtre),
                    "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "192k", cikti], check=True)
    json.dump({"words": kelime}, open(os.path.join(klasor, "ses.json"), "w"), ensure_ascii=False, indent=0)
    gercek = sure(cikti)
    print(f"tamam: {cikti} {gercek:.1f} sn, {len(kelime)} kelime (hesaplanan {t:.1f} sn)")
    assert abs(gercek - t) < 0.3, "birleşik süre ile kelime zamanları uyuşmuyor"


if __name__ == "__main__":
    main()
