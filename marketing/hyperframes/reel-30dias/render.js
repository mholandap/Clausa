const {chromium}=require('/home/user/Clausa/tests/node_modules/playwright');const fs=require('fs');const [,,out,modo,...ts]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERRO',e.message));
await p.goto('file://'+__dirname+"/index.html",{waitUntil:'networkidle'});await p.evaluate(()=>window.pronto);
fs.mkdirSync(out,{recursive:true});const dur=await p.evaluate(()=>DUR);
const V=Number(process.env.VEL||1);const L=modo==="preview"?ts.map(Number):Array.from({length:Math.round(dur/V*30)},(_,i)=>i/30*V);const t0=Date.now();
for(let i=0;i<L.length;i++){await p.evaluate(t=>render(t),L[i]);
 await p.screenshot({path:modo==='preview'?`${out}/p_${L[i]}.jpg`:`${out}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:modo==='preview'?85:95});
 if(modo!=='preview'&&i%150===0)console.log(i,(i/((Date.now()-t0)/1000)).toFixed(1),'q/s');}
await b.close()})();
