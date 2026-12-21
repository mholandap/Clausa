const {chromium}=require('/home/user/Clausa/tests/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2480,height:2400},deviceScaleFactor:2});
await p.goto('http://127.0.0.1:8765/vidro/janelas.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
for(const id of ['sigilo','nome','tela','vazio','arquivo','principal','multa','checklist','contagem','data','lado','b_pdf','b_word','b_sigilo','b_regras','b_rel','b_lgpd','perfil']){
 await (await p.$('#'+id)).screenshot({path:'png/'+id+'.png',omitBackground:true})}
await p.screenshot({path:'todas.png',omitBackground:false});await b.close()})();
