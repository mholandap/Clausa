const {chromium,devices}=require('playwright');const fs=require('fs');
const D='/tmp/claude-0/-home-user-Clausa/1a0e3894-2974-5bc3-adc4-94d7fad48083/scratchpad/ad';
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13'],deviceScaleFactor:3});const p=await c.newPage();
await p.route('**/rpc/contar_analise**',r=>r.fulfill({status:200,contentType:'application/json',body:'null'}));
await p.goto('https://mholandap.github.io/Clausa/app.html',{waitUntil:'networkidle'});await p.waitForTimeout(800);
await p.screenshot({path:D+'/s0-inicio.png'});
await p.evaluate(t=>{document.getElementById('input').value=t},fs.readFileSync('/home/user/Clausa/exemplos/relatorios/contrato-tecnologia-lgpd.txt','utf8'));
await p.click('#send');await p.waitForSelector('#rest.show',{timeout:20000});await p.waitForTimeout(600);
// rola até o começo dos resultados
await p.evaluate(()=>{const r=document.querySelector('.resumo')||document.querySelector('.find');r&&r.scrollIntoView({block:'start'})});await p.waitForTimeout(300);
await p.screenshot({path:D+'/s1-resumo.png'});
const fs2=await p.$$('.find');console.log('finds',fs2.length);
for(const [i,n] of [[0,'s2-find'],[2,'s3-find'],[5,'s4-find']]){if(fs2[i]){await fs2[i].scrollIntoViewIfNeeded();await p.evaluate(e=>e.scrollIntoView({block:'start'}),fs2[i]);await p.waitForTimeout(200);await p.screenshot({path:D+'/'+n+'.png'});await fs2[i].screenshot({path:D+'/c'+i+'.png'})}}
const t=await p.$$eval('.find .ft',x=>x.map(e=>e.textContent).slice(0,12));console.log(JSON.stringify(t));
await b.close()})();
