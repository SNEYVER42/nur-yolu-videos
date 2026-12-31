// Nur Yolu: YouTube Studio > video > Diller sayfasında tr altyazı + ar/id/fr altyazı, başlık, açıklama ekler (why-videos araclar/studio_dil.js uyarlaması).
// Kullanım: window.kod=await (await fetch('<bu dosyanın raw adresi>')).text()  sonra  (0,eval)(kod);hepsi('<shorts adı>')
// Durum: olan, adim, bitti. Yarıda kalırsa yeniden çağır, biten dili atlar.
(()=>{const w=window,RW='https://raw.githubusercontent.com/SNEYVER42/nur-yolu-videos/main/tanitim/shorts-ocak-diller/';
w.DL={tr:'Türkçe',ar:'Arapça',id:'Endonezce',fr:'Fransızca'};
w.uy=ms=>new Promise(r=>setTimeout(r,ms));w.gor=e=>e&&e.getBoundingClientRect().width>0;
w.bek=(f,ms=20000)=>new Promise((r,j)=>{const t=Date.now();(function d(){let x;try{x=f()}catch(e){}if(x)r(x);else if(Date.now()-t>ms)j('zaman '+f);else setTimeout(d,250)})()});
const P=()=>[...document.querySelectorAll('tp-yt-paper-dialog')].filter(gor),nm=s=>s.replace(/[\u200b\s]+/g,' ').trim();
w.L=()=>P().find(e=>e.closest('ytgn-language-dialog'));w.C=()=>P().find(e=>/Altyazı önizlemesi|Taslağı kaydet/.test(e.innerText));
const dgm=(k,s)=>[...k.querySelectorAll('button')].find(b=>gor(b)&&b.innerText.trim()==s&&!b.disabled);
w.satir=d=>[...document.querySelectorAll('ytgn-video-translation-row')].find(r=>r.innerText.trim().split('\n')[0].trim()==d);
let yakala,okl=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type=='file'){yakala=this;return}return okl.call(this)}; // dosya penceresi açılmasın
const yaz=(e,t)=>{e.focus();const s=getSelection(),r=document.createRange();s.removeAllRanges();r.selectNodeContents(e);s.addRange(r);document.execCommand('insertText',false,t)};
const ac=async k=>{const s=satir(DL[k]);if(s)[...s.querySelectorAll('button')].find(e=>(e.getAttribute('aria-label')||e.innerText).trim()==DL[k]).click();
 else{(await bek(()=>[...document.querySelectorAll('button')].find(b=>gor(b)&&b.innerText.trim()=='Dil ekle'))).click();(await bek(()=>[...document.querySelectorAll('tp-yt-paper-item')].filter(gor).find(e=>e.innerText.trim()==DL[k]))).click()}
 await bek(()=>L()&&L().innerText.trim().startsWith(DL[k]));await uy(1200)};
const alt=async(n,k)=>{const r=await fetch(`${RW}${n}/${k}.ytt`);if(!r.ok)throw 'ytt '+r.status;const tx=await r.text();
 const u=await bek(()=>P().find(e=>/^Yüklenecek altyazı/.test(e.innerText.trim())));u.querySelector('[name=with-timing]').click();await uy(300);yakala=null;dgm(u,'Devam').click();await bek(()=>yakala);
 const d=new DataTransfer();d.items.add(new File([tx],k+'.ytt',{type:'text/xml'}));yakala.files=d.files;yakala.dispatchEvent(new Event('change',{bubbles:true}));
 const ilk=nm((tx.match(/<p [^>]*>[\s\S]*?<\/p>/g)||[]).map(p=>nm(p.replace(/<[^>]+>/g,''))).find(Boolean)),es=()=>[...C().querySelectorAll('textarea')].filter(gor).map(e=>nm(e.value));
 await bek(()=>es().length>2);await uy(500);if(!C().innerText.trim().startsWith(DL[k])||es()[0]!=ilk)throw 'altyazı uymuyor '+es()[0]+' / '+ilk};
const dil=async(n,k)=>{adim=k+' altyazı';
 if(!/1 tane yayınlandı/.test(satir(DL[k])?.innerText||'')){await ac(k);L().querySelector('#language-details-text-button-subtitles button').click();await bek(()=>C()&&/Dosya yükle/.test(C().innerText));await uy(900);
  [...C().querySelectorAll('*')].filter(e=>gor(e)&&/^\s*Dosya yükle\s*$/.test(e.innerText||'')).at(-1).click();await alt(n,k);await uy(500);(await bek(()=>dgm(C(),'Yayınla'))).click();await bek(()=>!C()&&/1 tane yayınlandı/.test(satir(DL[k])?.innerText||''),25000);await uy(1200)}
 adim=k+' metin';if(k=='tr')return;if(/Yayınlandı/.test(satir(DL[k]).innerText))return;
 if(!L())await ac(k);const kb=[...L().querySelectorAll('#textbox')].filter(gor),m=J[n][k];yaz(kb[0],m.baslik);await uy(300);yaz(kb[1],m.aciklama);await uy(500);
 if(nm(kb[0].innerText)!=nm(m.baslik)||nm(kb[1].innerText)!=nm(m.aciklama)||!L().innerText.trim().startsWith(DL[k]))throw 'metin uymuyor';
 (await bek(()=>dgm(L(),'Güncelle'))).click();await bek(()=>!L(),60000);await bek(()=>/Yayınlandı/.test(satir(DL[k]).innerText),25000)};
w.hepsi1=async n=>{w.olan=[];w.bitti='';w.adim='';w.J=await (await fetch(RW+'diller.json')).json();for(const k in DL)try{await dil(n,k);olan.push(k)}catch(e){bitti='HATA '+k+' '+adim+' '+e+' '+(P().at(-1)?.innerText||'').slice(0,150);return}bitti='BITTI'};
w.hepsi=async n=>{for(let i=0;i<4;i++){await hepsi1(n);if(bitti=='BITTI')return;await uy(4000)}}})(); // sekme arkadayken pencere geç açılabiliyor, 4 kez dener
