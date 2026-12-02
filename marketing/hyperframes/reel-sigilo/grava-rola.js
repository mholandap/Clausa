const {chromium}=require('playwright');const fs=require('fs');
let MOCK=fs.readFileSync('/home/user/Clausa/marketing/demo-app/render-demo.js','utf8').match(/const MOCK=`([\s\S]*?)`;/)[1].replace("nome:'Você'","nome:'Pedro'");
const OUT=process.argv[2];fs.rmSync(OUT+'/r',{recursive:true,force:true});fs.mkdirSync(OUT+'/r',{recursive:true});
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5,isMobile:true,hasTouch:true});
await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:MOCK}));
await c.addInitScript(()=>{try{localStorage.clear();localStorage.setItem('clausa-sigilo','true')}catch(e){}});
const p=await c.newPage();await p.goto('http://localhost:8766/app.html',{waitUntil:'networkidle'});await p.waitForTimeout(1000);
await p.click('#ex');await p.waitForTimeout(500);await p.click('#send');await p.waitForTimeout(9000);
// acha o contêiner que rola e volta ao começo da resposta
const info=await p.evaluate(()=>{const els=[...document.querySelectorAll('*')].filter(e=>e.scrollHeight>e.clientHeight+50&&getComputedStyle(e).overflowY.match(/auto|scroll/));
  const el=els.sort((a,b)=>b.scrollHeight-a.scrollHeight)[0];window.__rol=el;const msgs=el.querySelectorAll('.msg');const alvo=msgs[msgs.length-1]||el;
  el.scrollTop=Math.max(0,alvo.offsetTop-80);return {h:el.scrollHeight,c:el.clientHeight,ini:el.scrollTop}});
console.log(info);await p.waitForTimeout(400);
let n=0;for(let i=0;i<150;i++){ // 5 s a 30 q/s
  await p.evaluate(([i,ini,h,c])=>{const fim=Math.min(h-c,ini+1400);const t=i/149;const e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;window.__rol.scrollTop=ini+(fim-ini)*e},[i,info.ini,info.h,info.c]);
  await p.screenshot({path:`${OUT}/r/f${String(n++).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();console.log('quadros',n)})();
