"""Senaryo v3 → tts-taslak/ozel-mirac.json. "Başla" onayından sonra tts/ altına taşınır (push kredi harcatır)."""
import json,re
P=[]
for l in open('yatay/ozel-mirac/Nur_Yolu_Mirac_Senaryo_v3.txt',encoding='utf-8').read().split('\n')[4:]:
    l=l.strip()
    if re.match(r'^\d\. ',l):
        if P: P[-1]['bosluk']=1.1
    elif l.startswith('ANLATICI: '): P.append({'ses':'anlatici','metin':l[10:],'bosluk':.5})
    elif l.startswith('ALINTI: '):
        P[-1]['bosluk']=.4; P.append({'ses':'alinti','metin':l[8:],'bosluk':.6})
def bos(son,s):
    p=[p for p in P if p['metin'].endswith(son)]; assert len(p)==1,(son,len(p)); p[0]['bosluk']=s
bos("Ve o söz bildirildi.",1.4); bos("Cevabı kısaydı.",.9); bos("Benim katımda söz değişmez.",1.2)
def bol(ayrac,once,sonra):
    i,=[i for i,p in enumerate(P) if ' '+ayrac in p['metin']]
    a,b=P[i]['metin'].split(' '+ayrac,1); P[i:i+1]=[{'ses':'anlatici','metin':a,'bosluk':once},{'ses':'anlatici','metin':ayrac+b,'bosluk':sonra}]
bol("Ve kapı, hoş geldin",1.4,.8); bol("O söylediyse, doğrudur.",1.3,1.0)
json.dump({'ad':'ozel-mirac','model':'eleven_v4','parcalar':P},open('tts-taslak/ozel-mirac.json','w'),ensure_ascii=False,indent=1)
print(len(P),'parça',sum(p['ses']=='alinti' for p in P),'alıntı')
