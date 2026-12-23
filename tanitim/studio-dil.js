// YouTube Studio > /video/<id>/translations sayfasında çalışır: 7 dilin başlık+açıklama+altyazısı ve Türkçe altyazı.
// Kullanım: window.VID='s18-namaz' ver, bu dosyayı çalıştır, LOG'u izle ('BİTTİ' görünene kadar). Pencere görünür olmalı.
window.W=ms=>new Promise(r=>setTimeout(r,ms));window.LOG=[];
window.UNT=async(f,n=40)=>{for(let i=0;i<n;i++){const r=f();if(r)return r;await W(300)}return null};
window.B=t=>[...document.querySelectorAll('button')].filter(e=>e.offsetParent&&(e.getAttribute('aria-label')||e.innerText).trim()==t);
window.TIK=(t,s='*')=>{const c=[...document.querySelectorAll(s)].filter(e=>e.offsetParent&&e.innerText?.trim()==t);c[c.length-1]?.click()};
window.TA=()=>[...document.querySelectorAll('textarea')].filter(e=>e.offsetParent).length;
if(!window._oc){window._oc=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type=='file'&&window.NEXT){const d=new DataTransfer();d.items.add(window.NEXT);window.NEXT=null;this.files=d.files;this.dispatchEvent(new Event('change',{bubbles:true}));return}return _oc.call(this)}}
window.TBS=()=>[...document.querySelectorAll('[id="textbox"]')].filter(e=>e.offsetParent);
window.YAZ=async(el,m)=>{el.focus();const s=getSelection();s.removeAllRanges();const r=document.createRange();r.selectNodeContents(el);s.addRange(r);document.execCommand('insertText',false,m);await W(500)};
window.SATIR=d=>[...document.querySelectorAll('ytgn-video-translation-row')].find(e=>e.offsetParent&&e.querySelector('button.language-display-name')?.innerText.trim()==d);
window.S=d=>SATIR(d)?.innerText.replace(/\s+/g,' ').trim()||'';
window.DILEKLE=async d=>{const it=()=>[...document.querySelectorAll('tp-yt-paper-item')].find(e=>e.offsetParent&&e.innerText.trim()==d);if(!it()){B('Dil ekle')[0].click();await UNT(it)}it().click();await W(1500)};
window.METIN=async d=>{const x=D[VID].dil[d];if(SATIR(d))SATIR(d).querySelector('button.language-display-name').click();else await DILEKLE(d);await UNT(()=>TBS().length>=2);await W(500);const [a,b]=TBS();await YAZ(a,x.baslik);await YAZ(b,x.aciklama);if(a.innerText.trim()!=x.baslik)throw 'başlık yazılamadı';B('Güncelle')[0].click();await W(3500);await UNT(()=>SATIR(d))};
window.SRT=async m=>{for(let i=0;i<14&&!B('Devam').length;i++){TIK('Dosya yükle');await UNT(()=>B('Devam').length,5)}await W(500);window.NEXT=new File([m],'a.srt',{type:'application/x-subrip'});TIK('Devam','button')};
// Altyazı listesi ekranda en çok ~12 satır çiziyor; satır sayısı yerine ilk satır denetlenir.
window.ALT=async d=>{SATIR(d).querySelector('button.language-display-name').click();await UNT(()=>B('Ekle').length>=2);await W(500);B('Ekle')[1].click();await UNT(()=>B('Taslağı kaydet').length);await W(1500);const m=D[VID].dil[d].srt;await SRT(m);await UNT(()=>TA()>=3);await W(800);const g=[...document.querySelectorAll('textarea')].find(e=>e.offsetParent)?.value.replace(/\s+/g,' ').trim();if(g!=m.split('\n')[2].trim())throw 'ilk satır farklı '+g;B('Yayınla')[0].click();await UNT(()=>!B('Taslağı kaydet').length&&/1 tane/.test(S(d)),60);await W(1200)};
(async()=>{D=await (await fetch('https://raw.githubusercontent.com/SNEYVER42/nur-yolu-videos/main/tanitim/studio-mirac-shorts.json',{cache:'no-store'})).json();
for(let t=0;t<4;t++){let e=0;for(const d of Object.keys(D[VID].dil)){try{if(!/Yayınlandı$/.test(S(d))){e++;await METIN(d)}await W(700);if(!/1 tane/.test(S(d))){e++;await ALT(d)}await W(500)}catch(x){LOG.push('HATA '+d+' '+x);await W(1500)}}if(!e)break}
await W(1000);B('Manuel olarak yükle')[0].click();await SRT(D[VID].srt);await W(5000);
LOG.push('BİTTİ',Object.keys(D[VID].dil).map(S))})().catch(x=>LOG.push('DURDU '+x));
