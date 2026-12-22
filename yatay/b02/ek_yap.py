"""B2 metin v4 için ek görseller h103–h122: python3 yatay/b02/ek_yap.py"""
import os,re
D=os.path.dirname(os.path.abspath(__file__))
ns={};exec(re.search(r"ORTAK='''.*?'''",open(f'{D}/prompt_yap.py').read(),re.S).group(0),ns)
X=["Sabahın ilk ışığı. Abdülmuttalib tam arkadan, sade taş evin avlusunda tek başına ayakta duruyor; önündeki açık kapıdan yumuşak altın-beyaz ışık yayılıyor ve kıyafetinin kenarlarını aydınlatıyor. Başka kimse yok. Şefkat ve emanet duygusu.",
"Mekke'nin dar taş sokağında, sabah: alçak evlerin önünde durup birbiriyle konuşan üç erkek, arkadan ve yüzleri gölgede; yeni bir haberi paylaşıyorlar. Uzakta sade Kâbe (Kâbe kuralına uy).",
"Medine, sonraki yıllar, gündüz: hurma bahçesinde ağaçların gölgesinde yere oturmuş dinleyen sahabeler, tam arkadan. Baktıkları yerde kimse yok; oradan yalnız yumuşak altın-beyaz bir nur yayılıyor.",
"Günümüz: karlı yüksek dağların eteğinde, gün doğarken, sade bir seccadenin üzerinde tek başına namazda ayakta duran sıcak giyimli bir adam, tam arkadan. Geniş, huzurlu manzara; bina yok. Aynı yağlı boya tarzı. (Bu sahnede dönem günümüzdür.)",
"Yedinci yüzyıl, gün batımı: atının üzerinde tek bir elçi, tam arkadan, sade Arap kıyafetiyle; koyu bazalt taştan surları olan Suriye bozkırındaki Busrâ şehrine yaklaşıyor. (Bu sahnede surlar ve sütunlar serbest.)",
"Yakın plan: sade ahşap masada, deri bir kılıfın içinden çıkmış, bağlanmış ve mühürlenmiş küçük bir parşömen rulo; kil kandil ışığı. Rulo kapalı, yazı görünmüyor.",
"Busrâ'da koyu taştan yönetim salonu: Bizans kıyafetli yönetici, tam arkadan, sade giyimli elçiden mühürlü küçük ruloyu teslim alıyor; elçinin yüzü gölgede. Pencere boşluğundan giren ışık. (Bu sahnede kemer ve sütun serbest.)",
"Gece, çöl ile bozkır arasındaki eski taş yolda dörtnala uzaklaşan tek atlı ulak, tam arkadan; ufukta gün doğumunun ilk altın çizgisi.",
"Yedinci yüzyıl başı, Kudüs (Îliya) şehri uzaktan, sabah: açık renk taş surlar, düz ve kırma damlı taş evler, zeytinlikler. Kubbe, minare ve modern yapı yok. (Surlar serbest.)",
"Bizans imparatoru Herakleios'un görkemli kabul salonu, geniş açı: uzakta tahtta oturan imparator, iki yanda Bizans saray ileri gelenleri; mor ve altın kumaşlar, ateş çanakları. Yüzler uzak ve ayrıntısız. Haç veya dinî sembol yok. (Bu sahnede sütun ve mermer serbest.)",
"Aynı Bizans kabul salonunda, tahtın önünde ayakta duran sade Arap kıyafetli Kureyşli tüccarlar, tam arkadan; en öndeki tek başına bir adım ileride. İmparator uzakta, yüzü gölgede. (Bu sahnede sütun ve mermer serbest.)",
"Şam bölgesinde bir çarşı, gündüz: kumaş, baharat ve deri satan tezgâhlar, yüklü develer, Arap ve Suriyeli erkek tüccarlar; yüzler gölgede. (Taş kemerler serbest.)",
"Yakın plan: altın işlemeli ahşap taht kolunu tutan, mor kumaşlı kol ve tek yüzüklü bir el; arkası bulanık saray. Merakla dinleyen bir hükümdar duygusu.",
"Çok eski zaman, gün batımı: geniş çöl vadisinde siyah kıl çadırların önünde duran yaşlı bir baba ile yetişkin oğulları, tam arkadan, ufka bakıyorlar. Nesilden nesile geçiş duygusu.",
"Mekke vadisinde, sabah: sade Kâbe'nin (Kâbe kuralına uy) yakınında bir araya gelmiş Kureyşli erkekler, arkadan; aralarında yaşlılar ve gençler. Sakin, vakur bir topluluk.",
"Hac mevsimi, Mekke: sade kıyafetli Hâşimoğulları erkekleri, arkadan, uzun yoldan gelen yorgun hacılara deri kaplardan su ve ekmek dağıtıyor; hacılar uzakta, yüzleri gölgede. Sıcak ışık, cömertlik duygusu.",
"Kureyş büyüklerinin toplantısı: taş bir odada hasırların üzerinde halka olmuş yaşlı erkekler, arkadan ve gölgede; ortada beyaz sarıklı Abdülmuttalib, tam arkadan. Hemen yanındaki boş minderin üzerinde yalnız yumuşak altın-beyaz bir ışık var; orada kimse çizilmemiş.",
"Medine, akşam: sade kıyafetli bir adam, tam arkadan, küçük bir evin kapı eşiğine içi ekmek ve hurma dolu bir sepet bırakıyor. Kapının altından sıcak kandil ışığı geliyor. Merhamet duygusu.",
"Kurak bir vadide tek büyük akasya ağacı; geniş gölgesinde, taşlarla özenle çevrilmiş küçücük yeşil bir fidan. Sabah ışığı. Korunma ve himaye duygusu. İnsan yok.",
"Çöle yağan bereketli yağmur: bulutların arasından açılan altın güneş ışığı, ıslanan kayalar, kuru toprakta beliren ilk yeşillikler ve uzakta sade Mekke evleri. Rahmet duygusu. İnsan ve varlık yok."]
N=[f'h{103+i}' for i in range(len(X))];assert len(set(X))==20
for k in (0,1):
    open(f'{D}/gemini-{12+k}.txt','w').write(ns['ORTAK'].format(n=10,liste='\n\n'.join(f'{N[i]}) {X[i]}' for i in range(k*10,k*10+10))))
