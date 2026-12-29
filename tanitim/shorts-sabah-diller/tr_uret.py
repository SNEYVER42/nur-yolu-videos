#!/usr/bin/env python3
"""Sabah S02–S10: Türkçe renkli .ytt (uret.py ytt()) tts parçalarından ve ses.json kelime zamanlarından.
Son parça bağlayıcıda kesilir (colab/sabah.py kes() ile aynı yer). Kullanım: python3 tr_uret.py <ad> <video_süresi> ..."""
import json, sys, os, importlib.util
D = os.path.dirname(os.path.abspath(__file__)) + "/"; K = D + "../../"
sp = importlib.util.spec_from_file_location("u", D + "uret.py"); u = importlib.util.module_from_spec(sp); sp.loader.exec_module(u)
SARI = {"Efendimiz", "Allah", "Allah'ın", "Allah'tan", "Rabbinin", "sadaka", "sadaka.", "sadakadır.", "cennete", "namaz.", "namazıdır.",
        "amelin.", "ameli.", "ahlaktan", "terazide", "Terazide", "yarım", "Yarım", "hurma", "dal", "köpek", "Bismillâh", "gülümse.", "tebessüm."}
for ad, sure in zip(sys.argv[1::2], sys.argv[2::2]):
    w = json.load(open(f"{K}shorts/{ad}/ses.json", encoding="utf-8"))["words"]
    e = [n for n, x in enumerate(w) if x["text"].endswith(("…", "..."))]
    w = w[:e[-2] + 1]  # bağlayıcıda kes ("... yaz. Unutma…"), colab/sabah.py kes() ile aynı
    par, bas, cur = [], [], []
    for x in w:  # cümle sonunda ya da 9 kelimede yeni satır
        if not cur: bas.append(round(x["start"], 2))
        cur.append(x["text"])
        if x["text"][-1] in ".?!:…" or len(cur) >= 9: par.append(" ".join(cur)); cur = []
    if cur: par.append(" ".join(cur))
    bas[0] = 0.0
    open(f"{D}{ad}/tr.ytt", "w", encoding="utf-8").write(u.ytt(bas, float(sure), par, SARI)) if os.makedirs(D + ad, exist_ok=True) is None else None
    print(ad, len(par), "satır", par[-1][-30:])
