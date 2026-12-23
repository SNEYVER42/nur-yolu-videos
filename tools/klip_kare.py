#!/usr/bin/env python3
"""Dikey Shorts'taki Flow kliplerinin karelerini 9:16 kırpıp gorsel/x4/<ad>-0001.jpg… olarak yazar (render makinesinde, git'e konmaz; varsa dokunmaz).
Real-ESRGAN kullanılmaz: kare başına ~1,5 dk sürüyordu, Shorts süresinin neredeyse tamamı buydu.
Kullanım: python3 tools/klip_kare.py shorts/<ad>"""
import json, os, sys
import cv2
KOK, kl = os.path.dirname(os.path.dirname(os.path.abspath(__file__))), sys.argv[1]
for s in json.load(open(os.path.join(kl, "sahneler.json"), encoding="utf-8"))["sahneler"]:
    if s["tip"] != "klip":
        continue
    if os.path.exists(os.path.join(kl, s["dosya"] % s["kare"])):
        continue
    v = cv2.VideoCapture(os.path.join(KOK, s["kaynak"])); assert abs(v.get(cv2.CAP_PROP_FPS) - 30) < .1
    v.set(cv2.CAP_PROP_POS_FRAMES, round(s.get("ofset", 0) * 30)); cx, z, cy = s["kadraj"]
    for n in range(1, s["kare"] + 1):
        ok, im = v.read(); assert ok, (s["ad"], n)
        h, w = im.shape[:2]; ch = h / z; cw = ch * 9 / 16
        x, y = int(min(max(cx * w - cw / 2, 0), w - cw)), int(min(max(cy * h - ch / 2, 0), h - ch))
        cv2.imwrite(os.path.join(kl, s["dosya"] % n), cv2.resize(im[y:y + int(ch), x:x + int(cw)], (1440, 2560), interpolation=cv2.INTER_LANCZOS4), [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(s["ad"], s["kare"], "kare")
