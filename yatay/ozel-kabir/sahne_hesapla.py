import re,collections
S='/home/claude/nur-yolu-videos/senaryo/'
t=open(S+'ozel-kabirde-ilk-gece-senaryo.md').read()
s=t.split('## SESLENDİRME METNİ')[1].split('## KAYNAK TABLOSU')[0]
txt='';sil=[];sec=[]
for l in s.splitlines():
    m=re.match(r'### (\d+)\. (.*)',l)
    if m: sec.append((len(txt),m[1],re.sub(r' \(önce.*','',m[2]))); 
    if 'önce 0,5 sn' in l: sil.append((0,0.5))
    m=re.match(r'\*\((\d) saniye',l)
    if m: sil.append((len(txt),int(m[1])))
    m=re.match(r'\*\*(?:ANLATICI|ALINTI):\*\* (.*)',l)
    if m: txt+=re.sub(r'\s*\((?:Buhârî|Müslim|Tirmizî|Ebû|Ahmed|İbrâhim|Mü)[^)]*\)','',m[1])+' '
# (başlangıç sözü | araç | görünüm | ekranda | ses)
R='''Son kürek toprak|Flow 1|Y|Kabrin içinden yukarı bakış, son toprak dökülür, ışık daralır (kapakla aynı kadraj)|toprak dökülmesi
Yakınları geri|Flow 2|Y|Uzaklaşan ayaklar, yalnız diz altı, arkadan|4 adım, uzaklaşır
Efendimiz haber veriyor|Gemini|Y|Taze toprağın kenarı, boş yolda ayak izleri|adımlar azalır
Sonra iki melek|Parallax|Y|Boş toprak duvar, ortam ışığı hafif değişir, varlık yok|alçak oda tonu
Kabirde ilk gece ne olur|Kod|G|Koyu zeminde üç sade çizgi sırayla belirir|yok
Ama hadiste bir soru|Kod|G|Dördüncü çizgi amber renkle belirir: BİR SORU DAHA|tek alçak vurgu
Kerem gerçek biri|Gemini|Y|Kerem evden çıkıyor, yüzü görünür. Ekranda küçük yazı: temsilî karakter|sabah şehri
Ama sabahı|Gemini|Y|Mutfak tezgâhında yarım çay, askıdan alınan ceket|sabah şehri
İşe geç|Gemini|Y|Kerem merdivenlerden hızlı iniyor|adım, şehir
Telefonunda cevap|Gemini + kod|Y|Telefon yakın plan, "17" yazısı kodla|3 yumuşak bildirim
Annesi aramıştı|Flow 3|Y|Kerem'in başparmağı aramayı sessize alır, yüz görünmez|titreşim kesilir
Bir borcu|Gemini|Y|Zarfı çekmeceye koyan el|kâğıt
Ezan okundu|Gemini|Y|Ofis penceresi, ikindi ışığı, Kerem masada|çok uzak ezan
Akşam olmadı|Flow 4|Y|Boş masada titreşen telefon|2 titreşim, sonra sessizlik
Yatağın çevresindekiler|Gemini|Y|Kapı eşiğinden oda, yakınları arkadan, yatak kadraj dışında|oda tonu
O anın görünmeyen|Gemini|Y|Hafif kıpırdayan tül perde|oda tonu
Berâ bin Âzib|Gemini|K|Halka hâlinde oturan sahabeler, tam arkadan|gece rüzgârı
Yüzleri güneş|Gemini|Y|Yalnız gün doğan ufuk, figür ve huzme yok|rüzgâr
Yanlarında cennetten|Gemini|Y|Katlanmış temiz beyaz kumaş ve birkaç taze çiçek|yumuşak kumaş
Ölüm meleği|Parallax|Y|Pencere yanında boş sandalye, akşam ışığı|sessizlik
Ruh, su kabının|Flow 5|Y|Toprak testinin ağzından tek damla süzülür|tek damla
Kerem'in son anı|Gemini|Y|Bulutlu, sakin akşam göğü|hafif rüzgâr
Ertesi gün|Gemini|Y|Ağaçlı yolda cemaat, çok uzaktan ve arkadan|adımlar, rüzgâr
"Ölünün ardından|Kod|G|Hadis kartı: ailesi, malı, ameli; ilk ikisi solar, üçüncüsü kalır|müzik yok
Ailesi ağlayarak|Gemini|Y|Ev kapısının önünde dizili ayakkabılar|oda tonu
Arabası da|Gemini|Y|Park hâlinde boş araba, koltukta telefon|şehir, uzak
Kerem'in yanında artık|Gemini|Y|Tek başına uzanan toprak yol|rüzgâr
Üstelik geri|Parallax|Y|Kapanmış eski ahşap kapı|kapı, hafif
Kur'an, ölüm gelince|Gemini|K|Toprak yolda bir yerde biten ayak izleri, insan yok|rüzgâr
Dönüş yoktur|Kod|G|Zaman çizgisi: dünya, berzah, diriliş|alçak ton
Hz. Osman bir|Gemini|K|Kabrin başında tek kişi, tam arkadan, uzak plan|çöl rüzgârı
Sebebini sordular|Gemini|K|Aynı yer, yandan geniş açı, iki kişi uzakta, yüz seçilmez|çöl rüzgârı
"Kabir, ahiret|Kod|G|Hadis kartı|müzik yok
Peki bu ilk|Gemini|Y|Gece, kabrin ağzı yukarıdan|gece
"Kul kabrine|Kod|G|Hadis kartı, altta soluk ayak izleri|adımlar geri döner, uzaklaşır
Ayak sesleri kesildi|Flow 6|Y|Kabir duvarı, ortam ışığı soğuktan ılığa çok yavaş döner|son adım, 4 sn sessizlik
Birinci soru|Kod|G|RABBİN KİM? tek başına, ekran neredeyse siyah|sessizlik
Mümin cevap verir|Kod|G|Cevap krem renkle altta|sessizlik
İkinci soru|Kod|G|DİNİN NE?|sessizlik
"Dinim|Kod|G|Cevap|sessizlik
Üçüncü soru|Kod|G|SİZE GÖNDERİLEN BU ZAT KİMDİR?|sessizlik
"O, Allah'ın|Kod|G|Cevap|sessizlik
Çoğumuz burada|Kod|G|Üç çizgi tamamlanır, sonra ekran kararır|sessizlik
Melekler bir şey|Parallax|Y|Aynı duvar, çok yakın doku, ışık durur|tek alçak vurgu
"Bunu nereden|Kod|G|BUNU NEREDEN BİLİYORSUN? amber, tek başına|3 sn sessizlik
Mümin şöyle|Gemini|Y|Gece lambası altında, rahlede kapalı Kur'an, yazı okunmaz|oda tonu
Bir de cevap|Parallax|Y|Soğuk, dar toprak geçit|alçak ton
Buhârî'deki|Gemini|K|Masada kapalı, deri ciltli hadis kitabı|alçak ton
"Bilmiyorum|Kod|G|BİLMİYORUM kartı, sönük gri|3 sn sessizlik
"İnsanların söylediğini|Gemini|Y|Akan kalabalıkta duran tek kişi, arkadan|kalabalık uğultusu
Peki biz|Gemini|Y|Gece camda şehir ışıkları, camda belli belirsiz yansıma|uğultu kesilir
Mümin cevabını|Parallax|Y|Toprak duvar yavaşça ısınır|yumuşak yükselen ton
"Kulum doğru|Kod|G|KULUM DOĞRU SÖYLEDİ, altın yazı|müzik yok
Ona cennetten|Gemini|Y|Aralıktan görünen yeşillik ve sabah ışığı|ferah esinti
Kabri, gözünün|Flow 7|Y|Mekân derinleşir, ufuk açılır; duvarlar oynamaz|esinti genişler
O anda onu|Gemini|Y|Kökleri derine inen büyük ağaç|rüzgâr
"Allah, iman|Kod|G|Âyet kartı: Arapça metin, altında meal|müzik yok
Sahih hadisler|Gemini|K|Kandil ışığında deri ciltli el yazmaları, yazı okunmaz|gece
Sonra o geniş|Parallax|Y|Aydınlık ufka uzanan patika, kimse yok|sıcak pad
Mümin ona kim|Gemini|Y|Açık kapı eşiği, içeri düşen ışık, kimse yok|2 sn sessizlik
"Ben senin salih|Kod|G|BEN SENİN SALİH AMELİNİM|müzik yok
Belki kimsenin|Gemini|Y|Gece bir kapı önüne bırakılmış ekmek torbası|gece sokağı
Belki affettiği|Gemini|Y|İki elin tokalaşması, yüz yok|sıcak pad
İnkâr edenin|Parallax|Y|İki koyu taş duvar arasında daralan yol|alçak ton
Ona da biri|Kod|G|Koyu ekranda soluk yazı: kötü amel|sessizlik
Efendimiz bunları|Gemini|K|Sahabeler arkadan; ortadaki boş yerden yükselen kenarsız nur|çöl rüzgârı
"Kabir azabından|Kod|G|Hadis kartı|müzik yok
Her sabah|Kod|G|İkiye bölünmüş ekran: SABAH ve AKŞAM|yumuşak geçiş
Peki kabirde azaba|Gemini|K|Uzakta sade mezarlığa giden toprak yol|rüzgâr
Efendimiz bir gün|Gemini|K|İki alçak kabir; yolun boş yerinde kenarsız nur|rüzgâr
"Büyük bir şey|Kod|G|Hadis kartı, ilk cümle|müzik yok
Sonra ekledi|Kod|G|Aynı kart, ikinci cümle amber: EVET, ASLINDA BÜYÜKTÜR|kısa sessizlik
İnsanların küçük|Gemini|K|Terazide küçük taş ağır basıyor|taş
Biri, üzerine|Gemini|K|Toprak ibrik ve temiz su, yalnız temizlik eşyası|su
Diğeri, insanların|Gemini|K|İki komşu ev arasında çatlayan duvar, insan yok|fısıltı değil, rüzgâr
Laf taşımak bugün|Gemini|Y|Karanlıkta telefon, yazısız mesaj balonları|ekran görüntüsü sesi
Efendimiz oradan|Gemini|K|Yaş dallı hurma ağacı, altındaki boş yerde kenarsız nur|yaprak
İkiye böldü|Flow 8|K|İki kabrin üstüne konmuş yaş dallar rüzgârda kıpırdar; el ve kişi YOK|yaprak hışırtısı
"Bunlar kurumadıkça|Kod|G|Hadis kartı|müzik yok
Adlarını|Gemini|K|Gün batımında iki kabir ve yeşil dallar, uzak plan|hafif rüzgâr
Ölen kişi için|Gemini|Y|Gece tek penceresi yanan ev|gece
"İnsan ölünce|Kod|G|Hadis kartı: sadaka, ilim, evlat|müzik yok
Efendimiz bir ölü|Gemini|K|Kabir başında arkadan sahabeler, önlerindeki boş yerde kenarsız nur|akşam rüzgârı
"Kardeşiniz|Kod|G|Hadis kartı|müzik yok
Kendimiz için|Gemini|Y|Akşam ışığında serilmiş seccade|oda tonu
"Allah'ım|Kod|G|Dua kartı, dört satır, okundukça belirir|müzik yok
Birkaç saniye|Gemini|Y|Namazda oturan erkek, arkadan|oda tonu
Kerem'in hikâyesi|Gemini|Y|Kerem'in boş masası, sönmüş telefon|sessizlik
Bizimki|Gemini|Y|Güne uyanan mahalle|sabah kuşları
O on yedi|Gemini|Y|Ters çevrilmiş telefon, yanında çay|sıcak müzik girer
Ama anneni|Gemini|Y|Telefonu kulağına götüren yaşlı eller, yüz yok|tek çalma sesi
Borcunu|Gemini|Y|Zarf uzatan el|kâğıt
Ezan okununca|Gemini|Y|Kapıda ayakkabısını giyen kişi, yalnız ayaklar|uzak ezan
Kerem için akşam|Parallax|Y|Sabah güneşi dolan oda|müzik hafif yükselir
Bugün ertelediğin|Kod|G|Soru yazısı, sade zemin|müzik hafif
En doğrusunu|Gemini|Y|Sabah göğü, geniş ve boş; ardından bitiş ekranı yerleri|müzik söner'''.splitlines()
rows=[];pos=0
for r in R:
    a,ar,g,e,se=r.split('|'); i=txt.find(a,pos); assert i>=0,('YOK',a)
    rows.append([i,a,ar,g,e,se]); pos=i+len(a)
assert rows[0][0]==0
# her bölüm başı bir sahneyle başlamalı
st={r[0] for r in rows}; print('bölüm başı eksik:',[x for x in sec if x[0] not in st])
out=[];T=0;use=collections.Counter();cnt=collections.Counter();k=0;tm={};long=[]
for n,r in enumerate(rows):
    e=rows[n+1][0] if n+1<len(rows) else len(txt)
    d=(e-r[0])/13.2+sum(x for p,x in sil if (r[0]<p<=e) or (p==0 and n==0))
    for p,no,ad in sec:
        if p==r[0]: tm[no]=T; out.append(f'\n**{no}. {ad}** ({int(T//60)}:{int(T%60):02d})\n\n| No | Süre | Söz | Ekranda | Araç | Görünüm | Ses |\n|---|---|---|---|---|---|---|')
    w=txt[r[0]:e].strip().strip('"'); w=' '.join(w.split()[:5])
    gor={'Y':'yağlı boya','K':'kâğıt-kesim','G':'grafik'}[r[3]]
    out.append(f'| {n+1} | {d:.0f} sn | {w}… | {r[4]} | {r[2]} | {gor} | {r[5]} |')
    b=r[2].split()[0]; use[b]+=d; cnt[b]+=1; cnt['g'+r[3]]+=1; T+=d
    if d>8: long.append((n+1,round(d,1),r[2]))
open('/tmp/ny/tablo.md','w').write('\n'.join(out))
print(len(rows),'sahne',int(T//60),int(T%60),{k:(cnt[k],round(100*v/T)) for k,v in use.items()},cnt); print(long); print({k:f'{int(v//60)}:{int(v%60):02d}' for k,v in tm.items()})
import json,math,os
W=json.load(open('/home/claude/nur-yolu-videos/yatay/ozel-kabir/ses.json'))['words']
top=len(txt.split()); print('kelime',top,len(W)); assert top==len(W)
bas=[W[len(txt[:r[0]].split())]['start'] for r in rows]; bas[0]=0
son=W[-1]['end']+1.0
G=[{'no':i+1,'bas':round(b,2),'sure':round((bas[i+1] if i+1<len(bas) else son)-b,2),'arac':rows[i][2],'goruntu':rows[i][4],'ses':rows[i][5]} for i,b in enumerate(bas)]
json.dump(G,open('/home/claude/nur-yolu-videos/yatay/ozel-kabir/sahneler.json','w'),ensure_ascii=False,indent=0)
fs={}
for g in G:
    m=re.match(r'Flow (\d)',g['arac'])
    if m: fs[m[1]]=max(4,math.ceil(g['sure']+(0.5 if g['no']==1 else 0)+0.2)); print('Flow',m[1],g['no'],g['sure'],fs[m[1]])
json.dump(fs,open('/tmp/ny/flow_sure.json','w'))
print('toplam',int(son//60),int(son%60)); print('8 sn üstü:',[(g['no'],g['sure'],g['arac']) for g in G if g['sure']>8]); print('ilk 25 sn:',[(g['no'],g['sure']) for g in G if g['bas']<25])
