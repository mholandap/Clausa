const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const {iniciar}=require('../../tests/servidor.js');
const D=__dirname;
const mock=`window.supabase={createClient:()=>{const b={select(){return b},order(){return b},eq(){return b},maybeSingle(){return b},single(){return b},upsert(){return b},insert(){return b},delete(){return b},then(ok,er){return Promise.resolve({data:[],error:null}).then(ok,er)}};return {auth:{getSession:async()=>({data:{session:null}}),signOut:async()=>({})},from:()=>b,rpc:async()=>({data:null}),functions:{invoke:async()=>({data:null})}}}};`;
(async()=>{const srv=await iniciar();const nav=await chromium.launch();
for(const n of ['imobiliario','empresarial','tecnologia-lgpd','servicos-consumidor']){
  const c=await nav.newContext({viewport:{width:1300,height:900}});
  await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:mock}));
  const p=await c.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));
  await p.goto(srv.url+'/app.html');await p.waitForTimeout(400);
  await p.evaluate(t=>{document.getElementById('input').value=t},fs.readFileSync(path.join(D,'contrato-'+n+'.txt'),'utf8'));
  await p.click('#send');await p.waitForSelector('#rest.show',{timeout:20000});
  const nomes=await p.$$eval('.find .ft',x=>x.map(y=>y.textContent));
  const [pop]=await Promise.all([c.waitForEvent('page'),p.click('#dl')]);
  await pop.waitForLoadState('load');await pop.waitForLoadState('networkidle');await pop.evaluate(async()=>{await Promise.all(['800 17pt "Inter Tight"','400 10pt Inter','500 8pt "JetBrains Mono"'].map(f=>document.fonts.load(f)));await document.fonts.ready});await pop.waitForTimeout(1500);
  await pop.emulateMedia({media:'print'});
  await pop.pdf({path:path.join(D,'clausa-exemplo-'+n+'.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});
  console.log(n,nomes.length,nomes.join(' | '));await c.close();
}
await nav.close();srv.fechar()})();
