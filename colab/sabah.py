#!/usr/bin/env python3
"""Colab'da 10 sabah Shorts'u: görselleri GPU'da x2 netleştir, ses üret, render et, sesleri dala, videoları Release'e gönder.
Çalıştırma (Colab, depo kökünde): python3 colab/sabah.py   (ortam: GH_TOKEN, ELEVEN_API_KEY)"""
import glob, os, shutil, subprocess, sys, json, urllib.request
import cv2, numpy as np, torch
from spandrel import ModelLoader

ADLAR = sorted(os.path.basename(d) for d in glob.glob("shorts/sabah-s[0-9][0-9]-*"))
assert len(ADLAR) == 10, ADLAR
if os.environ.get("SADECE"): ADLAR = [a for a in ADLAR if a.split("-")[1] in os.environ["SADECE"].split(",")]  # yalnız düzeltilenleri yeniden çıkar
TOK = os.environ["GH_TOKEN"]  # ELEVEN_API_KEY yalnız ses_url.txt yoksa gerekir
DEPO = "SNEYVER42/nur-yolu-videos"
sh = lambda c: subprocess.run(c, shell=True, check=True)

# 1) Netleştir: 756x1344 -> 1512x2688 (render 1440x2560), aynı adla PNG üstüne yazılır
if not os.path.exists("/tmp/esrgan.pth"):
    sh("curl -sSfL -o /tmp/esrgan.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth")
dev = "cuda" if torch.cuda.is_available() else "cpu"
m = ModelLoader().load_from_file("/tmp/esrgan.pth").model.eval().to(dev)
for f in sorted(glob.glob("shorts/sabah-s*/gorsel/s*.png")):
    img = cv2.imread(f)
    if img.shape[1] >= 1440: continue
    t = torch.from_numpy(img[:, :, ::-1].copy()).permute(2, 0, 1).float().div(255).unsqueeze(0).to(dev)
    with torch.no_grad(): o = m(t)
    cv2.imwrite(f, (o[0].clamp(0, 1).permute(1, 2, 0).cpu().numpy()[:, :, ::-1] * 255).round().astype(np.uint8))
    print("net", f, flush=True)

def kes(k):
    """döngü: ses 'Çünkü…'de biter, sessiz kuyruk yok, son sahne açılış karesine varır; başa sarınca kesinti hissedilmez"""
    j = json.load(open(f"{k}/ses.json")); w = j["words"]
    e = [n for n, x in enumerate(w) if x["text"].endswith(("…", "..."))]
    # 29.12: her videonun kendi bağlayıcısı ("Unutma… bu sabah…"): sondan bir önceki üç noktalı kelimede kes
    c = [e[-2]] if len(e) >= 2 else [n for n, x in enumerate(w) if x["text"].startswith("Çünkü")]
    if not c: return
    i = c[-1]
    if not os.path.exists(f"{k}/ses_ham.mp3"): shutil.copy(f"{k}/ses.mp3", f"{k}/ses_ham.mp3")
    BOS = 0.10  # Gemini denetimi: 200 ms "bitti" sinyali veriyor, 60 ms akıyor
    kes_ = w[i]["end"] + 0.07  # "ü"nün kuyruğu kesilmesin; sonraki kelime ~0.08 sn sonra başlıyor
    # sabit, çok kısık oda sesi: geçişte ölü sessizlik olmasın (müzik değil)
    sh(f"ffmpeg -v error -y -t {kes_:.2f} -i {k}/ses_ham.mp3 -f lavfi -i anoisesrc=c=pink:a=0.006:r=44100 "
       f"-filter_complex \"[0:a]aresample=44100,afade=t=in:d=0.02,afade=t=out:st={kes_-0.025:.3f}:d=0.025,apad=pad_dur={BOS}[v];"
       f"[1:a]lowpass=f=3000[n];[v][n]amix=inputs=2:duration=first:normalize=0\" {k}/ses.mp3")
    if w[i]["text"].startswith("Çünkü"): w[i]["text"] = "Çünkü..."
    j["words"] = w[:i + 1]
    json.dump(j, open(f"{k}/ses.json", "w"), ensure_ascii=False, indent=0)
    son = kes_ + BOS
    p = json.load(open(f"{k}/sahneler.json")); ilk, sonr = p["sahneler"][0], p["sahneler"][-1]
    p["kuyruk"] = 0.0
    sonr.update({"dosya": ilk["dosya"], "f0": ilk.get("f1", [.5, .5]), "f1": ilk.get("f0", [.5, .5]),
                 "z": [ilk.get("z", [1, 1.05])[1], ilk.get("z", [1, 1.05])[0]]})  # açılış hareketinin tersi: son kare = ilk kare
    y0 = [x for x in p["sahneler"] if x["parca"] == sonr["parca"]]
    yoruma = max(x["start"] for x in j["words"] if x["text"].startswith("Yoruma"))
    an = son - (yoruma - 0.1) - 1.2  # başlık geçişten önce tam görünür olsun
    sonr["yazi"] = [dict(y, an=round(an, 2)) for y in ilk.get("yazi", [])]  # açılış başlığı son yarım saniyede belirir
    json.dump(p, open(f"{k}/sahneler.json", "w"), ensure_ascii=False, indent=1)
    print("döngü", k, round(son, 2), flush=True)


# 2) Ses + 3) render
for ad in ADLAR:
    k = f"shorts/{ad}"
    if os.environ.get("YENI_SES"):  # ses yeniden üretildi (ses_url.txt yeni): eski ses ve kesilmemiş kopyası atılır
        for x in ("ses.mp3", "ses_ham.mp3"):
            if os.path.exists(f"{k}/{x}"): os.remove(f"{k}/{x}")
    if not os.path.exists(f"{k}/ses.mp3"):
        if os.path.exists(f"{k}/ses_url.txt"):  # ses Claude'un ElevenLabs bağlantısında üretildi, ses.json hazır
            u1, u2 = open(f"{k}/ses_url.txt").read().split()[:2]
            sh(f"curl -sSfL -o {k}/ses.mp3 '{u1}' || curl -sSfL -o {k}/ses.mp3 '{u2}'")
        else: sh(f"python3 tools/tts.py tts/{ad}.json")
    if os.environ.get("KES"): kes(k)
    sh(f"python3 tools/dikey.py shorts/{ad}")

# 4) Sesleri dala gönder (yeniden üretilmesin, kredi gitmesin) [skip ci]: GitHub işleri tetiklenmez
sh('git config user.name colab-bot; git config user.email colab-bot@users.noreply.github.com')
sh('git add shorts/sabah-s*/ses.mp3 shorts/sabah-s*/ses.json && git commit -qm "sabah ses (Colab) [skip ci]" && git push -q origin colab-sabah || true')

# 5) Videoları Release'e yükle: shorts-<ad>/<ad>.mp4
def api(url, data=None, ctype="application/json", method=None):
    r = urllib.request.Request(url, data=data, method=method, headers={"Authorization": f"token {TOK}", "Content-Type": ctype, "Accept": "application/vnd.github+json"})
    try: b = urllib.request.urlopen(r).read(); return json.loads(b) if b else {}
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
for ad in ADLAR:
    tag = f"shorts-{ad}"
    rel = api(f"https://api.github.com/repos/{DEPO}/releases/tags/{tag}") or api(f"https://api.github.com/repos/{DEPO}/releases", json.dumps({"tag_name": tag, "name": tag, "body": "sabah shorts (Colab)", "target_commitish": "colab-sabah"}).encode())
    for a in rel.get("assets", []):
        if a["name"] == f"{ad}.mp4": api(a["url"], method="DELETE")
    mp4 = f"shorts/{ad}/cikti/{ad}.mp4"
    api(rel["upload_url"].split("{")[0] + f"?name={ad}.mp4", open(mp4, "rb").read(), "video/mp4")
    print("yüklendi", tag, flush=True)
print("BİTTİ")
