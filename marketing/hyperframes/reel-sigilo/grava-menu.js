const {chromium}=require('playwright');const fs=require('fs');
let MOCK=fs.readFileSync('/home/user/Clausa/marketing/demo-app/render-demo.js','utf8').match(/const MOCK=`([\s\S]*?)`;/)[1];
MOCK=MOCK.replace("user_metadata:{nome:'Você'}","user_metadata:{nome:'Pedro'}");
const OUT=process.argv[2];const PASTA=OUT+'/q3';fs.mkdirSync(PASTA,{recursive:true});
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5,isMobile:true,hasTouch:true});
const path=require('path');const RAIZ='/home/user/Clausa';
const TIPOS={'.html':'text/html','.js':'text/javascript','.css':'text/css','.png':'image/png','.svg':'image/svg+xml','.json':'application/json','.webmanifest':'application/manifest+json','.woff2':'font/woff2','.jpg':'image/jpeg'};
await c.route('http://clausa.local/**',r=>{const u=new URL(r.request().url());const f=path.join(RAIZ,decodeURIComponent(u.pathname));
  if(!f.startsWith(RAIZ)||!fs.existsSync(f)||fs.statSync(f).isDirectory())return r.fulfill({status:404,body:''});
  r.fulfill({status:200,contentType:TIPOS[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)})});
await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:MOCK}));
await c.addInitScript(()=>{try{localStorage.clear()}catch(e){}});
const p=await c.newPage();await p.goto('http://clausa.local/app.html',{waitUntil:'networkidle'});await p.waitForTimeout(1200);
await p.addStyleTag({content:'#dedo{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(255,138,51,.35);border:3px solid #FF8A33;pointer-events:none;z-index:99999;opacity:0;transition:opacity .15s,transform .25s}#dedo.on{opacity:1;transform:scale(.8)}'});
await p.evaluate(()=>{const d=document.createElement('div');d.id='dedo';document.body.appendChild(d)});
const w=ms=>p.waitForTimeout(ms);
async function tocaEl(el){const bx=await el.boundingBox();await p.evaluate(([x,y])=>{const d=document.getElementById('dedo');d.style.left=x+'px';d.style.top=y+'px';d.classList.add('on')},[bx.x+bx.width/2,bx.y+bx.height/2]);await w(380);await el.click();await w(150);await p.evaluate(()=>document.getElementById('dedo').classList.remove('on'))}
const toca=async sel=>tocaEl(await p.$(sel));
// prepara (fora da gravação): contrato analisado e salvo
await p.click('#ex');await w(400);await p.click('#send');await w(6000);
await p.evaluate(()=>{const s=document.createElement('div');s.style.cssText='position:fixed;left:0;top:0;width:1px;height:1px;opacity:.01;z-index:99999';document.body.appendChild(s);let k=0;setInterval(()=>{s.style.transform='translateX('+(k++%2)+'px)'},33)});
const cdp=await c.newCDPSession(p);let n=0;const tempos=[];const t0=Date.now();
cdp.on('Page.screencastFrame',async f=>{const i=n++;fs.writeFileSync(`${PASTA}/f${String(i).padStart(5,'0')}.jpg`,Buffer.from(f.data,'base64'));tempos.push((Date.now()-t0)/1000);try{await cdp.send('Page.screencastFrameAck',{sessionId:f.sessionId})}catch(e){}});
await cdp.send('Page.startScreencast',{format:'jpeg',quality:92,maxWidth:1080,maxHeight:1920,everyNthFrame:1});
await w(600);
await toca('#menu'); await w(1200);
const botoes=await p.$$('button');let dots=null;
for(const d of botoes){const t=((await d.textContent())||'').trim();if(await d.isVisible()&&/^(⋯|…|\.\.\.)$/.test(t)){dots=d;break}}
if(dots){await tocaEl(dots);}else console.log('sem botao ⋯');
await w(1500);
const sig=await p.$('button[data-a="sig"]');
if(sig&&await sig.isVisible()){await tocaEl(sig);}else console.log('sem opcao sigilo');
await w(700);
if(await p.$('#mok')&&await p.isVisible('#mok')){await toca('#mok');}
await w(2500);
await cdp.send('Page.stopScreencast');await w(300);
fs.writeFileSync(OUT+'/tempos3.json',JSON.stringify(tempos));console.log('quadros',n,'dur',tempos[tempos.length-1]);
await b.close()})();
