const {chromium}=require('/home/user/Clausa/tests/node_modules/playwright');
const {iniciar}=require('/home/user/Clausa/tests/servidor');const fs=require('fs');
const O='/tmp/claude-0/s/054413961467/scratchpad/janela/telas/';
const MOCK=`window.supabase={createClient:()=>{const q={select(){return q},order(){return q},eq(){return q},maybeSingle(){return q},single(){return q},upsert(){return q},insert(){return q},delete(){return q},then(o,e){return Promise.resolve({data:[],error:null}).then(o,e)}};return {auth:{getSession:async()=>({data:{session:null}}),signOut:async()=>({})},from:()=>q,rpc:async()=>({data:null}),functions:{invoke:async()=>({data:null})}}}};`;
(async()=>{
  fs.mkdirSync(O,{recursive:true});
  const srv=await iniciar(),b=await chromium.launch();
  const c=await b.newContext({viewport:{width:760,height:1000},deviceScaleFactor:3});
  await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:MOCK}));
  await c.route('**/*cloudflareinsights.com/**',r=>r.abort());
  const p=await c.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));
  await p.goto(srv.url+'/app.html');await p.waitForTimeout(800);
  await p.screenshot({path:O+'00_vazio.png'});
  const TX=fs.readFileSync('/tmp/claude-0/s/054413961467/scratchpad/bufe.txt','utf8');
  await p.evaluate(t=>{document.getElementById('input').value=t},TX);await p.click('#send');
  await p.waitForSelector('#rest.show',{timeout:30000});await p.waitForTimeout(1500);
  await p.screenshot({path:O+'01_tela.png'});
  const sh=async(sel,n)=>{const e=await p.$(sel);if(e){await e.scrollIntoViewIfNeeded();await e.screenshot({path:O+n})}else console.log('faltou',sel)};
  await sh('.sumbar','02_contagem.png');await sh('.resumo','03_resumo.png');
  await p.$$eval('details.lgpd',d=>d.forEach(x=>x.open=true));await p.waitForTimeout(300);
  const ls=await p.$$('details.lgpd');
  for(let i=0;i<ls.length;i++){await ls[i].scrollIntoViewIfNeeded();await ls[i].screenshot({path:O+'04_checklist'+i+'.png'})}
  const fd=await p.$$('.find');
  for(let i=0;i<fd.length;i++){await fd[i].scrollIntoViewIfNeeded();await fd[i].screenshot({path:O+'1'+i+'_alerta.png'})}
  console.log('alertas',fd.length,'listas',ls.length);await b.close();srv.fechar();
})();
