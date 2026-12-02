const {chromium}=require('playwright');const fs=require('fs');
let MOCK=fs.readFileSync('/home/user/Clausa/marketing/demo-app/render-demo.js','utf8').match(/const MOCK=`([\s\S]*?)`;/)[1];
MOCK=MOCK.replace("user_metadata:{nome:'Você'}","user_metadata:{nome:'Pedro'}");
const OUT=process.argv[2];fs.rmSync(OUT+'/q',{recursive:true,force:true});fs.mkdirSync(OUT+'/q',{recursive:true});
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5,isMobile:true,hasTouch:true});
await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:MOCK}));
await c.addInitScript(()=>{try{localStorage.clear()}catch(e){}});
const p=await c.newPage();await p.goto('http://localhost:8766/app.html',{waitUntil:'networkidle'});await p.waitForTimeout(1200);
// indicador de toque
await p.addStyleTag({content:'#dedo{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(255,138,51,.35);border:3px solid #FF8A33;pointer-events:none;z-index:99999;opacity:0;transition:opacity .15s,transform .25s;transform:scale(1)}#dedo.on{opacity:1;transform:scale(.8)}'});
await p.evaluate(()=>{const d=document.createElement('div');d.id='dedo';document.body.appendChild(d)});
const cdp=await c.newCDPSession(p);let n=0;const tempos=[];const t0=Date.now();
cdp.on('Page.screencastFrame',async f=>{const i=n++;fs.writeFileSync(`${OUT}/q/f${String(i).padStart(5,'0')}.jpg`,Buffer.from(f.data,'base64'));tempos.push((Date.now()-t0)/1000);try{await cdp.send('Page.screencastFrameAck',{sessionId:f.sessionId})}catch(e){}});
await cdp.send('Page.startScreencast',{format:'jpeg',quality:92,maxWidth:1080,maxHeight:1920,everyNthFrame:1});
const w=ms=>p.waitForTimeout(ms);
// mantém a página "viva" para o screencast mandar quadros mesmo parada
await p.evaluate(()=>{const s=document.createElement('div');s.style.cssText='position:fixed;left:0;top:0;width:1px;height:1px;opacity:.01;z-index:99999';document.body.appendChild(s);let k=0;setInterval(()=>{s.style.transform='translateX('+(k++%2)+'px)'},33)});
async function toca(sel){const el=await p.$(sel);const bx=await el.boundingBox();const x=bx.x+bx.width/2,y=bx.y+bx.height/2;
  await p.evaluate(([x,y])=>{const d=document.getElementById('dedo');d.style.left=x+'px';d.style.top=y+'px';d.classList.add('on')},[x,y]);await w(380);
  await el.click();await w(180);await p.evaluate(()=>document.getElementById('dedo').classList.remove('on'));}
await w(1500);
await toca('#menu'); await w(1000);
await toca('#fmbtn'); await w(1300);
await toca('#sigilo'); await w(2600);
await toca('#mok'); await w(600);
if(!(await p.$eval('#sigilo',e=>!!e.offsetParent))){await toca('#fmbtn')} await w(2200);
await toca('#navclose'); await w(900);
await toca('#ex'); await w(1200);
await toca('#send'); await w(6000);
await p.mouse.wheel(0,500); await w(1500);
await toca('#menu'); await w(3000);
await cdp.send('Page.stopScreencast');await w(300);
fs.writeFileSync(OUT+'/tempos.json',JSON.stringify(tempos));console.log('quadros',n,'dur',tempos[tempos.length-1]);
await b.close()})();
