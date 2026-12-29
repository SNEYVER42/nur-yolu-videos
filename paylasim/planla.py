"""Nur Yolu: paylasim/plan.json'daki saatleri Buffer'a (Instagram + TikTok + YouTube) planlar.
YouTube'a yalnız Shorts girer: plan satırında "youtube" saati ve "baslik" olmalı (metin_yt yoksa metin). MODE=dry yazar, MODE=live planlar.
Buffer'da zaten olan videoyu ikinci kez planlamaz. Her gönderide yapay zekâ etiketi açıktır."""
import json, os, sys, urllib.request, urllib.error
from datetime import datetime, timedelta, timezone
CANLI = os.environ.get("MODE") == "live"
RAW = "https://raw.githubusercontent.com/SNEYVER42/nur-yolu-videos/main/final/"
META = {"instagram": {"instagram": {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}},
        "tiktok": {"tiktok": {"isAiGenerated": True}},
        "youtube": {"youtube": {"type": "short", "categoryId": "27", "privacy": "public", "madeForKids": False, "isAiGenerated": True}}}

def gql(q, v=None):
    r = urllib.request.Request("https://api.buffer.com", json.dumps({"query": q, "variables": v or {}}).encode(),
        {"Authorization": "Bearer " + os.environ["T"].strip(), "Content-Type": "application/json", "User-Agent": "nur-yolu"})
    try: d = json.load(urllib.request.urlopen(r, timeout=90))
    except urllib.error.HTTPError as e: sys.exit(f"HATA HTTP {e.code} {e.read().decode()[:600]}")
    if d.get("errors"): sys.exit("HATA " + json.dumps(d["errors"], ensure_ascii=False)[:900])
    return d["data"]

org, = gql("{account{organizations{id}}}")["account"]["organizations"]
org = org["id"]
kanallar = gql("query($o:OrganizationId!){channels(input:{organizationId:$o}){id service name displayName}}", {"o": org})["channels"]
kanal = {c["service"]: c["id"] for c in kanallar}
print("SONUC hesaplar", [(c["service"], c["name"], c["displayName"]) for c in kanallar])

ONBELLEK, TASINAN = {}, set()

def gonderiler(c):  # kanal başına tek istek (Buffer istek sınırı); yeni gönderiden sonra önbellek silinir
    if c not in ONBELLEK: ONBELLEK[c] = cek(c)
    return ONBELLEK[c]

def cek(c):  # shortcut: ilk 100 gönderi, kanal 100'ü geçince sayfalama ekle
    d = gql("query($o:OrganizationId!,$c:[ChannelId!]){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[scheduled,sending,sent,draft,error]},sort:[{field:dueAt,direction:desc}]},first:100){edges{node{id status dueAt text externalLink assets{source}}}}}", {"o": org, "c": [c]})
    return [e["node"] for e in d["posts"]["edges"]]

def var(c, ad): return [p for p in gonderiler(c) if any((a.get("source") or "").endswith("/" + ad) for a in p["assets"] or [])]

def gonder(is_, tip, ek, svc, v, zaman):
    meta = json.loads(json.dumps(META[svc]))
    if svc == "youtube": meta["youtube"]["title"] = v["baslik"]
    r = gql("mutation($i:%s!){%s(input:$i){__typename ... on MutationError{message}}}" % (tip, is_), {"i": {**ek,
        "schedulingType": "automatic", "mode": "customScheduled", "dueAt": zaman.isoformat(), "text": v.get("metin_yt", v["metin"]) if svc == "youtube" else v["metin"],
        "assets": [{"video": {"url": RAW + v["dosya"], "metadata": {"thumbnailOffset": v["kapak_ms"]}}}], "metadata": meta}})
    print("SONUC yanıt", svc, r)

MODE = os.environ.get("MODE", "")
if MODE in ("youtube-sil", "tiktok-sil"):  # kullanıcı bunları elle paylaşıyor (YouTube 22.12.2026, TikTok 23.12.2026: Buffer'dan çıkan video 0 izlenme aldı)
    svc = MODE[:-4]
    for p in [p for p in cek(kanal[svc]) if p["status"] == "scheduled"]:
        print("SONUC siliniyor", svc, p["dueAt"], p["assets"][0]["source"].split("/")[-1], gql("mutation($i:DeletePostInput!){deletePost(input:$i){__typename ... on MutationError{message}}}", {"i": {"id": p["id"]}}))
    print("SONUC", svc, "kalan planlı:", [p["dueAt"] for p in cek(kanal[svc]) if p["status"] == "scheduled"])
    print("SONUC instagram planlı (dokunulmadı):", sorted(p["dueAt"] for p in cek(kanal["instagram"]) if p["status"] == "scheduled"))
    sys.exit()

for v in json.load(open("paylasim/plan.json", encoding="utf-8")):
    if v.get("elle"): continue  # kullanıcı Paylaşım Merkezi'nden elle paylaşır, Buffer'a girmez
    for svc in META:
        if svc not in v: continue
        c, zaman = kanal[svc], datetime.fromisoformat(v[svc])
        eski = [p for p in var(c, v["eski"]) if p["status"] == "scheduled"] if v.get("eski") else []
        if eski and not var(c, v["dosya"]):  # planlı gönderinin videosunu/metnini değiştir
            print("SONUC DEĞİŞECEK", svc, v["eski"], "->", v["dosya"])
            if CANLI:
                gonder("editPost", "EditPostInput", {"id": eski[0]["id"]}, svc, v, zaman); ONBELLEK.pop(c)
                print("SONUC Buffer'da", svc, [(p["status"], p["dueAt"], p["text"][:40]) for p in var(c, v["dosya"])], "eski kalan:", len(var(c, v["eski"])))
            continue
        kayan = [p for p in var(c, v["dosya"]) if p["status"] == "scheduled" and (svc in v.get("yenile", []) or datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")) != zaman)]  # "yenile": ["youtube"] = yalnız başlık/metin değiştiyse zorla güncelle, sonra satırdan sil
        if kayan:  # planlı gönderinin saatini plan.json'daki saate çek (yeni gönderi açmaz)
            print("SONUC SAAT DEĞİŞECEK", svc, v["dosya"], kayan[0]["dueAt"], "->", v[svc])
            if CANLI: gonder("editPost", "EditPostInput", {"id": kayan[0]["id"]}, svc, v, zaman); TASINAN.add(c)
            continue
        if var(c, v["dosya"]): print("SONUC zaten var", svc, v["dosya"], [(p["status"], p["dueAt"], p["externalLink"]) for p in var(c, v["dosya"])]); continue
        if zaman < datetime.now(timezone.utc) + timedelta(minutes=10): print("SONUC saat geçmiş, atlandı", svc, v["dosya"]); continue
        print("SONUC", "PLANLANIYOR" if CANLI else "DENEME", svc, v["dosya"], zaman)
        if not CANLI: continue
        gonder("createPost", "CreatePostInput", {"channelId": c, "needsApproval": False}, svc, v, zaman); ONBELLEK.pop(c)
        print("SONUC Buffer'da", svc, [(p["status"], p["dueAt"], p["text"][:40]) for p in var(c, v["dosya"])])

for svc, c in kanal.items():  # saati değişen kanalları tek istekle geri oku
    if c in TASINAN: print("SONUC son hali", svc, sorted((p["dueAt"], p["status"], p["assets"][0]["source"].split("/")[-1]) for p in cek(c) if p["status"] == "scheduled" and p["assets"]))
