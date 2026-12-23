// YouTube Studio > /video/<id>/translations sayfasında çalışır: 7 dilin başlık+açıklama+altyazısı ve Türkçe altyazı.
// Kullanım: kodu sayfa konsoluna yapıştır, KOS('s20-mescid') çağır, LOG'u izle ('BİTTİ' görünene kadar). Pencere görünür olmalı.
window.W=ms=>new Promise(r=>setTimeout(r,ms));window.LOG=[];
window.UNT=async(f,n=40)=>{for(let i=0;i<n;i++){const r=f();if(r)return r;await W(300)}return null};
window.B=t=>[...document.querySelectorAll('button')].filter(e=>e.offsetParent&&(e.getAttribute('aria-label')||e.innerText).trim()==t);
window.TIK=(t,s='*')=>{const c=[...document.querySelectorAll(s)].filter(e=>e.offsetParent&&e.innerText?.trim()==t);c[c.length-1]?.click()};
window.TAS=()=>[...document.querySelectorAll('textarea')].filter(e=>e.offsetParent);
if(!window._oc){window._oc=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type=='file'&&window.NEXT){const d=new DataTransfer();d.items.add(window.NEXT);window.NEXT=null;this.files=d.files;this.dispatchEvent(new Event('change',{bubbles:true}));return}return _oc.call(this)}}
window.TBS=()=>[...document.querySelectorAll('[id="textbox"]')].filter(e=>e.offsetParent);
window.YAZ=async(el,m)=>{el.focus();const s=getSelection();s.removeAllRanges();const r=document.createRange();r.selectNodeContents(el);s.addRange(r);document.execCommand('insertText',false,m);await W(500)};
window.SATIR=d=>[...document.querySelectorAll('ytgn-video-translation-row')].find(e=>e.offsetParent&&e.querySelector('button.language-display-name')?.innerText.trim()==d);
window.S=d=>SATIR(d)?.innerText.replace(/\s+/g,' ').trim()||'';
window.ACIK=()=>B('Taslağı kaydet').length||TBS().length||B('Devam').length;
window.TEMIZ=async()=>{for(let i=0;i<6&&ACIK();i++){if(B('İptal').length){B('İptal')[0].click();await W(900)}const k=[...document.querySelectorAll('[aria-label="Kapat"]')].filter(e=>e.offsetParent);(k[k.length-1]?.querySelector('button')||k[k.length-1])?.click();await W(1500);[...document.querySelectorAll('button')].find(e=>e.offsetParent&&/sil|çık|vazgeç/i.test(e.innerText)&&e.innerText.length<30)?.click();await W(1200)}if(ACIK())throw 'pencere kapanmadı'};
window.DILEKLE=async d=>{const it=()=>[...document.querySelectorAll('tp-yt-paper-item')].find(e=>e.offsetParent&&e.innerText.trim()==d);if(!it()){(await UNT(()=>B('Dil ekle')[0])).click();await UNT(it)}it().click();await W(1500)};
window.AC=async d=>{await TEMIZ();if(SATIR(d))SATIR(d).querySelector('button.language-display-name').click();else await DILEKLE(d);await UNT(()=>TBS().length>=2);await W(600)};
window.METIN=async d=>{const x=D[VID].dil[d];await AC(d);const [a,b]=TBS();await YAZ(a,x.baslik);await YAZ(b,x.aciklama);if(a.innerText.trim()!=x.baslik)throw 'başlık yazılamadı';(await UNT(()=>B('Güncelle')[0])).click();await W(3500);await UNT(()=>SATIR(d)&&!ACIK())};
window.SRT=async m=>{for(let i=0;i<14&&!B('Devam').length;i++){TIK('Dosya yükle');await UNT(()=>B('Devam').length,5)}await W(500);window.NEXT=new File([m],'a.srt',{type:'application/x-subrip'});TIK('Devam','button')};
// Altyazı listesi ekranda en çok ~12 satır çiziyor; satır sayısı yerine ilk satır denetlenir.
window.ALT=async d=>{await AC(d);await UNT(()=>B('Ekle').length>=2);const e=B('Ekle');if(e.length<2)throw 'Ekle '+e.length+' '+[...document.querySelectorAll('button')].filter(x=>x.offsetParent).map(x=>x.innerText.trim()).slice(-8);e[1].click();await UNT(()=>B('Taslağı kaydet').length);await W(1500);const m=D[VID].dil[d].srt;await SRT(m);await UNT(()=>TAS().length>=3);await W(800);const g=TAS()[0]?.value.replace(/\s+/g,' ').trim();if(g!=m.split('\n')[2].trim())throw 'ilk satır farklı '+g;(await UNT(()=>B('Yayınla')[0])).click();await UNT(()=>!B('Taslağı kaydet').length&&/tane/.test(S(d)),60);await W(1200)};
window.KOS=async v=>{window.VID=v;window.LOG=[v];for(let t=0;t<5;t++){let e=0;for(const d of Object.keys(D[VID].dil)){try{if(!/Yayınlandı$/.test(S(d))){e++;await METIN(d)}await W(700);if(!/tane/.test(S(d))){e++;await ALT(d)}LOG.push(d);await W(400)}catch(x){LOG.push('HATA '+d+' '+x);await W(1200)}}if(!e)break}
await TEMIZ();B('Manuel olarak yükle')[0].click();await SRT(D[VID].srt);await W(6000);LOG.push('BİTTİ',Object.keys(D[VID].dil).map(S))};
(async()=>{D=await (await fetch('https://raw.githubusercontent.com/SNEYVER42/nur-yolu-videos/main/tanitim/studio-mirac-shorts.json',{cache:'no-store'})).json()})();
