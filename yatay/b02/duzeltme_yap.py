"""B2 görsel düzeltme promptları (2 parça): python3 yatay/b02/duzeltme_yap.py"""
import os,re
D=os.path.dirname(os.path.abspath(__file__))
ns={};s=open(f'{D}/prompt_yap.py').read();exec(re.search(r"ORTAK='''.*?'''",s,re.S).group(0),ns)
YUZ="Baş tamamen arkadan görünüyor: yanak, burun, kaş, göz, çene ve profil HİÇ görünmüyor; yalnız baş örtüsünün arkası."
X={
'h004':"Yakın plan: taş duvarın dibinde bir çift eski, çok sade deri sandalet; yalnız düğümlü ham deri kayışlar var. Metal toka, modern taban veya dikiş YOK. Yanında katlanmış dokuma yol örtüsü. Üzerine ince bir akşam ışığı düşüyor.",
'h005':"Gece, taş evin içi. Âmine tam arkadan, küçük pencere boşluğunun önünde ayakta, dışarıdaki yıldızlara dönük; koyu lacivert bol elbise ve baş örtüsü. "+YUZ+" Yanındaki duvar nişinde yanan kil kandil.",
'h007':"Gece göğü altında, uzaktan görünen dev Sâsânî sarayı (Medâin): çok yüksek tuğla kemerli eyvan ve iki yanında bütün, eksiksiz cepheler. Saray YENİ ve SAPASAĞLAM, kullanımda; yıkık, kırık, eksik hiçbir yeri yok. Girişinde meşaleler yanıyor, pencere boşluklarından sıcak ışık geliyor. Bu sahnede kemer serbest.",
'h038':"Gece, yukarıdan geniş açı: uçsuz çölde iki ayrı yönden gelen iki eski kervan yolu, sade Kâbe'nin (Kâbe kuralına uy) bulunduğu vadide birleşiyor. Yollar ay ışığında hafif parlıyor. Gökten inen ışın, parlayan yıldız veya olağanüstü olay YOK.",
'h040':"Gün batımında yarısı yükselmiş sade taş Kâbe duvarı, örtüsüz. Önünde iki kişi tam arkadan: solda beyaz-bej cübbeli Hz. İbrahim, sağda açık kahverengi cübbeli Hz. İsmail; birlikte duvara tek bir taş yerleştiriyorlar. İkisinin başı ayrıntısız, yuvarlak, yumuşak beyaz-altın bir ışık küresi: yüz hattı, burun, göz, sakal, saç, profil YOK. Elleri ve ayakları da yalnız ışık, ten yok.",
'h047':"Gece. Önde sade Kâbe (Kâbe kuralına uy), etrafındaki toprak meydan bomboş. Arkada, alçak evlerin arasında tek bir evin kapısından yayılan güçlü altın-beyaz ışık. Karede HİÇ insan yok.",
'h048':"Medâin'deki büyük Sâsânî sarayı, gün batımı: dev tuğla kemerli eyvan, iki yanında simetrik, bütün ve eksiksiz cepheler, önünde bakımlı meydan ve küçücük insan siluetleri. Saray YENİ, görkemli ve SAPASAĞLAM; kırık kemer, yıkık duvar, harabe görüntüsü yok. Bu sahnede kemer serbest.",
'h060':"Arkada, sisler içinde soluk ve silik görünen dev kemerli Sâsânî sarayı (tek büyük tuğla kemerli eyvan; Avrupa kalesi, şato veya burçlu hisar DEĞİL). Ön planda sade, alçak bir Mekke evi; kapısından taşan altın-beyaz ışık net ve parlak. İnsan yok. Yalnız saraydaki kemer serbest.",
'h072':"Evin içi, sabah. Âmine tam arkadan, yerdeki hasırda oturuyor, açık kapıya dönük; koyu lacivert bol elbise ve baş örtüsü. "+YUZ+" Kapının dışında, parlak gün ışığının önünde beyaz sarıklı Abdülmuttalib'in uzak silueti. Aralarındaki zemine yumuşak altın ışık vuruyor.",
'h082':"Sabah, evin içi: Âmine tam arkadan, hasırın üzerinde oturuyor; koyu lacivert bol elbise ve baş örtüsü. "+YUZ+" Önünden odaya sıcak altın-beyaz bir ışık yayılıyor. Kucağı ve elleri görünmüyor.",
'h088':"Gece, evin içi: Ümmü Eymen tam arkadan, KOYU YEŞİL bol elbise ve KOYU YEŞİL baş örtüsüyle; taş rafın önünde kil kandille ilgileniyor. "+YUZ+" Odada yumuşak altın bir aydınlık var. Şefkatli, sakin.",
'h094':"Bedevî çadırının önünde akşam ateşi. Ayakta şiir okuyan adam tam arkadan görünüyor, bir eli havada. Onu dinleyen erkekler ateşin çevresinde oturuyor, uzakta ve doğal gölgede. Yüzü simsiyah boşluk gibi görünen kimse olmasın. Yıldızlı gökyüzü.",
'h096':"Akşamüstü, evin içinden dışarıya doğru: Âmine tam arkadan, açık kapının eşiğinde ayakta duruyor (yürümüyor); koyu lacivert, KEMERSİZ, çok bol elbise ve uzun baş örtüsü. "+YUZ+" Önünde çöle doğru kıvrılan boş bir yol, ufukta altın ışık. Rüzgâr örtüsünün kenarını hafifçe kaldırıyor. Ayrılık duygusu.",
'h101':"Bir evin açık kapısında duran iki kapalı kadın, tam arkadan: biri KAHVERENGİ, biri GRİ-BEJ bol elbiseli ve baş örtülü (lacivert ve yeşil kullanma). İçerisi yalnız sıcak kandil ışığı, içeride kimse görünmüyor. Arkadaki bütün evler düz damlı; kubbe yok.",
'h102':"Alacakaranlıkta boş sokağın sonunda, kapısı kapalı tek ev; kapı altından ve kenarlarından belirgin altın-beyaz ışık sızıyor. Ön planda, taş zemine düşen uzun ve NET bir gölge: baş örtülü, uzun elbiseli bir kadının ayakta duran gölgesi. Kadının kendisi görünmüyor.",
}
K=list(X);P=[K[:8],K[8:]]
for k,ix in enumerate(P,1):
    open(f'{D}/duzeltme-{k}.txt','w').write(ns['ORTAK'].format(n=len(ix),liste='\n\n'.join(f'{i}) {X[i]}' for i in ix)))
print([len(p) for p in P])
