const T='/home/user/Clausa/tests/';const {chromium}=require(T+'node_modules/playwright');const fs=require('fs');const {iniciar}=require(T+'servidor');
const MOCK=fs.readFileSync('/home/user/Clausa/marketing/demo-app/render-demo.js','utf8').match(/const MOCK=`([\s\S]*?)`;/)[1];
(async()=>{const srv=await iniciar();const b=await chromium.launch();const c=await b.newContext({viewport:{width:560,height:1100},deviceScaleFactor:2});
await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:MOCK}));await c.route('**/rpc/**',r=>r.abort());await c.route('**/cloudflareinsights**',r=>r.abort());
const p=await c.newPage();await p.goto(srv.url+'/app.html');await p.waitForTimeout(800);
await p.evaluate(t=>{const i=document.getElementById('input');i.value=t;i.dispatchEvent(new Event('input'))},fs.readFileSync('/home/user/Clausa/exemplos/relatorios/contrato-tecnologia-lgpd.txt','utf8'));
await p.click('#send');await p.waitForSelector('#rest.show',{timeout:20000});await p.waitForTimeout(800);
await p.locator('.sumbar').screenshot({path:'t-placar.png'});
await p.locator('.find.alto').first().screenshot({path:'t-multa.png'});
const r=await p.locator('#rest > div').nth(1);try{await r.screenshot({path:'t-resumo.png'})}catch(e){console.log('resumo',e.message)}
await p.click('.lgpd summary');await p.waitForTimeout(300);await p.locator('.lgpd').screenshot({path:'t-lgpd.png'});
await b.close();srv.fechar()})();
