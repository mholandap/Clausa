const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const {iniciar}=require('../../tests/servidor.js');
const D=__dirname;
// As fontes do Google não carregam na janela do relatório quando ele é gerado aqui (Chromium sem tela);
// embutimos Cormorant Garamond e Inter Tight (subconjunto latino) direto no relatório.
const {execFileSync}=require('child_process');
function fontesEmbutidas(){
  const ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36';
  const css=execFileSync('curl',['-s','-A',ua,'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter+Tight:wght@700;800&display=swap']).toString();
  return css.split('/* ').filter(b=>/^latin(-ext)? \*\//.test(b)).map(b=>{const u=b.match(/url\((https:[^)]+)\)/)[1];
    const b64=execFileSync('curl',['-s',u]).toString('base64');return b.slice(b.indexOf('@font-face')).replace(u,'data:font/woff2;base64,'+b64)}).join('\n');
}

const mock=`window.supabase={createClient:()=>{const b={select(){return b},order(){return b},eq(){return b},maybeSingle(){return b},single(){return b},upsert(){return b},insert(){return b},delete(){return b},then(ok,er){return Promise.resolve({data:[],error:null}).then(ok,er)}};return {auth:{getSession:async()=>({data:{session:null}}),signOut:async()=>({})},from:()=>b,rpc:async()=>({data:null}),functions:{invoke:async()=>({data:null})}}}};`;
(async()=>{const FONTES=fontesEmbutidas();const srv=await iniciar();const nav=await chromium.launch();
for(const n of ['imobiliario','empresarial','tecnologia-lgpd','servicos-consumidor']){
  const c=await nav.newContext({viewport:{width:1300,height:900}});
  await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:mock}));
  const p=await c.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));
  await p.goto(srv.url+'/app.html');await p.waitForTimeout(400);
  await p.evaluate(t=>{document.getElementById('input').value=t},fs.readFileSync(path.join(D,'contrato-'+n+'.txt'),'utf8'));
  await p.click('#send');await p.waitForSelector('#rest.show',{timeout:20000});
  const nomes=await p.$$eval('.find .ft',x=>x.map(y=>y.textContent));
  const [pop]=await Promise.all([c.waitForEvent('page'),p.click('#dl')]);
  await pop.waitForLoadState('load');await pop.waitForLoadState('networkidle');await pop.addStyleTag({content:FONTES});await pop.evaluate(async()=>{await Promise.all(['800 17pt "Inter Tight"','400 10pt Inter','500 8pt "JetBrains Mono"'].map(f=>document.fonts.load(f)));await document.fonts.ready});await pop.waitForTimeout(1500);
  await pop.emulateMedia({media:'print'});
  await pop.pdf({path:path.join(D,'clausa-exemplo-'+n+'.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});
  console.log(n,nomes.length,nomes.join(' | '));await c.close();
}
await nav.close();srv.fechar()})();
