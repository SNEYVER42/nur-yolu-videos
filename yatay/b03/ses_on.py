"""Seslendirmenin başına 0,5 sn sessizlik ekler (videolar doğrudan sesle başlamaz). Bir kez çalışır: ses.mp3 + ses.json yerinde değişir."""
import json, os, subprocess
K = os.path.dirname(os.path.abspath(__file__)); ON = 0.5
d = json.load(open(f"{K}/ses.json"))
assert d["words"][0]["start"] < 0.5, "zaten kaydırılmış"
for w in d["words"]:
    w["start"] = round(w["start"] + ON, 3); w["end"] = round(w["end"] + ON, 3)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{K}/ses.mp3", "-af", f"adelay={int(ON*1000)}:all=1", "-b:a", "192k", "/tmp/ses_on.mp3"], check=True)
os.replace("/tmp/ses_on.mp3", f"{K}/ses.mp3"); json.dump(d, open(f"{K}/ses.json", "w"), ensure_ascii=False)
print("ok")
