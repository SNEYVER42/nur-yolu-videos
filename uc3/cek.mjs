// node cek.mjs <sahne> still 1,2,3  → out/<sahne>.jpg şerit | node cek.mjs <sahne> <parça> <toplam> → out/<sahne>/0000.jpg
import http from'http';import fs from'fs';import path from'path';import{execFileSync}from'child_process';import puppeteer from'puppeteer-core';
const[s,a,b]=process.argv.slice(2),K=path.resolve('.'),tip={'.html':'text/html','.js':'text/javascript','.json':'application/json'};
const sv=http.createServer((q,r)=>{const f=path.join(K,decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(K)||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':tip[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0,'127.0.0.1');await new Promise(r=>sv.on('listening',r));
const br=await puppeteer.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--no-sandbox',...(process.env.VK_ICD_FILENAMES?['--use-angle=vulkan','--enable-features=Vulkan']:['--use-angle=swiftshader','--enable-unsafe-swiftshader']),'--ignore-gpu-blocklist'],protocolTimeout:600000});const p=await br.newPage();let hata=0;
p.on('console',m=>{if(m.type()=='error'&&!/favicon|404/.test(m.text())){hata=1;console.log('HATA',m.text().slice(0,900))}});p.on('pageerror',e=>{hata=1;console.log('HATA',e.message)});
await p.goto(`http://127.0.0.1:${sv.address().port}/index.html?s=${s}&w=${(process.env.BOY||'1080x1920').replace('x','&h=')}${process.env.AO?'&ao='+process.env.AO:''}`);try{await p.waitForFunction('window.ready',{timeout:hata?1000:120000})}catch(e){console.log('açılmadı');process.exit(1)}
const sure=await p.evaluate('sure'),FPS=+process.env.FPS||30,n=Math.round(sure*FPS),al=async(t,f)=>fs.writeFileSync(f,Buffer.from((await p.evaluate(`seek(${t})`)).split(',')[1],'base64'));
console.log('çizici',await p.evaluate(()=>{const g=document.createElement('canvas').getContext('webgl2');return g.getParameter(g.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)}));
const t0=Date.now();let say=0;
if(a=='still'){fs.mkdirSync('out/st',{recursive:true});const L=b.split(',');for(const f of fs.readdirSync('out/st'))if(f.startsWith(s))fs.unlinkSync('out/st/'+f);for(const[i,t]of L.entries()){await al(+t,`out/st/${s}${i}.jpg`);say++}
execFileSync('ffmpeg',['-loglevel','error','-y','-start_number','0','-i',`out/st/${s}%d.jpg`,'-vf',`scale=400:-2,tile=${L.length}x1`,'-frames:v','1',`out/${s}.jpg`])}
else{fs.mkdirSync('out/'+s,{recursive:true});for(let i=+a;i<n;i+=+b){await al(i/FPS,`out/${s}/${String(i).padStart(4,'0')}.jpg`);say++}}
console.log(s,'süre',sure,'kare',say,'sn/kare',((Date.now()-t0)/1000/say).toFixed(2));await br.close();process.exit(hata)
