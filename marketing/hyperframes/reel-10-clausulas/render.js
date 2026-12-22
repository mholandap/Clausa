// node render.js fotos SAIDA.jpg 0,1,2   |   node render.js video PASTA [fps]   (4 navegadores em paralelo)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const [,,modo,saida,arg]=process.argv;
(async()=>{const abre=async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e.message);process.exit(1)});await p.goto('file://'+path.join(__dirname,'index.html'));await p.evaluate(()=>window.pronto);return[b,p]};
 if(modo==='fotos'){const[b,p]=await abre(),ts=arg.split(',').map(Number),d=fs.mkdtempSync('/tmp/f');for(let i=0;i<ts.length;i++){await p.evaluate(t=>seek(t),ts[i]);await p.screenshot({path:`${d}/${String(i).padStart(3,'0')}.png`})}await b.close();
  const c=Math.min(ts.length,+process.argv[5]||6);execFileSync('ffmpeg',['-v','error','-y','-i',d+'/%03d.png','-vf',`scale=${Math.floor(2000/c)}:-2,tile=${c}x${Math.ceil(ts.length/c)}`,'-frames:v','1',saida]);return}
 fs.mkdirSync(saida,{recursive:true});const fps=+arg||60,W=4;await Promise.all([...Array(W)].map(async(_,w)=>{const[b,p]=await abre(),n=Math.round(await p.evaluate(()=>window.DUR)*fps);for(let i=w;i<n;i+=W){await p.evaluate(t=>seek(t),i/fps);await p.screenshot({path:`${saida}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:97})}await b.close()}))})();
