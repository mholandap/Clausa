const {chromium,devices}=require('playwright');const fs=require('fs');const D=__dirname+'/telas';
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13'],deviceScaleFactor:3});const p=await c.newPage();
await p.route('**/rpc/contar_analise**',r=>r.fulfill({status:200,contentType:'application/json',body:'null'}));
await p.goto('https://mholandap.github.io/Clausa/app.html',{waitUntil:'networkidle'});await p.waitForTimeout(800);
await p.evaluate(t=>{document.getElementById('input').value=t},fs.readFileSync('/home/user/Clausa/exemplos/relatorios/contrato-tecnologia-lgpd.txt','utf8'));
await p.click('#send');await p.waitForSelector('#rest.show',{timeout:20000});await p.waitForTimeout(600);
await p.evaluate(()=>{const d=document.querySelector('details.lgpd');if(d)d.open=true});await p.waitForTimeout(300);
for(const [s,n] of [['.resumo','resumo'],['.lgpd','lgpd']]){const e=await p.$(s);if(!e){console.log('sem',s);continue}
 await p.evaluate(e=>e.scrollIntoView({block:'start'}),e);await p.evaluate(()=>window.scrollBy(0,-90));await p.waitForTimeout(300);
 await p.screenshot({path:D+'/'+n+'-tela.png'});await e.screenshot({path:D+'/'+n+'-card.png'});}
await b.close()})();
