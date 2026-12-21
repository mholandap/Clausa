// Grava a tela do app (de verdade, com dados fictícios) em quadros 1080x1050, por trecho.
const {chromium}=require('playwright');const fs=require('fs');const {iniciar}=require('/home/user/Clausa/tests/servidor');
const MOCK=fs.readFileSync('/home/user/Clausa/marketing/demo-app/render-demo.js','utf8').match(/const MOCK=`([\s\S]*?)`;/)[1];
const FPS=30;
(async()=>{const srv=await iniciar();const b=await chromium.launch();const c=await b.newContext({viewport:{width:540,height:525},deviceScaleFactor:2});
await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:MOCK}));await c.route('**/rpc/**',r=>r.abort());await c.route('**/cloudflareinsights**',r=>r.abort());
const p=await c.newPage();await p.goto(srv.url+'/app.html');await p.waitForTimeout(900);
await p.evaluate(()=>{const s=document.createElement('div');s.id='cur9';s.innerHTML='<svg viewBox="0 0 24 24" width="26" height="26"><path d="M3 2l7.5 19 2.6-7.9L21 10.5z" fill="#fff" stroke="#0A1322" stroke-width="1.4" stroke-linejoin="round"/></svg>';s.style.cssText='position:fixed;left:0;top:0;z-index:99999;pointer-events:none;filter:drop-shadow(0 2px 3px rgba(0,0,0,.6));transform:translate(420px,390px)';document.body.appendChild(s)});
let seg='x',n=0,cx=420,cy=390;
const novo=s=>{seg=s;n=0;fs.rmSync(s,{recursive:true,force:true});fs.mkdirSync(s)};
const shot=async()=>p.screenshot({path:`${seg}/f${String(++n).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});
const hold=async s=>{for(let i=0;i<Math.round(s*FPS);i++)await shot()};
const ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;
const pos=()=>p.evaluate(([x,y])=>document.getElementById('cur9').style.transform=`translate(${x}px,${y}px)`,[cx,cy]);
const mover=async(sel,seg=.6)=>{const bb=await p.locator(sel).first().boundingBox();const x1=bb.x+bb.width/2,y1=bb.y+bb.height/2,x0=cx,y0=cy,N=Math.round(seg*FPS);
 for(let i=1;i<=N;i++){const k=ease(i/N);cx=x0+(x1-x0)*k;cy=y0+(y1-y0)*k;await pos();await shot()}};
const clicar=async(sel,s)=>{await mover(sel,s);await p.locator(sel).first().click();await hold(.25)};
const rolar=async(y1,s=1,el='scroll')=>{const y0=await p.evaluate(e=>document.getElementById(e).scrollTop,el);const N=Math.round(s*FPS);
 for(let i=1;i<=N;i++){await p.evaluate(([e,y])=>document.getElementById(e).scrollTop=y,[el,y0+(y1-y0)*ease(i/N)]);await shot()}};
const topoDe=sel=>p.evaluate(s=>{const e=document.querySelector(s),sc=document.getElementById('scroll');return e.getBoundingClientRect().top-sc.getBoundingClientRect().top+sc.scrollTop},sel);
const digitar=async(sel,txt,cps=14)=>{await p.locator(sel).first().click();for(const ch of txt){await p.keyboard.type(ch);await shot();if(Math.random()<.4)await shot()}};
// A: o contrato colado, rolando
novo('A');
await p.evaluate(t=>{const i=document.getElementById('input');i.value=t;i.dispatchEvent(new Event('input'))},fs.readFileSync('contrato-buffet.txt','utf8'));
await hold(1);const sh=await p.evaluate(()=>{const i=document.getElementById('input');return i.scrollHeight-i.clientHeight});
await rolar(sh,7,'input');await hold(1);
// B: analisar
novo('B');await clicar('#send',.6);for(let i=0;i<30;i++)await shot();await p.waitForSelector('#rest.show',{timeout:20000}).catch(()=>{});await p.waitForTimeout(300);
await p.evaluate(()=>{const sc=document.getElementById('scroll'),e=document.querySelector('#typ')||document.getElementById('rest');sc.scrollTop=e.getBoundingClientRect().top-sc.getBoundingClientRect().top+sc.scrollTop-10});await hold(1.6);
// C: risco alto com a base legal
novo('C');await rolar((await topoDe('#rest'))-20,.8);await hold(.6);await rolar((await topoDe('.find.alto'))-10,1.2);await hold(1.2);
await rolar((await topoDe('.find.alto'))+180,2.2);await hold(1.2);
// D: o que pode estar faltando
novo('D');const sel='#rest details summary';await rolar((await topoDe(sel))-120,1);await clicar(sel,.6);await hold(.4);
await rolar((await topoDe(sel))-10,1);await hold(.6);await rolar((await topoDe(sel))+420,3.5);await hold(1.2);
// E: nova regra do advogado
novo('E');await clicar('#menu',.6);await hold(.4);await clicar('#fmbtn',.6);await hold(.3);await clicar('#openrules',.6);await hold(.6);await clicar('#addrule',.6);await hold(.4);
await mover('#f-name',.4);await digitar('#f-name','Horário da festa');await hold(.2);
await mover('#f-tipo',.4);await p.selectOption('#f-tipo','falta');await hold(.5);
await mover('#f-termos',.4);await digitar('#f-termos','horário\nhoras');await hold(.2);
await mover('#f-quando',.4);await digitar('#f-quando','casamento');await hold(.4);
await clicar('#f-test',.7);await hold(.4);await p.evaluate(()=>document.getElementById('f-res').scrollIntoView({block:'center'}));await hold(2.5);
await b.close();srv.fechar();console.log('ok')})();
