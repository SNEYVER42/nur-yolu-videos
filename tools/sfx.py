#!/usr/bin/env python3
"""Ses efekti kütüphanesi üretici (ElevenLabs sound-generation).

Kullanım:
  python3 tools/sfx.py sfx/kutuphane.json          # eksik efektleri üretir -> ses-kutuphanesi/<ad>.mp3
  python3 tools/sfx.py sfx/kutuphane.json --kuru   # API çağırmaz; üretilecekleri ve tahmini krediyi yazar

sfx/<liste>.json: {"efektler": [{"ad": "fil_bogurmesi", "metin": "...", "sure": 3, "dongu": false}, ...]}
"sure" verilmezse süreyi model seçer (API: üretim başı ~100 kredi). Var olan dosya yeniden üretilmez.
Kütüphane ileriki videolarda da kullanılır; liste: ses-kutuphanesi/liste.json.
"""
import json, os, sys, urllib.request, urllib.error

URL = "https://api.elevenlabs.io/v1/sound-generation"
KLASOR = "ses-kutuphanesi"


def kredi(e):
    return int(e["sure"] * 40) if e.get("sure") else 100  # shortcut: belgelerdeki en yüksek oran, tahmin


def main():
    a = sys.argv[1:]
    liste = json.load(open(a[0], encoding="utf-8"))["efektler"]
    os.makedirs(KLASOR, exist_ok=True)
    eksik = [e for e in liste if not os.path.exists(os.path.join(KLASOR, e["ad"] + ".mp3"))]
    print(f"{len(eksik)} efekt üretilecek, tahmini ≤ {sum(map(kredi, eksik))} kredi")
    if "--kuru" in a:
        return
    key = os.environ["ELEVEN_API_KEY"]
    for e in eksik:
        body = {"text": e["metin"], "prompt_influence": e.get("etki", 0.5), "model_id": "eleven_text_to_sound_v2"}
        if e.get("sure"):
            body["duration_seconds"] = e["sure"]
        if e.get("dongu"):
            body["loop"] = True
        req = urllib.request.Request(URL, json.dumps(body).encode(), {"xi-api-key": key, "Content-Type": "application/json"})
        try:
            data = urllib.request.urlopen(req, timeout=180).read()
        except urllib.error.HTTPError as h:
            raise SystemExit(f"{e['ad']}: ElevenLabs hata {h.code}: {h.read().decode()[:300]}")
        open(os.path.join(KLASOR, e["ad"] + ".mp3"), "wb").write(data)
        print("tamam", e["ad"], len(data) // 1024, "KB", flush=True)
    idx = os.path.join(KLASOR, "liste.json")
    eski = json.load(open(idx, encoding="utf-8")) if os.path.exists(idx) else {}
    eski.update({e["ad"]: e["metin"] for e in liste if os.path.exists(os.path.join(KLASOR, e["ad"] + ".mp3"))})
    json.dump(eski, open(idx, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
