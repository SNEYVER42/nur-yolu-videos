"""Sabah Shorts: 10 bölümün tts/<ad>.json + shorts/<ad>/sahneler.json + görsellerini kurar.
python3 shorts/sabah/yap.py <gemini zip klasörü (s01..s10 alt klasörleri)>"""
import json, os, shutil, sys, glob
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SON = "En doğrusunu Allah celle celâlühû bilir."
# her bölüm: (klasör adı, başlık 2 satır, kaynak, [8 parça: görsel i ile aynı sırada])
B = [
("sabah-s01-ayetelkursi", ("BAŞINDA", "BİR BEKÇİ"), "Buhârî, 2311", [
 "Bu gece sabaha kadar başında bir bekçi durabilir. Ama önce bir hırsızı dinlemen gerek.",
 "Ebû Hüreyre zekât hurmalarını bekliyordu.",
 "Üç gece üst üste bir hırsız yakaladı.",
 "Üçüncü gece hırsız dedi ki: Bırak beni, sana bir şey öğreteyim. Yatağına girince Âyetelkürsî'yi oku. Sabaha kadar Allah'tan bir bekçi başında durur.",
 "Efendimiz bunu duyunca buyurdu: Kendisi yalancı, ama sana doğru söylemiş. O şeytandı.",
 "Peki sen bu gece başına kimi bırakacaksın? Yatmadan Âyetelkürsî'yi oku.",
 SON, "Yoruma Âmin yaz. Çünkü bu gece de..."]),
("sabah-s02-sabah-duasi", ("ÜÇ KEZ", "SÖYLE"), "Ebû Dâvûd, 5088 · Tirmizî, 3388", [
 "Bu sabah üç kez söyleyeceğin bir cümle var. Akşama kadar seninle.",
 "Efendimiz buyurdu: Kim sabah ve akşam üç kez şunu söylerse, ona hiçbir şey zarar vermez.",
 "Bismillâhillezî lâ yedurru maʿasmihî şey'ün fi'l-ardı ve lâ fi's-semâ, ve hüve's-semîʿu'l-alîm.",
 "Yani: Adıyla birlikte yerde ve gökte hiçbir şeyin zarar veremediği Allah'ın adıyla.",
 "O her şeyi işiten, her şeyi bilendir.",
 "Peki bu sabah evden çıkmadan ne söyledin? Şimdi, üç kez söyle.",
 SON, "Yoruma Bismillâh yaz. Çünkü her sabah..."]),
("sabah-s03-sabah-namazi", ("ALLAH'IN", "KORUMASINDA"), "Müslim, 657", [
 "Sabah namazını kıldıysan, bugün Allah'ın korumasındasın.",
 "Alarm çaldı. Ve bu sefer ertelemedin.",
 "Herkes uyurken kalktın. Soğuk suyla abdest aldın.",
 "Gün daha başlamadan, Rabbinin önüne çıktın.",
 "Bu söz Efendimiz'in: Sabah namazını kılan, Allah'ın koruması altındadır.",
 "Peki yarın sabah alarm çaldığında ne yapacaksın?",
 "Bu akşam yarın sabaha alarm kur ve onu ertelememeye niyet et. " + SON,
 "Yoruma, Allah'ım bize sabahı nasip et, yaz. Çünkü sabahı kılan..."]),
("sabah-s04-uc-sey", ("ARKANDAN", "ÜÇ ŞEY GELECEK"), "Buhârî, 6514 · Müslim, 2960", [
 "Cenazende üç şey arkandan gelecek. İkisi geri dönecek.",
 "Efendimiz buyurdu: Ölünün ardından üç şey gider: ailesi, malı ve ameli.",
 "Ailen mezarın başında durur, sonra eve döner.",
 "Malın zaten evden çıkmaz, başkasının olur.",
 "Peki kim kalır? Sadece amelin. Toprak kapandığında yanında o olacak.",
 "Bugün kimsenin görmediği tek bir iyilik yap.",
 SON, "Yoruma, Allah'ım amelimi güzel eyle, yaz. Çünkü bir gün, o kapıdan çıkarken..."]),
("sabah-s05-yarim-hurma", ("YARIM", "HURMA"), "Buhârî, 1417 · Müslim, 1016", [
 "Yarım hurma seni ateşten koruyabilir. Evet, sadece yarım.",
 "Bir hurmayı ikiye böldüğünü düşün.",
 "Efendimiz buyurdu: Yarım hurmayla da olsa ateşten korunun.",
 "Onu da bulamayan? Güzel bir sözle.",
 "Yani bugün cebin boş olsa bile elin boş değil. Bir selam,",
 "bir teşekkür, bir dua. Peki en son ne zaman karşılık beklemeden bir şey verdin?",
 "Bugün küçük de olsa bir sadaka ver. " + SON,
 "Yoruma Âmin yaz. Çünkü bazen sadece yarım..."]),
("sabah-s06-yoldaki-dal", ("BİR DAL", "YÜZÜNDEN CENNET"), "Müslim, 1914", [
 "Bir adam sadece bir dalı kenara çekti ve cennete girdi.",
 "Ne namazını anlattılar, ne orucunu. Efendimiz haber verdi: Bir adam yolda insanlara takılan bir dal gördü.",
 "Bunu kaldırayım, kimseye zarar vermesin, dedi. Kaldırdı.",
 "Belki kimse görmedi. Ama Allah gördü.",
 "Ve bu yüzden cennete girdi.",
 "Peki bugün senin yolunda hangi dal var? Bir taş, bir çöp, bir kırgınlık.",
 "Bugün yoldaki bir engeli kaldır. " + SON,
 "Yoruma Sübhânallah yaz. Çünkü bir adam..."]),
("sabah-s07-susuz-kopek", ("AYAKKABIYLA", "SU TAŞIDI"), "Buhârî, 2363 · Müslim, 2244", [
 "Bir adam kuyudan ayakkabısıyla su çıkardı. Bir köpek için. Yolda çok susamıştı.",
 "Bir kuyu buldu, indi, içti.",
 "Çıkınca bir köpek gördü, susuzluktan nemli toprağı yalıyordu. Bu da benim gibi susamış, dedi.",
 "Yeniden indi, ayakkabısını suyla doldurdu.",
 "Ağzıyla tutarak tırmandı.",
 "Ve köpeğe su verdi. Efendimiz buyurdu: Allah ondan razı oldu ve onu bağışladı. Sordular: Hayvanlara iyilikte de sevap var mı? Her canlıya yapılan iyilikte sevap var.",
 "Bugün bir canlıya su ya da yem ver. " + SON,
 "Yoruma Âmin yaz. Çünkü bir gün, bir adam..."]),
("sabah-s08-terazi", ("TERAZİDE", "EN AĞIR ŞEY"), "Tirmizî, 2002 · Ebû Dâvûd, 4799", [
 "Terazide bakılacak öyle bir şey var ki, namazın ve orucun yanında kimse onu hesaba katmıyor.",
 "Efendimiz buyurdu: Kıyamet günü müminin terazisinde güzel ahlaktan daha ağır bir şey yoktur.",
 "Annene yükselmeyen ses.",
 "Trafikte yutulan bir öfke.",
 "Kardeşine söylenmeyen o kırıcı söz. Hepsi o kefeye konuyor.",
 "Peki dün kimin kalbini kırdın?",
 "Bugün ondan özür dile. " + SON,
 "Yoruma, Allah'ım ahlakımı güzelleştir, yaz. Çünkü terazide..."]),
("sabah-s09-gulumseme", ("PARASIZ", "SADAKA"), "Tirmizî, 1956", [
 "Bugün parasız sadaka verebilirsin. Yüzünle.",
 "Efendimiz buyurdu: Kardeşinin yüzüne gülümsemen sadakadır.",
 "Yolunu soran birine yol göstermen sadaka.",
 "Yoldan taşı kaldırman sadaka.",
 "Ama en kolayı bir tebessüm. Fırındaki çocuk.",
 "Sabah kapıdaki komşu. Peki bugün kaç kişiye gülümsedin?",
 "Evdeki annen. Bugün ilk gördüğün kişiye gülümse. " + SON,
 "Yoruma Sadaka yaz. Çünkü bugün..."]),
("sabah-s10-ilk-soru", ("İLK AÇILACAK", "DEFTER"), "Tirmizî, 413", [
 "Hesap gününde ilk açılacak defter belli.",
 "Efendimiz buyurdu: Kıyamet günü kulun ilk hesaba çekileceği ameli namazıdır.",
 "Malın sonra sorulacak. İşin sonra. Konuştukların sonra.",
 "O düzgün çıkarsa kurtulmuş olur. Önce namaz.",
 "Peki bugünkü ilk namazını kıldın mı?",
 "Bugün ilk namazı vaktinde kıl.",
 SON, "Yoruma, Allah'ım namazımı kabul et, yaz. Çünkü hesap gününde..."]),
]
# S09'da görsel sırası metne göre: 1 komşu 2 ışık 3 turist 4 taş 5 fırın 6 kıssa 7 anne 8 telefon — parça 5/6 uyumlu
KAMERA = [((.5, .45), (.5, .42), (1.0, 1.06)), ((.5, .5), (.5, .45), (1.06, 1.0)), ((.48, .45), (.52, .45), (1.0, 1.05)), ((.5, .4), (.5, .45), (1.05, 1.0))]
src = sys.argv[1]
for n, (ad, bas, kay, P) in enumerate(B, 1):
    assert len(P) == 8, ad
    d = os.path.join(K, "shorts", ad); os.makedirs(os.path.join(d, "gorsel"), exist_ok=True)
    for i in range(8):
        f = glob.glob(f"{src}/s{n:02d}/**/s{i+1:02d}.png", recursive=True)[0]
        shutil.copy(f, os.path.join(d, "gorsel", f"s{i+1:02d}.png"))
    tts = {"ad": ad, "klasor": f"shorts/{ad}", "model": "eleven_v4",
           "parcalar": [{"ses": "anlatici", "metin": m, "bosluk": 0.35} for m in P]}
    json.dump(tts, open(os.path.join(K, "tts", f"{ad}.json"), "w"), ensure_ascii=False, indent=1)
    sh = []
    for i in range(8):
        f0, f1, z = KAMERA[i % 4]
        s = {"parca": i, "tip": "gorsel", "dosya": f"gorsel/s{i+1:02d}.png", "f0": list(f0), "f1": list(f1), "z": list(z)}
        if i == 0:
            s["yazi"] = [{"metin": bas[0], "y": 330, "boy": 170, "an": -0.3}, {"metin": bas[1], "y": 540, "boy": 170, "an": -0.3, "renk": "sari"}]
        if "Efendimiz" in P[i]:
            s["yazi"] = s.get("yazi", []) + [{"metin": "Kaynak: " + kay, "y": 200, "boy": 46, "font": "Montserrat"}]
        sh.append(s)
    json.dump({"tts": f"tts/{ad}.json", "acilis": 0, "sahneler": sh}, open(os.path.join(d, "sahneler.json"), "w"), ensure_ascii=False, indent=1)
    print(ad, sum(len(m) for m in P), "harf")
