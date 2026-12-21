const {chromium}=require('/home/user/Clausa/tests/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:600},deviceScaleFactor:1});
await p.goto('http://127.0.0.1:8765/vidro/textos2.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
for(const id of ['pov','cta']) await (await p.$('#'+id)).screenshot({path:'png/t_'+id+'.png',omitBackground:true});await b.close()})();
