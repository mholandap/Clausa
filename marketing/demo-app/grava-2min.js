// Grava a demo de 2 min: app de verdade num "palco" 1920x1080, legendas embaixo, cursor de mentira.
const T='/home/user/Clausa/tests/';const {chromium}=require(T+'node_modules/playwright');const fs=require('fs');const {iniciar}=require(T+'servidor');
const MOCK=fs.readFileSync('/home/user/Clausa/marketing/demo-app/render-demo.js','utf8').match(/const MOCK=`([\s\S]*?)`;/)[1];
const OUT=process.argv[2]||'quadros-2min';fs.rmSync(OUT,{recursive:true,force:true});fs.mkdirSync(OUT);
const FPS=30;let n=0;const lista=[];
const STAGE=`<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Source+Serif+4:opsz,wght@8..60,600&family=Inter:wght@500&display=swap">
<style>html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#0A1322}
#f{position:absolute;left:40px;top:12px;width:1200px;height:636px;border:1px solid rgba(201,177,131,.35);border-radius:10px;background:#0A1322}
#leg{position:absolute;left:0;right:0;top:648px;height:72px;display:flex;align-items:center;justify-content:center;font:600 24px/1.2 "Source Serif 4",Georgia,serif;color:#EEE9DF;text-align:center;padding:0 60px}
#leg b{color:#C9B183;font-weight:600}
#cur{position:absolute;left:0;top:0;width:22px;height:22px;z-index:9;pointer-events:none;filter:drop-shadow(0 2px 3px rgba(0,0,0,.6));display:none}
#card{position:absolute;inset:0;z-index:20;background:#0A1322;display:none;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#EEE9DF}
#card h1{font:700 78px/1 "Cormorant Garamond",serif;margin:0 0 10px;letter-spacing:.01em}
#card .s{font:600 30px/1.3 "Source Serif 4",serif;color:#C9B183;margin:0 0 26px}
#card .p{font:500 18px/1.5 Inter,sans-serif;color:rgba(238,233,223,.75);margin:0}
#card .l{margin-top:34px;font:500 20px Inter,sans-serif;color:#EEE9DF;border-top:1px solid rgba(201,177,131,.5);padding-top:16px}
#card svg{width:56px;height:56px;color:#C9B183;margin-bottom:14px}
</style></head><body><iframe id="f"></iframe><div id="leg"></div>
<svg id="cur" viewBox="0 0 24 24"><path d="M3 2l7.5 19 2.6-7.9L21 10.5z" fill="#fff" stroke="#0A1322" stroke-width="1.4" stroke-linejoin="round"/></svg>
<div id="card"></div></body></html>`;
const LOGO='<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="6.4" r="1.9" fill="currentColor" stroke="none"/><path d="M24 7.5 V37.5"/><path d="M9.5 14 H38.5"/><path d="M9.5 14 V17"/><path d="M4.8 17 Q9.5 23.6 14.2 17"/><path d="M38.5 14 V17"/><path d="M33.8 17 Q38.5 23.6 43.2 17"/><path d="M17.5 37.5 H30.5"/></svg>';
(async()=>{const srv=await iniciar();const b=await chromium.launch();
const c=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1.5});
await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:MOCK}));
await c.route('**/rpc/**',r=>r.abort());await c.route('**/cloudflareinsights**',r=>r.abort());
const p=await c.newPage();await p.setContent(STAGE);await p.evaluate(()=>document.fonts.ready);
await p.evaluate(u=>document.getElementById('f').src=u,srv.url+'/app.html');await p.waitForTimeout(1500);
const fr=p.frames().find(f=>f.url().includes('app.html'));
let cx=900,cy=400;
const shot=async()=>{const f=`${OUT}/q${String(n++).padStart(5,'0')}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:95});return f};
const hold=async s=>{lista.push([await shot(),s])};
const leg=async t=>p.evaluate(t=>document.getElementById('leg').innerHTML=t?'<span>'+t+'</span>':'',t);
const ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;
const cursor=async v=>p.evaluate(v=>document.getElementById('cur').style.display=v?'block':'none',v);
const pos=async()=>p.evaluate(([x,y])=>document.getElementById('cur').style.transform=`translate(${x}px,${y}px)`,[cx,cy]);
const mover=async(sel,seg=.7)=>{const bb=await fr.locator(sel).first().boundingBox();const x1=bb.x+bb.width/2,y1=bb.y+bb.height/2,x0=cx,y0=cy,N=Math.round(seg*FPS);
  for(let i=1;i<=N;i++){const k=ease(i/N);cx=x0+(x1-x0)*k;cy=y0+(y1-y0)*k;await pos();lista.push([await shot(),1/FPS])}};
const clicar=async(sel,seg)=>{await mover(sel,seg);await fr.locator(sel).first().click();await p.waitForTimeout(350)};
const rolar=async(y1,seg=1)=>{const y0=await fr.evaluate(()=>document.getElementById('scroll').scrollTop);const N=Math.round(seg*FPS);
  for(let i=1;i<=N;i++){await fr.evaluate(y=>document.getElementById('scroll').scrollTop=y,y0+(y1-y0)*ease(i/N));lista.push([await shot(),1/FPS])}};
const topoDe=async sel=>fr.evaluate(s=>{const e=document.querySelector(s),sc=document.getElementById('scroll');return e.getBoundingClientRect().top-sc.getBoundingClientRect().top+sc.scrollTop},sel);
const card=async h=>p.evaluate(h=>{const c=document.getElementById('card');c.innerHTML=h;c.style.display=h?'flex':'none'},h);

// 0. abertura
await card(LOGO+'<h1>Clausa</h1><p class="s">Revisão de contratos por regras, em 2 minutos</p><p class="p">Contrato fictício, criado só para esta demonstração.</p>');await hold(4.5);await card('');
// 1. sigilo
await leg('Contrato de cliente? Ligue o <b>modo sigilo</b>: o contrato fica só neste aparelho.');await cursor(true);await pos();await hold(1.2);
await clicar('#fmbtn');await hold(.8);await clicar('#sigilo');await hold(.6);
await leg('O app avisa: no sigilo, o contrato <b>não vai para a nuvem</b>, e sai do aparelho ao sair da conta.');await hold(5.5);await clicar('#mok',.6);await hold(.6);await leg('Contrato de cliente? Ligue o <b>modo sigilo</b>: o contrato fica só neste aparelho.');
if(await fr.locator('#fmenu').isVisible())await fr.locator('#fmbtn').click();await p.waitForTimeout(300);await hold(3.2);
// 2. colar
await leg('Cole o contrato, ou carregue um <b>PDF</b> (até escaneado) ou um <b>Word</b>.');
await fr.evaluate(t=>{const i=document.getElementById('input');i.value=t;i.dispatchEvent(new Event('input'))},fs.readFileSync('/home/user/Clausa/exemplos/relatorios/contrato-tecnologia-lgpd.txt','utf8'));
await hold(1.5);await mover('#send',.6);await hold(.4);await fr.click('#send');await fr.waitForSelector('#rest.show',{timeout:20000});await p.waitForTimeout(600);
// 3. placar
await cursor(false);await leg('Em segundos: <b>1 risco alto</b>, 12 pontos de atenção e 6 sem alerta.');
await rolar((await topoDe('#rest'))-110,1.2);await hold(5);
// 4. resumo
await leg('Resumo em linguagem simples: a <b>multa</b>, os <b>prazos</b> para a agenda e a <b>LGPD</b>.');
await rolar((await topoDe('#rest'))+30,.8);await hold(7);
// 5. LGPD
await leg('Checklist de LGPD: <b>6 de 12</b> itens encontrados, cada um com o artigo da lei.');
await cursor(true);await clicar('.lgpd summary',.8);await cursor(false);await rolar((await topoDe('.lgpd'))-20,1.2);await hold(4);
await rolar((await topoDe('.lgpd'))+330,2.5);await hold(3);
// 6. risco alto
await leg('Cada ponto mostra o <b>trecho exato</b>, onde ele está e por que merece atenção.');
await rolar((await topoDe('.find.alto'))-20,1.2);await hold(6);
// 7. aprovar
await leg('Quem decide é o advogado: <b>aprova ou rejeita</b> cada sugestão.');await cursor(true);
await clicar('.find.alto button:has-text("Aprovar")',.8);await hold(3.5);await cursor(false);
// 8. atenção
await leg('Comece pelo vermelho. Os pontos de atenção vêm logo abaixo, um a um.');
const marca=()=>fr.evaluate(()=>{[...document.querySelectorAll('.find')].forEach(f=>{if(f.querySelector('.ft').textContent==='Limitação de responsabilidade')f.dataset.lim='1'})});await marca();
const yLim=await topoDe('.find[data-lim]');
await rolar(yLim-300,5);await hold(1);await rolar(yLim-20,1);await hold(3);
// 9. ajustar regra
await leg('Critério diferente? Ajuste a regra <b>uma vez</b>: limitação de responsabilidade vira risco alto.');await cursor(true);
await clicar('#fmbtn');await hold(.5);await clicar('#openrules');await hold(1);
const iLim=await fr.evaluate(()=>[...document.querySelectorAll('#rules .rule .nm')].findIndex(e=>e.textContent==='Limitação de responsabilidade'));
await fr.evaluate(i=>document.querySelectorAll('#rules .rule')[i].scrollIntoView({block:'center'}),iLim);await hold(.8);
await clicar(`#rules .rule:nth-child(${iLim+1+(await fr.locator('#rules .escaviso').count())}) .rtoggle`,.7);await hold(.6);
await clicar(`#rules [data-edit="${iLim}"]`,.6);await hold(.8);
await fr.evaluate(()=>document.getElementById('f-sev').scrollIntoView({block:'center'}));await mover('#f-sev',.6);
await fr.selectOption('#f-sev','alto');await hold(1.5);await clicar('#f-save',.6);await hold(1.5);
// 10. resultado
await fr.evaluate(()=>{document.getElementById('drawer').classList.remove('open');document.getElementById('overlay').classList.remove('open')});await p.waitForTimeout(400);await cursor(false);
await fr.waitForSelector('#rest.show',{timeout:20000});await p.waitForTimeout(500);await leg('Vale na hora e para os próximos contratos: agora são <b>2 riscos altos</b>.');
await rolar((await topoDe('#rest'))-110,1);await hold(3);
await marca();await rolar((await topoDe('.find[data-lim]'))-20,1.5);await hold(3.5);
// 11. equipe
await leg('Conta de equipe: cada advogado entra por um <b>link de convite</b>. Os contratos continuam individuais.');await cursor(true);
await clicar('#fmbtn');await hold(.5);await clicar('#openesc');await p.waitForTimeout(600);await fr.evaluate(()=>{const w=document.createTreeWalker(document.getElementById('drawerEsc'),NodeFilter.SHOW_TEXT);let x;while(x=w.nextNode())if(/convite=/.test(x.nodeValue))x.nodeValue=x.nodeValue.replace(/^https?:\/\/[^/]+\//,'https://mholandap.github.io/Clausa/');document.querySelectorAll('#drawerEsc input').forEach(i=>{if(/convite=/.test(i.value))i.value=i.value.replace(/^https?:\/\/[^/]+\//,'https://mholandap.github.io/Clausa/')})});await hold(7);
await fr.evaluate(()=>{document.getElementById('drawerEsc').classList.remove('open');document.getElementById('overlay').classList.remove('open')});await p.waitForTimeout(400);
// 12. relatório
await leg('No fim, o relatório pronto para o cliente, em <b>PDF</b> ou <b>Word</b>.');
await rolar(await fr.evaluate(()=>document.getElementById('scroll').scrollHeight),2);await mover('#dlw',.8);await hold(4.5);await cursor(false);
// 13. fim
await leg('');await card(LOGO+'<h1>Piloto gratuito de 30 dias</h1><p class="s">Sem contrato, sem cartão. Nada é cobrado automaticamente.</p><p class="p">Nada para instalar: abre no navegador.</p><p class="l">mholandap.github.io/Clausa</p>');await hold(5);
fs.writeFileSync(`${OUT}/lista.txt`,lista.map(([f,d])=>`file '${require('path').resolve(f)}'\nduration ${d.toFixed(4)}`).join('\n')+`\nfile '${require('path').resolve(lista[lista.length-1][0])}'\n`);
console.log('quadros',n,'duração',lista.reduce((a,x)=>a+x[1],0).toFixed(1));await b.close();srv.fechar()})().catch(e=>{console.error(e);process.exit(1)});
