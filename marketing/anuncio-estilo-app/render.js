const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/ad.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const out=__dirname+'/fr';fs.mkdirSync(out,{recursive:true});const N=Math.round(21.5*30);
for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:out+'/f'+String(i).padStart(4,'0')+'.png'})}await b.close()})();
