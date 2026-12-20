const {chromium}=require('/home/user/Clausa/tests/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://127.0.0.1:8765/textos.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:'txt_pov.png',omitBackground:true});
await p.evaluate(()=>{document.getElementById('pov').style.display='none';document.getElementById('cta').style.display='block'});await p.waitForTimeout(200);
await p.screenshot({path:'txt_cta.png',omitBackground:true});await b.close()})();
