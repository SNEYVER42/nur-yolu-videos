// Nur Yolu B3: Halîme'nin keçe çadırı, gece; ön duvar kalkar (kesit), içeride boş minderden yükselen kenarsız nur. İnsan yok. Yatay: BOY=1920x1080.
import{T,V,W,H,cl,ss,lerp,fbm,M,add,cv,kur,gunes,yaz,etiket,bas,ver,g2,rng,kam}from'./ortak.js';
export{ver};export const SURE=8;
const E=kur({fov:36,bloom:.45,esik:.95,env:.08,poz:1.3,ao:.5}),{sc,cam}=E,r=rng(21);
sc.background=new T.Color(0x070a14);sc.fog=new T.Fog(0x070a14,14,40);
// yıldızlar (ay yok)
{const n=1400,p=new Float32Array(n*3);for(let i=0;i<n;i++){const a=r()*Math.PI*2,e=.05+r()*1.2,d=60;p.set([Math.cos(a)*Math.cos(e)*d,Math.sin(e)*d,Math.sin(a)*Math.cos(e)*d-10],i*3)}const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));sc.add(new T.Points(g,new T.PointsMaterial({color:0xdfe6ff,size:.12,sizeAttenuation:true})))}
sc.add(new T.HemisphereLight(0x5a6a98,0x3a2a1a,1.0));const ay=new T.DirectionalLight(0x9fb4e8,1.5);ay.position.set(-8,10,6);sc.add(ay);
// zemin: taşlı toprak
const kum=cv(512,512,(c,w,h)=>{c.fillStyle='#6b5238';c.fillRect(0,0,w,h);for(let i=0;i<5000;i++){c.fillStyle=`rgba(${r()<.5?'40,28,18':'190,160,120'},${r()*.18})`;const s=1+r()*4;c.fillRect(r()*w,r()*h,s,s)}});kum.wrapS=kum.wrapT=T.RepeatWrapping;kum.repeat.set(10,10);
add(sc,new T.PlaneGeometry(80,80).rotateX(-Math.PI/2),new T.MeshStandardMaterial({map:kum,roughness:1}));
for(let i=0;i<0;i++){const a=r()*Math.PI*2,d=5+r()*14,s=.08+r()*.3;add(sc,new T.DodecahedronGeometry(s,0),M(0x5a4634,1),Math.cos(a)*d,s*.4,Math.sin(a)*d-2,r(),r(),r())}
// keçe: siyah-kahve şeritli kumaş
const kece=cv(512,256,(c,w,h)=>{for(let j=0;j<8;j++){c.fillStyle=j%2?'#4a3828':'#352819';c.fillRect(0,j*h/8,w,h/8)}for(let i=0;i<4000;i++){c.fillStyle=`rgba(${r()<.5?'0,0,0':'120,95,70'},${r()*.12})`;c.fillRect(r()*w,r()*h,2,2)}});
const KM=new T.MeshStandardMaterial({map:kece,roughness:1,side:T.DoubleSide}),AH=M(0x6b4a2c,.9);
const GX=7,GZ=4,DH=2.1,YH=1.05;// genişlik, derinlik, orta direk, yan duvar yüksekliği
const DIR=[-2.3,0,2.3];DIR.forEach(x=>add(sc,new T.CylinderGeometry(.05,.06,DH,8),AH,x,DH/2,0));
[-GX/2,GX/2].forEach(x=>[-GZ/2,GZ/2].forEach(z=>add(sc,new T.CylinderGeometry(.04,.05,YH,8),AH,x,YH/2,z)));
// çatı: direklerde tepe, aralarda sarkma
{const g=new T.PlaneGeometry(GX+.4,GZ+.4,70,40);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),kz=1-Math.abs(z)/(GZ/2+.2),dx=Math.min(...DIR.map(d=>Math.abs(x-d))),sark=.22*ss(0,1.15,dx);p.setY(i,YH+(DH-YH)*Math.pow(cl(kz),.8)-sark*cl(kz)+.02*fbm(x*3,z*3,3))}g.computeVertexNormals();add(sc,g,KM)}
// arka ve yan duvarlar
add(sc,new T.PlaneGeometry(GX,YH),KM,0,YH/2,-GZ/2);
[-GX/2,GX/2].forEach(x=>add(sc,new T.PlaneGeometry(GZ,YH),KM,x,YH/2,0,0,Math.PI/2,0));
// ön duvar: üst kenarından menteşeli, kalkar
const on=new T.Group();on.position.set(0,YH,GZ/2);sc.add(on);add(on,new T.PlaneGeometry(GX,YH),KM,0,-YH/2,0);
// iç: hasır, yer yatakları, kil kandil, testi, ortada boş minder
const hasir=cv(256,256,(c,w,h)=>{c.fillStyle='#a8854f';c.fillRect(0,0,w,h);for(let i=0;i<w;i+=6){c.fillStyle=`rgba(80,55,25,${.25+r()*.2})`;c.fillRect(i,0,2,h)}for(let j=0;j<h;j+=6){c.fillStyle=`rgba(255,230,180,${.08+r()*.08})`;c.fillRect(0,j,w,2)}});
add(sc,new T.BoxGeometry(5.6,.03,3.2),new T.MeshStandardMaterial({map:hasir,roughness:1}),0,.015,-.2);
const yatak=(x,z,c1)=>{for(let k=0;k<3;k++)add(sc,new T.BoxGeometry(1.4,.12,.75),M(k%2?c1:0x7a3a2a,1),x,.09+k*.12,z,0,.05*(k-1),0)};yatak(-2.5,-1.3,0xb08a5a);yatak(2.5,-1.3,0x8a6a48);
const minder=add(sc,new T.BoxGeometry(1.1,.14,1.1),M(0x8c5a36,1),-1.15,.1,-.3);
const kandil=new T.Group();kandil.position.set(1.6,.05,.6);sc.add(kandil);add(kandil,new T.SphereGeometry(.13,16,10,0,Math.PI*2,0,Math.PI/2).scale(1.4,.6,1),M(0x9a5a34,.9),0,0,0,Math.PI);add(kandil,new T.CylinderGeometry(.03,.04,.12,8),M(0x9a5a34,.9),.2,.04,0,0,0,-1);
const alev=add(kandil,new T.SphereGeometry(.035,10,8).scale(1,2,1),new T.MeshBasicMaterial({color:new T.Color(3,1.8,.6)}),.24,.14,0);alev.castShadow=false;
const kl=new T.PointLight(0xffa050,3.5,6,1.4);kl.position.set(1.84,.35,.6);kl.castShadow=true;sc.add(kl);
add(sc,new T.LatheGeometry([[0,0],[.16,.02],[.22,.18],[.2,.34],[.09,.44],[.08,.52],[.11,.56]].map(([a,b])=>new T.Vector2(a,b)),20),M(0x8a4f2c,.9),-1.7,0,.5);
// nur: boş minderden yükselen kenarsız ışıma (top değil): dikey uzun yumuşak katmanlar + yükselen zerreler
const nurT=cv(128,256,(c,w,h)=>{c.scale(1,2);const g=c.createRadialGradient(w/2,h*.41,1,w/2,h*.3,w*.48);g.addColorStop(0,'rgba(255,250,235,1)');g.addColorStop(.25,'rgba(255,225,160,.55)');g.addColorStop(.6,'rgba(255,190,110,.15)');g.addColorStop(1,'rgba(255,170,90,0)');c.fillStyle=g;c.fillRect(0,0,w,h/2)});
const nur=[];for(let k=0;k<3;k++){const s=new T.Sprite(new T.SpriteMaterial({map:nurT,color:new T.Color(1.6,1.45,1.2),transparent:true,depthWrite:false,blending:T.AdditiveBlending,opacity:0}));s.position.set(-1.15,.9+k*.05,-.3);s.scale.set(1.3+k*.45,1.9+k*.45,1);sc.add(s);nur.push(s)}
const NZ=220,zp=new Float32Array(NZ*3),zs=[];for(let i=0;i<NZ;i++){zs.push([r()*Math.PI*2,r()*.45,r()]);}const zg=new T.BufferGeometry();zg.setAttribute('position',new T.BufferAttribute(zp,3));
const zer=new T.Points(zg,new T.PointsMaterial({color:new T.Color(2.4,2,1.3),size:.035,transparent:true,depthWrite:false,blending:T.AdditiveBlending,opacity:0}));sc.add(zer);
const nl=new T.PointLight(0xffd59a,0,9,1.4);nl.position.set(-1.15,.8,-.3);nl.castShadow=true;sc.add(nl);
export function kare(t){
  const ac=ss(1.2,3.6,t);on.rotation.x=-ac*2.95;
  const n=ss(2.8,5.2,t);nur.forEach((s,k)=>{s.material.opacity=n*(.85-k*.2)*(1+.06*Math.sin(t*2.3+k));s.position.y=.95+k*.05+.04*Math.sin(t*1.3+k)});nl.intensity=n*4.5;
  for(let i=0;i<NZ;i++){const[a,d,f]=zs[i],u=(f+t*.12)%1;zp.set([-1.15+Math.cos(a+u*2)*d*(1-u*.4),.15+u*1.35,-.3+Math.sin(a+u*2)*d*(1-u*.4)],i*3)}zg.attributes.position.needsUpdate=true;zer.material.opacity=n*.8;
  alev.scale.set(1,1+.15*Math.sin(t*17),1);kl.intensity=3.5+.25*Math.sin(t*13);
  kam(cam,[[0,[0,2.0,9.5],[0,1,0],36],[3.5,[-.4,1.15,6.8],[-.5,.85,-.3],36],[8,[-.7,.85,4.4],[-1.1,.9,-.4],36]],t);
  bas(E,.45);
  const ea=ss(1.6,2.4,t)*(1-ss(5.2,5.8,t));
  etiket('KEÇE ÖRTÜ',V(-3,1.25,1.6),cam,ea,{z:28,dy:-40});etiket('DİREKLER',V(2.3,1.6,0),cam,ea,{z:28,dy:-40});etiket('KİL KANDİL',V(1.7,.3,.6),cam,ss(2.4,3,t)*(1-ss(5.2,5.8,t)),{z:28,dy:-50});
  const ta=ss(.3,1,t)*(1-ss(3.4,4,t));yaz('SERÂT VADİSİ',W/2,90,32,{a:ta,c:'#d9b36a',ara:16,w:600});yaz('HALÎME\'NİN ÇADIRI',W/2,150,62,{a:ta,c:'#ffe7b0',w:900});
  const k=1-ss(0,.5,t);if(k>0){g2.fillStyle=`rgba(0,0,0,${k})`;g2.fillRect(0,0,W,H)}}
