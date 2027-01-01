import html,re,json,math,sys,subprocess,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('/tmp/ny/gem.py').read())
SUR=json.load(open('/tmp/ny/flow_sure.json'))  # {'1':sn,...}
REF={'k07':'k00','k09':'k00','k10':'k00','k11':'k00','k12':'k00','k13':'k00','k88':'k14','k90':'k14','k44':'k04','k32':'k31','k80':'k78'}
SOZ={}
for l in open('/tmp/ny/tablo.md'):
    m=re.match(r'\| (\d+) \| .*? \| (.*?) \| (.*?) \| (.*?) \|',l)
    if m: SOZ['k%02d'%int(m[1])]=(m[2].rstrip('…').rstrip(),m[3])
TEK="Bana yatay 16:9 tek bir görsel üret; kolaj, panel ya da bölünmüş kare yapma.\n\n"
def tek(k,o):
    r=REF.get(k); d=D[k]
    if k in('k88',): d=d.replace("k14'teki aynı ceviz masa","Ekteki 'k14' görselindeki aynı ceviz masa")
    if k=='k90': d=d.replace("Aynı ceviz masada","Ekteki 'k14' görselindeki aynı ceviz masada")
    if k=='k44': d=d.replace("Aynı kabir duvarının","Ekteki 'k04' görselindeki aynı kabir duvarının")
    if k=='k32': d=d.replace("Aynı mezarlığın","Ekteki 'k31' görselindeki aynı mezarlığın")
    if k=='k80': d=d.replace("Aynı iki kabir","Ekteki 'k78' görselindeki aynı iki kabir")
    if k=='k00': d=d.replace(" Sonraki görsellerde bu kişi aynen kullanılacak.","")
    ek="REFERANS: Ekteki 'k00' görselindeki erkek Kerem'dir; yüzü, saçı, sakalı ve kıyafeti aynen o. Ekteki arka planı kullanma.\n\n" if r=='k00' else ''
    return TEK+ek+"SAHNE: "+d+"\n\n"+o.strip()+"\n\nÇÖZÜNÜRLÜK: En yüksek çözünürlükte (en az 2688x1512) üret."
FS="STYLE LOCK: Keep the realistic cinematic oil-painting look, colors, light and composition of the attached image for the whole clip. No style change, no flicker, no morphing."
FK=FS.replace("realistic cinematic oil-painting look","layered paper-cut look with visible paper texture")
CL="Nothing new appears and nothing disappears. Every object keeps its exact place, shape and size. No angel, ghost, winged being, human-shaped light, light ball, halo or light beam. No corpse, no shroud, no blood. No text, letters, numbers, logo or watermark."
def fl(no,k,ac,cam,lock,snd,end,st=FS):
    s=SUR[str(no)]
    return (no,k,s,f"DURATION: {s} seconds. FORMAT: horizontal 16:9.\nREFERENCE: Use the attached image '{k}' as the exact first frame.\n\n{st}\n\nACTION: {ac}\n\nCAMERA: {cam} One continuous shot. No cuts, no shake, no zoom jumps.\n\nCONTENT LOCK: {lock} {CL}\n\nSOUND: Only natural sound: {snd}. No speech, no voices, no singing, no music.\n\nENDING: {end}")
FL=[
fl(1,'k01',"A thin stream of loose dry soil falls from the edge of the opening above, the grains glitter in the warm light. The warm light in the opening slowly becomes a little weaker.","Locked low angle looking straight up, with a very slow slight pull back.","The grave is empty. No person, no hand, no shovel. The soil walls stay solid and do not move.","dry soil falling softly, faint wind","The last grains fall, dust floats in the light."),
fl(2,'k02',"The two men, seen only from the knees down and from behind, walk slowly away from the camera along the dirt road. Small puffs of dust rise at each step.","Locked low camera at ground level.","Only these two pairs of legs. Upper bodies and faces never enter the frame. The same trousers and the same black shoes all the time. Feet stay on the ground, no sliding.","slow footsteps on dry earth moving away, light evening breeze","The legs are smaller and farther away, still walking."),
fl(3,'k11',"The incoming call light on the phone screen pulses softly. The thumb presses the side button once and the screen turns dark.","Locked close-up.","One hand with five fingers, the same navy sleeve, the same phone. No face. Nothing readable on the screen.","short muffled phone vibration that stops suddenly","The dark phone rests still in the hand."),
fl(4,'k14',"The phone on the wooden table lights up and vibrates twice in place, moving only a tiny bit. Then it lies still and the screen slowly fades to dark.","Locked shot.","The room is empty, nobody enters. The tea glass stays completely still. Nothing readable on the screen.","two short phone vibrations against a wooden table, then a silent room","The screen is dark, the room is still."),
fl(5,'k21',"The single water drop at the lip of the clay jug grows slightly, lets go gently and falls straight down out of the frame.","Locked macro shot.","Only one drop. No second drop, no splash, no hand. The jug does not move.","one soft clear water drop","The lip of the jug is calm and wet in the warm light."),
fl(6,'k36',"The general brightness on the soil wall changes extremely slowly from cold dark blue to a faint warm tone. Nothing else moves.","Completely locked shot.","No visible light source, no moving shadow. The soil does not fall and does not crack. The place stays empty.","near silence, very low natural room tone","The faint warm tone stays steady on the wall."),
fl(7,'k55',"The light over the green valley slowly grows brighter and the thin mist opens, so the far hills become clear. The grass moves a little in the wind.","Very slow smooth push-in toward the open valley.","The dark soil edges on both sides stay solid and do not move. No person, no building, no path appears.","soft open wind growing slightly","A wide, calm, bright valley."),
fl(8,'k78',"The two fresh green palm branches lying on the two graves sway very gently in the breeze, sunlight moves on the leaves.","Locked shot.","No person and no hand at any moment. The branches stay on the graves, they are not lifted or moved. The soil does not change.","dry palm leaves rustling softly, light desert breeze","The branches keep swaying calmly.",FK)]
e=html.escape
def sec(b,alt,p,no): return f'<section><h2>{e(b)}</h2><p>{alt}</p><details><summary>Promptu göster</summary><pre>{e(p)}</pre></details><button>Kopyala</button></section>'
R=lambda r:f'ek: <b class="ref">{r}</b>'
o='<h1>Kabirde İlk Gece: görseller ve klipler</h1><p>Önce <b>k00</b> (Kerem) üretilir, sonra kırmızı yazan ekler promptla birlikte yüklenir. Dosya adları k00, k01 gibi kalsın. Kopyalanan düğme kırmızı olur.</p><p class="git"><a href="#toplu">10\'lu promptlar</a><a href="#tek">Tek tek</a><a href="#flow">Flow klipleri</a></p>'
o+='<h1 id="toplu">1. Gemini, 10\'lu promptlar</h1><p>Hızlı yol budur. 8 kopyalama ile bütün görseller çıkar.</p>'
for i,(ob,L) in enumerate(F,1):
    o+=sec(f'Prompt {i}: {AD[i-1]}',f'{len(L)} görsel: {L[0]} – {L[-1]}',open(O+f'gemini-{i:02d}.txt').read().strip(),i)
o+='<h1 id="tek">2. Gemini, tek tek</h1><p>Yalnız beğenmediğin görseli yeniden üretmek için.</p>'
top={k:ob for ob,L in F for k in L}
for k in ['k00']+sorted(x for x in D if x not in('k00','kapak-b'))+['kapak-b']:
    ob=top[k]
    if k!='k00' and REF.get(k)!='k00': ob=ob.replace(KER,'')
    s,g=SOZ.get(k,('Kerem referansı' if k=='k00' else 'Kapak B: ayak izleri',''))
    o+=sec(f'{k}: {g or s}',(f'Söz: {e(s)}. ' if g else '')+(R(REF[k]) if k in REF else 'ek yok'),tek(k,ob),k)
o+='<h1 id="flow">3. Flow klipleri</h1><p>Önce 360p dene, tutarsa aynı promptla 720p üret.</p>'
for no,k,s,p in FL: o+=sec(f'f{no}: {SOZ[k][1]}',f'Flow, <b>{s} saniye</b>, {R(k)}',p,no)
css="body{font:16px/1.5 system-ui,sans-serif;margin:0 auto;max-width:760px;padding:18px;background:#f4efe3;color:#1f2a24}h1{font-size:23px;margin:28px 0 6px}h2{font-size:18px;margin:0 0 4px}section{background:#fffdf7;border:1px solid #d8cfb8;border-radius:12px;padding:14px;margin:16px 0}pre{white-space:pre-wrap;font:13px/1.45 ui-monospace,monospace;background:#f1ecdd;border-radius:8px;padding:10px;max-height:220px;overflow:auto}button{font:600 16px system-ui;width:100%;min-height:48px;border:0;border-radius:10px;background:#2f5d46;color:#fff}details{margin:0 0 12px}summary{cursor:pointer}p{margin:4px 0 10px}.ref{color:#d00000;font-size:1.15em}.git{display:flex;flex-wrap:wrap;gap:8px}.git a{padding:10px 14px;border:1px solid #2f5d46;border-radius:10px;color:#2f5d46;text-decoration:none;font-weight:600}"
js="""const ad=b=>document.title+b.parentElement.querySelector('h2').textContent,isaret=b=>{b.textContent='Kopyalandı';b.style.background='#c00000'};document.querySelectorAll('button').forEach(b=>{try{if(localStorage.getItem(ad(b)))isaret(b)}catch(e){}b.onclick=()=>{const t=b.parentElement.querySelector('pre').textContent,ok=()=>{isaret(b);try{localStorage.setItem(ad(b),1)}catch(e){}},eski=()=>{const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();if(document.execCommand('copy'))ok();a.remove()};navigator.clipboard?navigator.clipboard.writeText(t).then(ok,eski):eski()}})"""
h=f'<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kabirde İlk Gece</title><style>{css}</style>{o}<script>{js}</script></html>'
for y in ('/home/claude/Kabirde İlk Gece - Görseller ve Klipler.html',O+'promptlar.html'): open(y,'w').write(h)
print(len(h),h.count('<section>'),'bölüm',[ (f[0],f[2]) for f in FL])

Z=[('1. Kâğıt-kesim: hiç gelmeyen 10 görsel',F[6][0],F[6][1]),('2. Kâğıt-kesim: 2 düzeltme',F[7][0],['k77','k83']),('3. Yağlı boya: 5 düzeltme',F[1][0],['k08','k15','k50','k51','k54'])]
o='<h1>Kabirde İlk Gece: kalan 17 görsel</h1><p>3 kopyalama yeter. Ek yok. Her prompt için yeni bir Gemini sohbeti aç, eski hatalar tekrarlanmasın.</p>'
for b,ob,L in Z: o+=sec(b,', '.join(L),BAS.format(n=len(L))+ob+SON+'\n\n'.join(f'{x}) {D[x]}' for x in L)+'\n'+BIT.rstrip(),0)
h=f'<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kabirde İlk Gece: kalan görseller</title><style>{css}</style>{o}<script>{js}</script></html>'
open('/home/claude/Kabirde İlk Gece - Kalan Görseller.html','w').write(h); print(h.count('<section>'),sum(len(L) for *_,L in Z))
REF.pop('k32',None); D['k32']=D['k32'].replace('Aynı mezarlığın','Sade bir mezarlığın')
SIRA=[k for *_,L in Z for k in L]
o='<h1>Kabirde İlk Gece: Flow ile 17 görsel</h1><p>Flow\'da görsel modu, Nano Banana, 16:9, tek çıktı. Kopyala, yapıştır, üret; bitmesini beklemeden sıradakine geç. Ek yok.</p>'
for k in SIRA:
    o+=sec(f'{k}: {SOZ[k][1]}',f'Söz: {e(SOZ[k][0])}',tek(k,top[k]),k)
h=f'<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kabirde İlk Gece: Flow 17 görsel</title><style>{css}</style>{o}<script>{js}</script></html>'
for y in ('/home/claude/Kabirde İlk Gece - Flow 17 Görsel.html',O+'flow-17-gorsel.html'): open(y,'w').write(h)
print(h.count('<section>'),SIRA); assert "Ekteki" not in o and "k14'teki" not in o
print(tek('k66',top['k66'])[:600])
T4=open(O+'flow-son-4.txt').read()
bas,gor=T4.split('GÖRSELLER:\n\n'); ort=bas.split('\n\n',1)[1]
G4=re.findall(r'GÖRSEL \d \((k\d+)\): (.*)',gor); assert [k for k,_ in G4]==['k17','k31','k66','k83']
o='<h1>Kabirde İlk Gece: kalan işler</h1><p>4 görsel ve 8 klip kaldı. Başka iş yok.</p><p class="git"><a href="#a">4 görsel birden</a><a href="#b">4 görsel tek tek</a><a href="#c">8 klip</a></p>'
o+='<h1 id="a">1. Dört görsel, tek prompt</h1><p>Flow\'da Agent açık ya da Gemini\'de. Bu çalışırsa 2. bölümü atla.</p>'+sec('Dördü birden','k17, k31, k66, k83. Ek yok.',T4.strip(),0)
o+='<h1 id="b">2. Aynı dört görsel, tek tek</h1><p>Yalnız toplu prompt dördünü ayrı vermezse. Flow normal mod, 16:9.</p>'
for k,d in G4: o+=sec(f'{k}: {SOZ[k][1]}',f'Söz: {e(SOZ[k][0])}. Ek yok.',TEK+ort.strip().replace('Yalnız maddede "nur" yazıyorsa','Yalnız sahnede "nur" yazıyorsa')+'\n\nSAHNE: '+d+'\n\nEn yüksek çözünürlükte ver.',k)
o+='<h1 id="c">3. Sekiz Flow klibi</h1><p>Kırmızı yazan görsel başlangıç karesi olarak eklenir; sekizi de "Flow Başlangıç Görselleri" ZIP\'inde. Önce 360p dene, tutarsa 720p üret.</p>'
for no,k,s,p in FL: o+=sec(f'f{no}: {SOZ[k][1]}',f'Flow, <b>{s} saniye</b>, {R(k)}',p,no)
h=f'<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kabirde İlk Gece: kalan işler</title><style>{css}</style>{o}<script>{js}</script></html>'
for y in ('/home/claude/Kabirde İlk Gece - Kalan İşler.html',O+'kalan-isler.html'): open(y,'w').write(h)
print('kalan',h.count('<section>'),[(f[1],f[2]) for f in FL])
