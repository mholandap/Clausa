// node foto.js f t1,t2,...   |  node foto.js r passo resto  (render de quadros para jpg)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(__dirname,q.url.split('?')[0]);fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':/js$/.test(f)?'text/javascript':/html$/.test(f)?'text/html':'application/octet-stream'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:400,height:400}});p.on('console',m=>/GL Driver/.test(m.text())||console.log(m.text().slice(0,300)));p.on('pageerror',e=>console.log('PE',e.message));
await p.goto(`http://localhost:${s.address().port}/i.html`);await p.waitForFunction('window.pronto',null,{timeout:40000});const um=async(t,f)=>{const u=await p.evaluate(t=>{quadro(t);return jpg()},t);fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'))};
if(process.argv[2]=='p'){let i=0;for(const o of JSON.parse(process.argv[3])){const u=await p.evaluate(o=>{0},o);fs.writeFileSync(`p${i++}.png`,Buffer.from(u.split(',')[1],'base64'))}}
else if(process.argv[2]=='f'){for(const t of process.argv[3].split(','))await um(+t,`f-${(+t).toFixed(2).padStart(6,'0')}.jpg`)}
else{const [,,,n,m,ta,tb]=process.argv;const D=await p.evaluate('DUR'),N=Math.round(D*60);fs.mkdirSync('q',{recursive:true});for(let i=+m;i<N;i+=+n){if(ta&&(i/60<+ta||i/60>=+tb))continue;const f=`q/${String(i).padStart(5,'0')}.jpg`;if(!fs.existsSync(f))await um(i/60,f)}console.log('FIM',N)}
await b.close();process.exit()})()
