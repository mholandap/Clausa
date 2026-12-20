const {chromium}=require('/home/user/Clausa/tests/node_modules/playwright');
const [,,porta,saida,...ts]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERRO',e.message));p.on('console',m=>{if(m.type()==='error')console.log('C',m.text())});
 await p.goto(`http://127.0.0.1:${porta}/${process.env.CENA||'cena.html'}`);await p.waitForFunction(()=>window.pronto&&window.render);await p.evaluate(()=>window.pronto);
 const lista=ts.length?ts.map(Number):Array.from({length:Math.round(await p.evaluate(()=>DUR)*30)},(_,i)=>i/30);
 require('fs').mkdirSync(saida,{recursive:true});const t0=Date.now();
 for(let i=0;i<lista.length;i++){await p.evaluate(t=>render(t),lista[i]);
  await p.screenshot({path:ts.length?`${saida}/p_${lista[i].toFixed(2)}.png`:`${saida}/f${String(i).padStart(4,'0')}.png`,type:'png'});
  if(!ts.length&&i%60===0)console.log(i,((Date.now()-t0)/1000/(i+1)).toFixed(2),'s/q')}
 await b.close()})();
