// Nur Yolu B3: Mekke → Serât vadisi (Benî Sa'd yurdu). Yatay: BOY=1920x1080. Km sayacı yok (mesafe doğrulanmadı).
import{T,V,W,H,cl,ss,lerp,fbm,M,add,kur,gunes,yaz,etiket,bas,ver,g2,rng}from'./ortak.js';import feature from'/node_modules/topojson-client/src/feature.js';
export{ver};export const SURE=10;
const E=kur({fov:34,bloom:.16,esik:1,env:.25,poz:1.15}),{sc,cam}=E;sc.background=new T.Color(0x2a3242);sc.fog=new T.Fog(0x2a3242,70,200);
const L0=37.2,L1=44.6,B0=18.2,B1=25.8,S=8,KX=Math.cos(21.7*Math.PI/180),X=l=>(l-40.3)*S*KX,Z=b=>-(b-21.8)*S,NX=1100,NZ=Math.round(NX*(B1-B0)/((L1-L0)*KX));
// kara maskesi (Natural Earth, kamu malı)
const top=await(await fetch('/node_modules/world-atlas/land-50m.json')).json(),geo=feature(top,top.objects.land);
const cm=document.createElement('canvas');cm.width=NX;cm.height=NZ;const c=cm.getContext('2d',{willReadFrequently:true});c.fillStyle='#000';c.fillRect(0,0,NX,NZ);c.fillStyle='#fff';
const px=l=>(l-L0)/(L1-L0)*NX,py=b=>(B1-b)/(B1-B0)*NZ;c.beginPath();for(const f of geo.features||[geo]){const G=f.geometry;for(const P of G.type=='Polygon'?[G.coordinates]:G.coordinates)for(const r of P){r.forEach(([l,b],i)=>i?c.lineTo(px(l),py(b)):c.moveTo(px(l),py(b)));c.closePath()}}c.fill('evenodd');
const oku=f=>{const q=document.createElement('canvas');q.width=NX;q.height=NZ;const d=q.getContext('2d');d.filter=f;d.drawImage(cm,0,0);return d.getImageData(0,0,NX,NZ).data};const ms=oku('blur(1px)'),mg=oku('blur(14px)');
// Serât dağları (Hicaz sırtı): Mekke'nin doğusunda kuzey-güney uzanan yüksek sırt; doğusu yayla
const SIRT=[[39.7,24.9],[40.05,23.4],[40.35,22.2],[40.55,21.2],[40.95,20.0],[41.5,18.8]];
const sirtUz=(l,b)=>{let d=1e9,s=0;for(let i=0;i<SIRT.length-1;i++){const[ax,ay]=SIRT[i],[bx,by]=SIRT[i+1],u=cl(((l-ax)*(bx-ax)+(b-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2)),e=Math.hypot((l-ax-u*(bx-ax))*KX,b-ay-u*(by-ay));if(e<d){d=e;s=((l-ax)*(by-ay)-(b-ay)*(bx-ax))<0?-1:1}}return[d,s]};
const HT=new Float32Array(NX*NZ);
for(let j=0;j<NZ;j++)for(let i=0;i<NX;i++){const k=j*NX+i,m=ms[k*4]/255,g=mg[k*4]/255,l=L0+(i+.5)/NX*(L1-L0),b=B1-(j+.5)/NZ*(B1-B0);
  const[d,yon]=sirtUz(l,b),r=1-Math.abs(2*fbm(l*3,b*3,5)-1)*1.5,n=fbm(l*1.6+5,b*1.6,4);
  const sirt=2.1*Math.exp(-((d/.28)**2))*(.55+.7*cl(r)),yayla=yon<0?0:.85*ss(0,1.4,d),tihama=ss(.15,.95,g);
  HT[k]=m<.5?-.06:.06+tihama*(.18+n*.55+sirt+yayla*(.7+.3*n))+fbm(l*14,b*14,3)*.09*tihama}
const yuk=(l,b)=>HT[cl(Math.round(py(b)),0,NZ-1)*NX+cl(Math.round(px(l)),0,NX-1)];
{const G=new T.PlaneGeometry((L1-L0)*S*KX,(B1-B0)*S,NX-1,NZ-1);G.rotateX(-Math.PI/2);G.translate(X((L0+L1)/2),0,Z((B0+B1)/2));const p=G.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,HT[i]);G.computeVertexNormals();
  const n=G.attributes.normal,C=new Float32Array(p.count*3),q=new T.Color(),A=new T.Color(0x9a6a3c),S2=new T.Color(0xd8b27a),D=new T.Color(0x4a2e1a),K2=new T.Color(0x6e4a34);
  for(let i=0;i<p.count;i++){const y=p.getY(i),l=L0+(i%NX)/NX*(L1-L0),b=B1-Math.floor(i/NX)/NZ*(B1-B0),f=fbm(l*2,b*2,4);q.copy(S2).lerp(A,ss(.3,1.1,y)).lerp(K2,ss(1.4,2.4,y+f*.4)).lerp(D,(1-ss(.55,.9,n.getY(i)))*.75);C.set([q.r,q.g,q.b],i*3)}
  G.setAttribute('color',new T.BufferAttribute(C,3));add(sc,G,new T.MeshStandardMaterial({vertexColors:true,roughness:.96}))}
add(sc,new T.PlaneGeometry(300,300).rotateX(-Math.PI/2),M(0x1f5a80,.35,.2),0,-.02,0);
const sun=gunes(sc,0xffd6a0,4.6,-30,8,-14,45);sc.add(new T.HemisphereLight(0xb8c8e8,0x3a2a18,.55));sun.target.position.set(0,0,0);
// rota: Mekke → Serât (Evtâs yakınları; kesin yer bilinmediği için yaklaşık)
const MEK=[39.826,21.423],SER=[40.72,22.02];
const ARA=[MEK,[40.05,21.52],[40.3,21.68],[40.5,21.86],SER];
const eg=new T.CatmullRomCurve3(ARA.map(a=>V(X(a[0]),0,Z(a[1]))),false,'centripetal'),N=300,PT=eg.getSpacedPoints(N).map(p=>{const l=p.x/(S*KX)+40.3,b=21.8-p.z/S;let y=0;for(const[a,d]of[[0,0],[.04,0],[-.04,0],[0,.04],[0,-.04]])y=Math.max(y,yuk(l+a,b+d));return p.setY(y)});
for(let k=0;k<4;k++)for(let i=1;i<N;i++)PT[i].y=(PT[i-1].y+PT[i].y+PT[i+1].y)/3;PT.forEach(p=>p.y+=.12);
const alt=new T.CatmullRomCurve3(PT),tg=new T.TubeGeometry(alt,N,.11,10),yol=add(sc,tg,new T.MeshBasicMaterial({color:new T.Color(1.9,1.1,.3)}));yol.castShadow=yol.receiveShadow=false;
const bas_=add(sc,new T.SphereGeometry(.13,20,14),new T.MeshBasicMaterial({color:new T.Color(3,2.2,1)}));bas_.castShadow=false;const isik=new T.PointLight(0xffc060,10,6,1.6);sc.add(isik);
const pin=[MEK,SER].map((s,i)=>{const g=new T.Group(),p=PT[i?N:0];g.position.copy(p);sc.add(g);const m=new T.MeshBasicMaterial({color:new T.Color(2,1.4,.55)});add(g,new T.CylinderGeometry(.03,.03,1.1,8),m,0,.55,0).castShadow=false;add(g,new T.SphereGeometry(.12,16,12),m,0,1.15,0).castShadow=false;add(g,new T.TorusGeometry(.38,.035,8,40).rotateX(Math.PI/2),m,0,.04,0).castShadow=false;return g});
const r=rng(7),tz=new Float32Array(700*3);for(let i=0;i<700;i++)tz.set([(r()-.5)*60,.5+r()*7,(r()-.5)*40],i*3);const tG=new T.BufferGeometry();tG.setAttribute('position',new T.BufferAttribute(tz,3));const toz=new T.Points(tG,new T.PointsMaterial({color:0xffd59a,size:.06,transparent:true,opacity:.45}));sc.add(toz);
const ilerle=t=>{const u=cl((t-2.2)/5.3);return u*u*(3-2*u)};
const KIZ=V(X(38.6),0,Z(21.4)),TAI=V(X(40.415),yuk(40.415,21.27)+.1,Z(21.27)),CID=V(X(39.17),yuk(39.17,21.54)+.1,Z(21.54)),MP=PT[0],SP=PT[N];
export function kare(t){const u=ilerle(t),p=alt.getPoint(u);tg.setDrawRange(0,Math.floor(u*N)*10*6);bas_.position.copy(p);bas_.visible=u>0&&u<1;bas_.scale.setScalar(1+.15*Math.sin(t*9));isik.position.copy(p).add(V(0,.8,0));isik.intensity=u>0?10:0;toz.position.x=-t*.25;
  pin[0].scale.setScalar(Math.max(.001,ss(1.0,1.8,t)));pin[1].scale.setScalar(Math.max(.001,ss(7.0,7.8,t)));
  // kamera: geniş Hicaz → rotayı yandan izle → Serât üstünde yavaş dur
  const mid=V().lerpVectors(MP,SP,.5),a=ss(0,3,t),b=ss(6.5,10,t);
  const C0=V(mid.x-3,26,mid.z+26),C1=V(mid.x-2,11,mid.z+11.5),C2=V(SP.x-3.5,7,SP.z+7.5);
  const H0=V(mid.x,0,mid.z-3),H1=V(mid.x,.4,mid.z-1),H2=V(SP.x,.6,SP.z);
  cam.position.copy(C0.clone().lerp(C1,a).lerp(C2,b));cam.lookAt(H0.clone().lerp(H1,a).lerp(H2,b));cam.fov=34;sc.fog.near=lerp(60,90,a);sc.fog.far=lerp(160,220,a);cam.updateProjectionMatrix();cam.updateMatrixWorld();
  bas(E,.3);
  etiket('MEKKE',pin[0].position.clone().add(V(0,1.3,0)),cam,ss(1.4,2,t),{z:52,dy:-60});
  etiket('SERÂT VADİSİ',pin[1].position.clone().add(V(0,1.3,0)),cam,ss(7.3,7.9,t),{z:52,dy:-60});
  etiket('KIZILDENİZ',KIZ,cam,ss(.6,1.4,t)*(1-ss(3,4,t))*.8,{z:40,dy:-10,c:'#d7e8f5'});
  etiket('Tâif',TAI,cam,ss(.8,1.5,t)*.75,{z:30,dy:-24,c:'#f3e6cc'});etiket('Cidde',CID,cam,ss(.8,1.5,t)*(1-ss(3,4,t))*.75,{z:30,dy:-24,c:'#f3e6cc'});
  const ta=ss(.3,1,t)*(1-ss(6,6.8,t));yaz('BENÎ SA\'D YURDU',W/2,90,34,{a:ta,c:'#d9b36a',ara:16,w:600});yaz('MEKKE → SERÂT VADİSİ',W/2,150,62,{a:ta,c:'#ffe7b0',w:900});
  yaz('Mekke\'nin doğusu, Evtâs yakınları',W/2,H-70,32,{a:ss(7.8,8.5,t),c:'#eee3cc',w:600});
  const k=1-ss(0,.5,t);if(k>0){g2.fillStyle=`rgba(0,0,0,${k})`;g2.fillRect(0,0,W,H)}}
