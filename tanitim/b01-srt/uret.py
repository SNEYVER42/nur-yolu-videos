"""1. bölüm: ceviri.txt (bitiş karesi|AR|ID|UR) + Türkçe SRT zamanlarından 3 dilin SRT'si. python3 tanitim/b01-srt/uret.py"""
import os, re
H = os.path.dirname(os.path.abspath(__file__)) + "/"
b = [x.split("\n") for x in open(H + "../../yatay/b01/cikti/nur_yolu_b01.tr.srt", encoding="utf-8").read().strip().split("\n\n")]
z = [x[1].split(" --> ") for x in b]; s = [l.split("|") for l in open(H + "ceviri.txt", encoding="utf-8").read().strip().split("\n")]
ends = [int(l[0]) for l in s]; assert ends == sorted(set(ends)) and ends[-1] == len(z) == 251 and all(len(l) == 4 and all(l) for l in s)
for k, dil in enumerate(("ar", "id", "ur"), 1):
    out = []; ilk = 1
    for i, l in enumerate(s, 1): out.append(f"{i}\n{z[ilk-1][0]} --> {z[int(l[0])-1][1]}\n{l[k].strip()}\n"); ilk = int(l[0]) + 1
    open(f"{H}nur_yolu_b01.{dil}.srt", "w", encoding="utf-8").write("\n".join(out))
print(len(s), "kare")
