import * as T from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {GTAOPass} from 'three/addons/postprocessing/GTAOPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
export {T};
// W,H: yerleşim birimi (yazı konumları); K: gerçek çizim ölçeği (4/3 → 1440x2560)
const _q=new URLSearchParams(location.search);export const W=+_q.get('w')||1080,H=+_q.get('h')||1920,K=+_q.get('k')||4/3,V=(x,y,z)=>new T.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},lerp=(a,b,u)=>a+(b-a)*u;
export const rng=s=>()=>(s=(s*16807)%2147483647)/2147483647;
export const hash=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s)};
export const noise=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return lerp(lerp(hash(i,j),hash(i+1,j),u),lerp(hash(i,j+1),hash(i+1,j+1),u),v)};
export const fbm=(x,y,n=5)=>{let a=.5,s=0;for(let k=0;k<n;k++){s+=a*noise(x,y);x=x*2.03+17;y=y*2.03+9;a*=.5}return s};
export const M=(color,roughness=.8,metalness=0,o={})=>new T.MeshStandardMaterial({color,roughness,metalness,...o});
export const add=(p,g,m,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{const q=new T.Mesh(g,m);q.position.set(x,y,z);q.rotation.set(rx,ry,rz);q.castShadow=q.receiveShadow=true;p.add(q);return q};
export const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
export function kur({fov=40,bloom=.5,esik=.85,env=.4,poz=1,ao=.8}={}){
  const PW=Math.round(W*K),PH=Math.round(H*K);
  const ren=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});ren.setSize(PW,PH);ren.toneMapping=T.ACESFilmicToneMapping;ren.toneMappingExposure=poz;ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;
  const sc=new T.Scene(),cam=new T.PerspectiveCamera(fov,W/H,.1,2000);
  if(env){sc.environment=new T.PMREMGenerator(ren).fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=env}
  const rt=new T.WebGLRenderTarget(PW,PH,{samples:4,type:T.HalfFloatType}),comp=new EffectComposer(ren,rt);comp.addPass(new RenderPass(sc,cam));
  // köşe/temas gölgesi: yarı ölçekte; saydam nesneler ve arka plan (three onu ortada 2x2 levha olarak çizer) hesaba katılmaz
  if(ao=+(_q.get('ao')??ao)){const a=new GTAOPass(sc,cam,PW,PH);a.blendIntensity=ao;a.updateGtaoMaterial({radius:.6,thickness:1,distanceExponent:1,scale:1,samples:12,screenSpaceRadius:true});const gz=a._visibilityCache;let bg;const geri_=a.restoreVisibility.bind(a);a.restoreVisibility=()=>{geri_();sc.background=bg};a.overrideVisibility=()=>{bg=sc.background;sc.background=null;sc.traverse(o=>{gz.set(o,o.visible);if(o.isPoints||o.isLine||o.isSprite||o.material?.transparent)o.visible=false})};comp.addPass(a);a.setSize(PW/2|0,PH/2|0)}
  if(bloom)comp.addPass(new UnrealBloomPass(new T.Vector2(PW/2,PH/2),bloom,.6,esik));comp.addPass(new OutputPass());
  return{ren,sc,cam,comp}}
export const gunes=(sc,c,g,x,y,z,r=20)=>{const l=new T.DirectionalLight(c,g);l.position.set(x,y,z);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-r,right:r,top:r,bottom:-r,near:.1,far:400});l.shadow.bias=-.0005;l.shadow.normalBias=.04;sc.add(l,l.target);return l};
// kamera anahtarları: [t, [konum], [hedef], fov]; aynı anda iki anahtar = kesme
export const kam=(cam,K,t)=>{let i=0;while(i<K.length-2&&K[i+1][0]<=t)i++;const a=K[i],b=K[i+1],u=ss(a[0],b[0],t),m=(p,q)=>V(...p.map((v,k)=>lerp(v,q[k],u)));cam.position.copy(m(a[1],b[1]));cam.lookAt(m(a[2],b[2]));cam.fov=lerp(a[3],b[3],u);cam.updateProjectionMatrix();cam.updateMatrixWorld()};
// kapalı tüp: noktalar + yarıçaplar (yumuşatılmış), her karede yeniden kurulabilir
export function tup(P,R,n=36,m=16,yas=1){const c=new T.CatmullRomCurve3(P,false,'centripetal'),pos=[],ix=[],L=P.length-1;for(let i=0;i<=n;i++){const u=i/n,p=c.getPoint(u),t=c.getTangent(u),s=V(0,0,1).addScaledVector(t,-t.z).normalize(),w=V().crossVectors(s,t),k=Math.min(L-1,Math.floor(u*L)),r=lerp(R[k],R[k+1],ss(0,1,u*L-k))*(i==0||i==n?.02:1);for(let j=0;j<=m;j++){const a=j/m*6.28319;pos.push(p.x+(s.x*Math.cos(a)*yas+w.x*Math.sin(a))*r,p.y+(s.y*Math.cos(a)*yas+w.y*Math.sin(a))*r,p.z+(s.z*Math.cos(a)*yas+w.z*Math.sin(a))*r)}}
  for(let i=0;i<n;i++)for(let j=0;j<m;j++){const a=i*(m+1)+j,b=a+m+1;ix.push(a,a+1,b,a+1,b+1,b)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(ix);g.computeVertexNormals();return g}
// 2B katman
const o=document.getElementById('o');o.width=Math.round(W*K);o.height=Math.round(H*K);export const g2=o.getContext('2d');g2.scale(K,K);
await document.fonts.add(await new FontFace('F','url(Montserrat.ttf)',{weight:'100 900'}).load());
export const yaz=(s,x,y,z,{a=1,c='#fff',w=800,ara=0,hiza='center',kon='rgba(0,0,0,.55)'}={})=>{if(a<=0)return;g2.save();g2.globalAlpha=a;g2.font=`${w} ${z}px F`;g2.letterSpacing=ara+'px';g2.textAlign=hiza;g2.textBaseline='middle';g2.lineJoin='round';g2.lineWidth=z*.2;g2.strokeStyle=kon;g2.strokeText(s,x,y);g2.fillStyle=c;g2.fillText(s,x,y);g2.restore()};
export const etiket=(s,p,cam,a,{c='#ffe7b0',z=40,dy=-60}={})=>{if(a<=0)return;const v=p.clone().project(cam);if(v.z>1)return;const x=(v.x+1)/2*W,y=(1-v.y)/2*H;if(x<90||x>W-90)a*=.0;g2.save();g2.globalAlpha=a*.8;g2.strokeStyle=c;g2.lineWidth=3;g2.beginPath();g2.moveTo(x,y);g2.lineTo(x,y+dy+z*.6);g2.stroke();g2.restore();yaz(s,x,y+dy,z,{a,c})};
export const io=(t,a,b,d=.35)=>ss(a,a+d,t)*(1-ss(b-d,b,t));
export const bas=(E,alt)=>{E.comp.render();g2.globalAlpha=1;g2.drawImage(E.ren.domElement,0,0,W,H);if(alt){const v=g2.createLinearGradient(0,H*.68,0,H);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,`rgba(0,0,0,${alt})`);g2.fillStyle=v;g2.fillRect(0,H*.68,W,H*.32)}};
export const ver=()=>o.toDataURL('image/jpeg',.94);
// altyazı: [{t, kel:[{text,start,end}]}], 3'er kelime
export const altyazi=(S,t,y=1560)=>{for(const{t:b,kel,c='#fff'}of S){const k=kel.filter(x=>x.text[0]!='[');for(let i=0,s=0;i<k.length;i+=s){s=1;while(s<3&&i+s<k.length&&!/[.,!?]$/.test(k[i+s-1].text))s++;const g=k.slice(i,i+s),n=k[i+s],a=b+g[0].start,z=n?b+n.start:b+g.at(-1).end+.25;if(t>=a&&t<z)yaz(g.map(x=>x.text).join(' '),W/2,y,60,{c,a:ss(a,a+.08,t)})}}};
export{RoundedBoxGeometry as RB}from'three/addons/geometries/RoundedBoxGeometry.js';
export const baslik=(a,b,t,{c='#ffe7b0',z=92,y=250}={})=>{const s=ss(.15,.6,t);yaz(a,W/2,y,z,{a:s,c,w:900});if(b)yaz(b,W/2,y+92,42,{a:ss(.4,.9,t),w:600})};
export const kapan=(t,S)=>{const k=Math.max(1-ss(0,.3,t),ss(S-.35,S,t));if(k>0){g2.fillStyle=`rgba(0,0,0,${k})`;g2.fillRect(0,0,W,H)}};
export const geri=u=>{u=cl(u);return u<=0?0:1+2.2*Math.pow(u-1,3)+1.2*Math.pow(u-1,2)}; // yaylı belirme
export const gok=(sc,L)=>{sc.background=cv(16,512,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);L.forEach(a=>g.addColorStop(...a));c.fillStyle=g;c.fillRect(0,0,w,h)})};
