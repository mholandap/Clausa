// Testes do app no navegador (Playwright + node:test).
// Rodar: cd tests && npm install && npx playwright install chromium && npm test
// Cada teste confere um comportamento que já quebrou ou que é essencial para o cliente.
const test=require('node:test'),assert=require('node:assert/strict');
const {chromium,devices}=require('playwright');const fs=require('fs'),path=require('path');
const {iniciar}=require('./servidor');
const LONGO=fs.readFileSync(path.join(__dirname,'contrato-longo.txt'),'utf8');
const EXEMPLOS=path.resolve(__dirname,'..','exemplos');

// "Supabase" falso: sessão opcional e registro do que seria salvo na nuvem
const mock=(logado)=>`window.__salvos=[];window.__eventos=[];window.__rpc=[];window.supabase={createClient:()=>{const b={select(){return b},order(){return b},eq(){return b},maybeSingle(){return b},single(){return b},
  upsert(r){window.__salvos.push(...[].concat(r).map(x=>x.titulo));return b},insert(r){window.__eventos.push(r);return b},delete(){return b},then(ok,er){return Promise.resolve({data:[],error:null}).then(ok,er)}};
  return {auth:{getSession:async()=>({data:{session:${logado?"{user:{id:'u1',email:'teste@exemplo.com',user_metadata:{}},access_token:'t'}":'null'}}}),
    signInWithPassword:async x=>x.password==='certa123'?{error:null}:{error:{message:'Invalid login credentials'}},signOut:async()=>({})},
    from:()=>b,rpc:async(n,a)=>{window.__rpc.push({n,a});if(n==='contar_analise')throw new Error('função ainda não existe');return {data:null}},functions:{invoke:async()=>({data:null})}}}};`;

let srv,nav;
test.before(async()=>{srv=await iniciar();nav=await chromium.launch()});
test.after(async()=>{await nav.close();srv.fechar()});

async function pagina(opc={},logado=false){
  const c=await nav.newContext({viewport:{width:1300,height:900},acceptDownloads:true,...opc});
  await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:mock(logado)}));
  await c.route('**/*cloudflareinsights.com/**',r=>r.abort()); // testes não contam como visita
  await c.route('**/rpc/contar_analise**',r=>r.abort()); // nem como uso
  await c.route('**/rpc/contar_passo**',r=>r.abort());
  const p=await c.newPage();p.erros=[];p.on('pageerror',e=>p.erros.push(e.message));return p;
}
async function analisa(p,texto){
  await p.goto(srv.url+'/app.html');await p.waitForTimeout(400);
  await p.evaluate(t=>{document.getElementById('input').value=t},texto);await p.click('#send');
  await p.waitForSelector('#rest.show',{timeout:20000});
}
const achados=p=>p.$$eval('.find',fs=>fs.map(f=>({nome:f.querySelector('.ft').textContent,ref:(f.querySelector(':scope > .fref')||{}).textContent||'',trechos:f.querySelectorAll('.otr').length+1})));

test('contrato longo: 26 apontamentos, todos os trechos e cláusula/item',async()=>{
  const p=await pagina();await analisa(p,LONGO);const a=await achados(p);
  assert.equal(a.length,26);
  const multa=a.find(x=>x.nome==='Multa e cláusula penal');assert.equal(multa.trechos,3);assert.equal(multa.ref,'Cláusula Sexta · item 6.2');
  assert.ok(a.find(x=>x.nome==='Limitação de responsabilidade'),'limitação de responsabilidade precisa ser encontrada');
  const outros=await p.$$eval('.find .otr .fref',x=>x.map(y=>y.textContent));assert.ok(outros.includes('Cláusula Sétima · item 7.2'));
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('resumo em linguagem simples e checklist de LGPD',async()=>{
  const p=await pagina();await analisa(p,LONGO);
  const r=await p.$eval('.resumo',x=>x.innerText);
  assert.match(r,/90 dias: aviso para não renovar/);assert.match(r,/180 dias: aviso para encerrar/);assert.match(r,/R\$ 500\.000,00/);
  assert.match(await p.$eval('.lgpd summary',x=>x.innerText),/3 de 12/);
  await p.context().close();
});

test('checklist de LGPD reconhece o prazo de retenção (arts. 15 e 16)',async()=>{
  const p=await pagina();
  await analisa(p,LONGO+'\nCLÁUSULA 30. Os dados pessoais serão mantidos pelo prazo de 5 (cinco) anos após o término do contrato, conforme a Lei 13.709/2018.');
  const itens=await p.$$eval('.lgpd .li',l=>l.map(x=>x.textContent));
  const r=itens.find(x=>/retenção/.test(x));assert.ok(r,'item de retenção precisa existir');assert.match(r,/15 e 16/);assert.match(r,/✓/);
  assert.match(await p.$eval('.lgpd summary',x=>x.innerText),/de 12/);
  await p.context().close();
});

test('checklist de LGPD reconhece finalidade e subcontratados sem a palavra exata',async()=>{
  const p=await pagina();
  await analisa(p,fs.readFileSync(path.join(EXEMPLOS,'relatorios','contrato-tecnologia-lgpd.txt'),'utf8'));
  const itens=await p.$$eval('.lgpd .li',l=>l.map(x=>x.textContent));
  assert.match(itens.find(x=>/finalidade/.test(x)),/✓/);assert.match(itens.find(x=>/suboperadores/.test(x)),/✓/);
  assert.match(await p.$eval('.lgpd summary',x=>x.innerText),/6 de 12/);
  // prazos com o nome certo: vigência não é aviso; "não sanado em 15 dias" é prazo para corrigir
  const r=await p.$eval('.resumo',x=>x.innerText);
  assert.match(r,/12 meses: duração \(renova sozinho\)/);assert.match(r,/12 meses: permanência mínima/);
  assert.match(r,/60 dias: aviso para encerrar/);assert.match(r,/15 dias: prazo para corrigir a falha/);
  await p.context().close();
});

test('abreviações e numeração não quebram frases (Sr., Ltda., S.A., item 12.1)',async()=>{
  const p=await pagina();await analisa(p,LONGO);const a=await achados(p);
  const f=a.find(x=>x.nome==='Fiança / devedor solidário');assert.equal(f.ref,'Cláusula Décima Segunda · item 12.1');
  const q=await p.$$eval('.find',fs=>fs.find(f=>f.querySelector('.ft').textContent==='Fiança / devedor solidário').querySelector('q').textContent);
  assert.match(q,/Sr\. Fulano de Tal/);await p.context().close();
});

test('exclusividade: aponta a comercial, ignora "titularidade exclusiva" e "exclusivo critério"',async()=>{
  const p=await pagina();
  await analisa(p,'CLÁUSULA 1. O software é de titularidade exclusiva da CONTRATADA.\nCLÁUSULA 2. A CONTRATADA poderá suspender o acesso a seu exclusivo critério.\nCLÁUSULA 3. O pagamento será mensal.');
  assert.ok(!(await achados(p)).find(x=>x.nome==='Exclusividade'),'não deveria apontar exclusividade');
  await analisa(p,'CLÁUSULA 1. A DISTRIBUIDORA atuará em caráter exclusivo no território.\nCLÁUSULA 2. O pagamento será mensal.');
  assert.ok((await achados(p)).find(x=>x.nome==='Exclusividade'),'deveria apontar exclusividade');
  await p.context().close();
});

test('regras do Código Civil: base legal no cartão, e renúncia ao foro não vira "renúncia de direitos"',async()=>{
  const p=await pagina();
  await analisa(p,['CLÁUSULA 1. O FIADOR renuncia expressamente ao benefício de ordem previsto no art. 827 do Código Civil.',
    'CLÁUSULA 2. O LOCATÁRIO renuncia ao direito de indenização pelas benfeitorias realizadas no imóvel.',
    'CLÁUSULA 3. O COMPRADOR pagou R$ 10.000,00 a título de sinal e princípio de pagamento.',
    'CLÁUSULA 4. O descumprimento de qualquer obrigação resolverá o contrato de pleno direito, independentemente de notificação.',
    'CLÁUSULA 5. O imóvel é vendido no estado em que se encontra.',
    'CLÁUSULA 6. Fica eleito o foro da Comarca de Recife/PE, com renúncia a qualquer outro.'].join('\n'));
  const a=await p.$$eval('.find',fs=>fs.map(f=>({nome:f.querySelector('.ft').textContent,base:(f.querySelector('.base')||{}).textContent||'',trecho:f.querySelector('q').textContent})));
  const acha=n=>{const x=a.find(y=>y.nome===n);assert.ok(x,n+' precisa ser apontada');return x};
  assert.match(acha('Renúncia ao benefício de ordem').base,/arts\. 827 e 828/);
  assert.match(acha('Benfeitorias').base,/1\.219/);
  assert.match(acha('Arras / sinal').base,/417 a 420/);
  assert.match(acha('Resolução automática').base,/art\. 474/);
  assert.match(acha('Vícios ocultos').base,/441 a 446/);
  const ren=acha('Renúncia de direitos');assert.match(ren.base,/art\. 424/);
  assert.doesNotMatch(ren.trecho,/foro|benefício de ordem/);
  assert.match(acha('Foro de eleição').base,/CPC, art\. 63/);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('contrato social: aviso no resumo, fiança só como restrição e renúncia ao cargo não alertam',async()=>{
  const p=await pagina();
  await analisa(p,['CONTRATO SOCIAL DA SOCIEDADE EXEMPLO LTDA',
    'CLÁUSULA 3ª. O capital social é de R$ 100.000,00, dividido em 100.000 quotas de R$ 1,00 cada, distribuídas entre os sócios quotistas.',
    'CLÁUSULA 6ª. A administração da sociedade caberá ao sócio administrador. Parágrafo quarto – A cessação do exercício do cargo de administrador da Sociedade deverá ser averbada no registro competente no prazo máximo de 10 (dez) dias, seja por ter havido a destituição do administrador, seja em razão de sua renúncia.',
    'CLÁUSULA 7ª. A Sociedade somente poderá prestar fianças, avais ou outras garantias, em favor de terceiros, após a aprovação prévia de sócios representando 75% (setenta e cinco por cento) do capital social.',
    'CLÁUSULA 8ª. Este contrato será arquivado na Junta Comercial.'].join('\n'));
  const nomes=await p.$$eval('.find .ft',fs=>fs.map(f=>f.textContent));
  assert.ok(!nomes.includes('Fiança / devedor solidário'),'fiança como restrição não é alerta');
  assert.ok(!nomes.includes('Renúncia de direitos'),'renúncia ao cargo não é alerta');
  assert.match(await p.textContent('.resumo'),/Parece um contrato social/);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('regras v15: proibir cancelamento avisa com o CDC; multa do aluguel cita a Lei do Inquilinato',async()=>{
  const p=await pagina();
  await analisa(p,['CLÁUSULA 1. Contratado por telefone. Não há cancelamento após a assinatura.',
    'CLÁUSULA 2. O LOCATÁRIO pagará 3 aluguéis de multa, seja qual for o tempo restante.'].join('\n'));
  let nomes=await p.$$eval('.find .ft',fs=>fs.map(f=>f.textContent));
  assert.ok(nomes.includes('Cancelamento proibido'));assert.ok(nomes.includes('Multa e cláusula penal'));
  const t=await p.textContent('body');assert.match(t,/art\. 49 \(7 dias/);assert.match(t,/Lei 8\.245\/1991, art\. 4º/);
  await analisa(p,['CLÁUSULA 1. O cancelamento poderá ser pedido a qualquer momento, sem multa.',
    'CLÁUSULA 2. O CLIENTE poderá cancelar o plano com aviso de 30 dias.',
    'CLÁUSULA 3. O VENDEDOR providenciará a baixa e o cancelamento da hipoteca.',
    'CLÁUSULA 4. Fica eleito o foro da comarca de Manaus.'].join('\n'));
  nomes=await p.$$eval('.find .ft',fs=>fs.map(f=>f.textContent));
  assert.ok(!nomes.includes('Cancelamento proibido'));
});
test('regras v16: retenções, responsabilidade por tributos e reequilíbrio',async()=>{
  const p=await pagina();const nomes=()=>p.$$eval('.find .ft',fs=>fs.map(f=>f.textContent));
  const R='Retenções no pagamento',T='Responsabilidade por tributos',Q='Reequilíbrio econômico-financeiro';
  await analisa(p,['CLÁUSULA 1. Do valor de cada medição será retido 5% a título de garantia.',
    'CLÁUSULA 2. Cada parte é responsável pelos tributos que lhe couberem.',
    'CLÁUSULA 3. Fica assegurado o reequilíbrio econômico-financeiro do contrato.'].join('\n'));
  let n=await nomes();for(const x of [R,T,Q])assert.ok(n.includes(x),x+' precisa aparecer');
  const t=await p.textContent('body');assert.match(t,/Código Tributário Nacional, art\. 123/);assert.match(t,/art\. 317/);assert.match(t,/8\.212\/1991, art\. 31/);
  await analisa(p,['CLÁUSULA 1. Os dados pessoais serão retidos pelo prazo de 5 anos após o pagamento.',
    'CLÁUSULA 2. O LOCATÁRIO não terá direito de retenção por benfeitorias, qualquer que seja o valor.',
    'CLÁUSULA 3. As penalidades impostas correrão por conta da CONTRATADA.',
    'CLÁUSULA 4. O preço será reajustado pelo IPCA a cada 12 meses.',
    'CLÁUSULA 5. O pagamento será feito sem qualquer retenção.'].join('\n'));
  n=await nomes();for(const x of [R,T,Q])assert.ok(!n.includes(x),x+' não devia aparecer');
  assert.deepEqual(p.erros,[]);await p.context().close();
});
test('o resultado abre no começo, não no fim da página',async()=>{
  for(const opc of [{},{viewport:{width:390,height:740}}]){
    const p=await pagina(opc);await analisa(p,LONGO);await p.waitForTimeout(900);
    const d=await p.evaluate(()=>{const s=document.getElementById('scroll');return {topo:document.getElementById('typ').getBoundingClientRect().top-s.getBoundingClientRect().top,alt:s.clientHeight,fim:s.scrollHeight-s.scrollTop-s.clientHeight}});
    assert.ok(d.topo>=0&&d.topo<d.alt,'a frase de abertura precisa estar na tela: '+JSON.stringify(d));assert.ok(d.fim>500);
    assert.deepEqual(p.erros,[]);await p.context().close();
  }
});
test('revisão de falsos positivos (v14): a palavra aparece, mas o sentido é outro',async()=>{
  const p=await pagina();
  await analisa(p,['CLÁUSULA 1. A LOCATÁRIA poderá devolver o imóvel após 12 meses sem qualquer multa.',
    'CLÁUSULA 2. O imóvel destina-se ao uso exclusivo residencial da LOCATÁRIA.',
    'CLÁUSULA 3. A tolerância de qualquer das partes quanto ao descumprimento não implicará renúncia ou novação.',
    'CLÁUSULA 4. A CONTRATADA manterá índice de disponibilidade de 99,5% ao mês.',
    'CLÁUSULA 5. A CONTRATADA deverá garantir a confidencialidade das informações recebidas.',
    'CLÁUSULA 6. O financiamento terá carência de 6 meses para o pagamento da primeira parcela.',
    'CLÁUSULA 7. A CONTRATADA deverá manter a renovação das licenças ambientais exigidas por lei.',
    'CLÁUSULA 8. O LOCADOR declara ter a titularidade do imóvel, livre de ônus.'].join('\n'));
  const nomes=await p.$$eval('.find .ft',fs=>fs.map(f=>f.textContent));
  for(const n of ['Multa e cláusula penal','Exclusividade','Renúncia de direitos','Reajuste de preço','Garantia','Fidelidade / permanência mínima','Renovação / prorrogação','Propriedade intelectual'])
    assert.ok(!nomes.includes(n),n+' não deveria aparecer');
  await analisa(p,['CLÁUSULA 1. Qualquer das partes poderá rescindir este contrato a qualquer tempo.',
    'CLÁUSULA 2. O aluguel será corrigido anualmente pela variação do IGP-M.',
    'CLÁUSULA 3. A CONTRATADA não garante resultados específicos.'].join('\n'));
  const n2=await p.$$eval('.find .ft',fs=>fs.map(f=>f.textContent));
  for(const n of ['Rescisão','Reajuste de preço','Garantia'])assert.ok(n2.includes(n),n+' precisa aparecer');
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('regras do advogado: criar pelo botão, "precisa constar", "só em contratos que mencionem", exportar e importar',async()=>{
  const p=await pagina();const nomes=()=>p.$$eval('.find .ft',f=>f.map(x=>x.textContent));
  const envia=async t=>{await p.evaluate(t=>{document.getElementById('drawer').classList.remove('open');document.getElementById('input').value=t;document.getElementById('send').click()},t);await p.waitForSelector('#rest.show');await p.waitForTimeout(300)};
  const T='CONTRATO DE PUBLICIDADE\nCLÁUSULA 1. A INFLUENCIADORA publicará 3 vídeos por mês, sem garantia de resultado.\nCLÁUSULA 2. Fica eleito o foro da Comarca de São Paulo.';
  await analisa(p,T);
  await p.$eval('#openrules',b=>b.click());await p.click('#addrule');
  await p.fill('#f-name','Cláusula de uso de IA');await p.selectOption('#f-tipo','falta');
  await p.fill('#f-termos','inteligência artificial\nIA');await p.fill('#f-quando','influenci*');await p.selectOption('#f-sev','alto');
  await p.click('#f-test');assert.match(await p.textContent('#f-res'),/vai avisar/);
  await p.click('#f-save');
  assert.ok((await nomes()).includes('Cláusula de uso de IA'),'"garantia" não conta como "IA": a regra avisa');
  assert.match(await p.$eval('.find.alto .tagminha',x=>x.textContent),/Sua regra/);
  await envia(T+'\nCLÁUSULA 3. É vedado o uso de Inteligencia Artificial nos vídeos.');
  assert.ok(!(await nomes()).includes('Cláusula de uso de IA'),'com a cláusula de IA, não avisa');
  await envia('CONTRATO DE LOCAÇÃO. CLÁUSULA 1. O aluguel mensal é de R$ 2.000,00, com foro em Recife.');
  assert.ok(!(await nomes()).includes('Cláusula de uso de IA'),'contrato sem influenciador: a regra não se aplica');
  // exportar e importar em outro navegador
  await p.$eval('#openrules',b=>b.click());
  const [d]=await Promise.all([p.waitForEvent('download'),p.click('#exprules')]);
  const arq=path.join(require('os').tmpdir(),'clausa-regras-'+Date.now()+'.json');await d.saveAs(arq);
  const j=JSON.parse(fs.readFileSync(arq,'utf8'));assert.equal(j.regras.length,1);assert.deepEqual(j.regras[0].termos,['inteligência artificial','IA']);
  const q=await pagina();await q.goto(srv.url+'/app.html');await q.waitForTimeout(300);
  await q.setInputFiles('#impfile',arq);await q.waitForTimeout(300);fs.unlinkSync(arq);
  assert.match(await q.textContent('#modal'),/1 regra importada/);
  await q.evaluate(()=>{document.querySelectorAll('.modal.open').forEach(m=>m.classList.remove('open'))});
  await analisa(q,T);assert.ok((await q.$$eval('.find .ft',f=>f.map(x=>x.textContent))).includes('Cláusula de uso de IA'));
  assert.deepEqual(p.erros,[]);assert.deepEqual(q.erros,[]);await p.context().close();await q.context().close();
});

test('checklist do que falta em prestação de serviço: contrato fraco x contrato completo',async()=>{
  const p=await pagina();
  const lista=()=>p.$$eval('details.lgpd',ds=>{const d=ds.find(x=>/presta/i.test(x.querySelector('summary').textContent));return d?[...d.querySelectorAll('.li')].map(x=>x.querySelector('.st').textContent):null});
  await analisa(p,['CONTRATO DE PRESTAÇÃO DE SERVIÇOS DE BUFFET PARA EVENTO',
    'CLÁUSULA 1ª. O presente contrato tem por objeto a prestação de serviços de buffet para a festa de casamento dos CONTRATANTES, para 150 convidados.',
    'CLÁUSULA 2ª. O valor total é de R$ 30.000,00, pago em 3 parcelas mensais, sendo a última até 10 dias antes do evento.',
    'CLÁUSULA 3ª. Em caso de desistência pelos CONTRATANTES, não haverá devolução dos valores pagos.'].join('\n'));
  const fraco=await lista();assert.ok(fraco,'checklist de serviço precisa aparecer');assert.equal(fraco.length,11,'buffet não mostra direitos autorais nem sigilo');
  assert.equal(fraco.filter(x=>x==='✓').length,1,'só o encerramento está combinado');
  assert.match(await p.textContent('.resumo'),/10 pontos não foram encontrados/);
  await analisa(p,['CONTRATO DE PRESTAÇÃO DE SERVIÇOS DE BUFFET',
    'CLÁUSULA 1. O objeto consiste no fornecimento de jantar, bebidas e garçons, conforme o cardápio do Anexo I.',
    'CLÁUSULA 2. O serviço será realizado no dia 20/06/2027, das 19h às 2h, no endereço do evento informado pelos CONTRATANTES.',
    'CLÁUSULA 3. Os pratos seguirão o padrão de qualidade da degustação aprovada pelos CONTRATANTES.',
    'CLÁUSULA 4. Item faltante ou em desacordo com o cardápio dará direito a abatimento proporcional do preço.',
    'CLÁUSULA 5. Por atraso no início do serviço, a CONTRATADA pagará multa de 5% por hora.',
    'CLÁUSULA 6. Louças, equipamentos e deslocamento da equipe correm por conta da CONTRATADA.',
    'CLÁUSULA 7. O saldo de 50% será pago após a conclusão do evento.',
    'CLÁUSULA 8. Em caso de cancelamento com mais de 60 dias, os CONTRATANTES terão devolução de 80% do valor pago.',
    'CLÁUSULA 9. Serviços adicionais dependem de termo aditivo assinado pelas partes.',
    'CLÁUSULA 10. A CONTRATADA executará o serviço com equipe própria, sem subcontratação.'].join('\n'));
  assert.deepEqual(await lista(),Array(11).fill('✓'));
  const nomes=()=>p.$$eval('details.lgpd',ds=>{const d=ds.find(x=>/presta/i.test(x.querySelector('summary').textContent));return [...d.querySelectorAll('.li')].map(x=>x.textContent)});
  await analisa(p,['CONTRATO DE PRESTAÇÃO DE SERVIÇOS DE DESENVOLVIMENTO DE SOFTWARE',
    'CLÁUSULA 1. O objeto consiste no desenvolvimento de um aplicativo de agendamento para a CONTRATANTE.',
    'CLÁUSULA 2. O código-fonte e todos os direitos patrimoniais sobre o software pertencerão exclusivamente à CONTRATANTE.'].join('\n'));
  const sw=await nomes();assert.equal(sw.length,13,'software mostra direitos autorais e sigilo');
  assert.ok(sw.some(t=>/direitos autorais/.test(t)&&/Lei 9\.610/.test(t)));
  assert.ok(sw.some(t=>/sigilo/i.test(t)));
  await analisa(p,'CONTRATO DE LOCAÇÃO RESIDENCIAL. CLÁUSULA 1. O aluguel mensal é de R$ 2.000,00, com vencimento no dia 5.');
  assert.equal(await lista(),null,'locação não mostra a checklist de serviço');
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('prazos: número com ponto de milhar aparece inteiro na agenda',async()=>{
  const p=await pagina();
  await analisa(p,'CLÁUSULA 1. Este contrato será renovado automaticamente, salvo manifestação contrária com antecedência mínima de 1.000 (mil) anos.\nCLÁUSULA 2. O pagamento será mensal.');
  const t=await p.$eval('#rest',e=>e.innerText);
  assert.ok(t.includes('1.000 anos: aviso para não renovar'),'mostra 1.000 anos');
  assert.ok(!/(^|[^.\d])000 anos/.test(t),'não corta o milhar');
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('contrato de exemplo do app continua com 11 apontamentos',async()=>{
  const p=await pagina();await p.goto(srv.url+'/app.html');await p.waitForTimeout(300);await p.click('#ex');await p.waitForSelector('#rest.show');
  assert.equal((await achados(p)).length,11);await p.context().close();
});

for(const [arq,n] of [['contrato-servicos-ti-ficticio.pdf',26],['contrato-ficticio.pdf',22]]){
  test(`PDF ${arq}: ${n} apontamentos`,async()=>{
    const p=await pagina();await p.goto(srv.url+'/app.html');await p.waitForTimeout(300);
    await p.setInputFiles('#file',path.join(EXEMPLOS,arq));await p.waitForSelector('#rest.show',{timeout:30000});
    assert.equal((await achados(p)).length,n);await p.context().close();
  });
}

test('relatório em Word: gera .docx com resumo e checklist',async()=>{
  const p=await pagina();await analisa(p,LONGO);
  const [d]=await Promise.all([p.waitForEvent('download'),p.click('#dlw')]);const f=await d.path();
  const zip=fs.readFileSync(f);assert.equal(zip.slice(0,2).toString(),'PK','precisa ser um arquivo .docx (zip)');
  assert.ok(fs.statSync(f).size>3000);await p.context().close();
});

test('modo sigilo: contrato não vai para a nuvem',async()=>{
  const p=await pagina({},true);await p.goto(srv.url+'/app.html');await p.waitForTimeout(500);
  await p.click('#fmbtn');await p.click('#sigilo');await p.click('#mok');await p.waitForTimeout(200);
  await p.evaluate(t=>{document.getElementById('input').value=t},LONGO);await p.click('#send');await p.waitForSelector('#rest.show');await p.waitForTimeout(900);
  assert.deepEqual(await p.evaluate(()=>window.__salvos),[]);
  assert.equal(await p.isVisible('#selosig'),true);
  assert.deepEqual(await p.evaluate(()=>window.__rpc.filter(x=>x.n==='contar_passo').map(x=>x.a.passo)),['abriu_app'],'depois de ligar o sigilo nenhum passo é contado');await p.context().close();
});

test('contagem de uso: registra a análise sem nenhum conteúdo do contrato',async()=>{
  const p=await pagina({},true);await analisa(p,LONGO);await p.waitForTimeout(1800);
  const ev=await p.evaluate(()=>window.__rpc.filter(x=>x.n==='contar_analise'));
  assert.equal(ev.length,1);assert.deepEqual(Object.keys(ev[0].a),['apontamentos']);assert.equal(ev[0].a.apontamentos,26);
  assert.ok(!JSON.stringify(ev[0].a).includes('CLÁUSULA'),'não pode mandar texto do contrato');
  assert.deepEqual(await p.evaluate(()=>window.__eventos),[],'não grava direto na tabela');
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('contagem de uso: sem login também conta, e o app não quebra se o banco recusar',async()=>{
  const p=await pagina();await analisa(p,LONGO);await p.waitForTimeout(1800);
  const ev=await p.evaluate(()=>window.__rpc.filter(x=>x.n==='contar_analise'));
  assert.equal(ev.length,1);assert.deepEqual(ev[0].a,{apontamentos:26});
  assert.equal((await achados(p)).length,26);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('login: senha errada avisa em português; senha certa abre o app',async()=>{
  const p=await pagina();await p.goto(srv.url+'/entrar.html');await p.waitForTimeout(300);
  await p.fill('#e1','teste@exemplo.com');await p.click('#f-mail .btn');await p.fill('#p1','errada');await p.click('#f-in .btn');await p.waitForTimeout(300);
  assert.equal(await p.textContent('#err-in'),'E-mail ou senha incorretos.');
  await p.fill('#p1','certa123');await p.click('#f-in .btn');await p.waitForURL(/app\.html/);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

// "Supabase" falso com verificação em duas etapas (TOTP)
const mockMfa=(nivel)=>`window.__mfa=[];window.supabase={createClient:()=>{const b={select(){return b},order(){return b},eq(){return b},maybeSingle(){return b},single(){return b},upsert(){return b},insert(){return b},delete(){return b},then(ok,er){return Promise.resolve({data:[],error:null}).then(ok,er)}};
  let aal='${nivel}',fatores=aal==='nenhum'?[]:[{id:'f1',factor_type:'totp',status:'verified'}];
  return {auth:{getSession:async()=>({data:{session:{user:{id:'u1',email:'teste@exemplo.com',user_metadata:{}},access_token:'t'}}}),signOut:async()=>({}),refreshSession:async()=>({}),
    mfa:{getAuthenticatorAssuranceLevel:async()=>({data:{currentLevel:aal==='aal2'?'aal2':'aal1',nextLevel:fatores.some(f=>f.status==='verified')?'aal2':'aal1'}}),
      listFactors:async()=>({data:{all:fatores,totp:fatores.filter(f=>f.status==='verified')}}),
      enroll:async()=>{fatores.push({id:'f2',factor_type:'totp',status:'unverified'});return {data:{id:'f2',totp:{qr_code:'data:image/svg+xml;utf-8,<svg xmlns="http://www.w3.org/2000/svg"/>',secret:'SEGREDO123'}}}},
      unenroll:async({factorId})=>{fatores=fatores.filter(f=>f.id!==factorId);window.__mfa.push('unenroll');return {data:{}}},
      challengeAndVerify:async({factorId,code})=>{window.__mfa.push(code);if(code!=='123456')return {error:{message:'Invalid TOTP code entered'}};fatores.forEach(f=>{if(f.id===factorId)f.status='verified'});aal='aal2';return {data:{}}}}},
    from:()=>b,rpc:async()=>({data:null}),functions:{invoke:async()=>({data:null})}}}};`;
async function paginaMfa(nivel){const c=await nav.newContext({viewport:{width:1300,height:900}});await c.route('**/supabase.js',r=>r.fulfill({contentType:'text/javascript',body:mockMfa(nivel)}));await c.route('**/*cloudflareinsights.com/**',r=>r.abort());const p=await c.newPage();p.erros=[];p.on('pageerror',e=>p.erros.push(e.message));return p}

test('duas etapas: só a senha não abre o app; código errado avisa, código certo entra',async()=>{
  const p=await paginaMfa('aal1');
  await p.goto(srv.url+'/app.html');await p.waitForURL(/entrar\.html\?codigo=1/,{timeout:8000});
  await p.waitForSelector('#cod');
  await p.fill('#cod','111111');await p.click('#f-cod .btn');
  await p.waitForFunction(()=>/não confere/.test(document.getElementById('err-cod').textContent));
  await p.fill('#cod','123456');await p.click('#f-cod .btn');
  await p.waitForURL(/app\.html/,{timeout:8000});
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('duas etapas: ligar pelo menu (QR, código errado pede de novo, código certo liga)',async()=>{
  const p=await paginaMfa('nenhum');
  await p.goto(srv.url+'/app.html');await p.waitForTimeout(500);
  await p.click('#fmbtn');await p.click('#open2fa');
  await p.waitForSelector('#modal.open img[alt^="Código QR"]');
  assert.match(await p.$eval('#mtxt',x=>x.textContent),/SEGREDO123/);
  await p.fill('#minp','999999');await p.click('#mok');
  await p.waitForFunction(()=>/não confere/.test(document.getElementById('mtxt').textContent));
  await p.fill('#minp','123456');await p.click('#mok');
  await p.waitForFunction(()=>/ligada ✓/.test(document.getElementById('mttl').textContent));
  assert.deepEqual(await p.evaluate(()=>window.__mfa),['999999','123456']);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('celular: sem rolagem para o lado no app, no login e no site',async()=>{
  const p=await pagina({...devices['Pixel 7']});
  for(const u of ['/app.html','/entrar.html','/index.html','/seguranca.html']){await p.goto(srv.url+u);await p.waitForTimeout(400);
    const [w,iw]=await p.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);assert.ok(w<=iw,`${u}: largura ${w} > ${iw}`)}
  await p.context().close();
});

test('link 1 toque: teste.html abre o app já analisando o exemplo, sem contar como análise',async()=>{
  const p=await pagina({viewport:{width:390,height:844}});
  await p.goto(srv.url+'/teste.html');
  await p.waitForURL(/app\.html/,{timeout:8000});
  await p.waitForSelector('#rest.show',{timeout:20000});
  assert.ok((await achados(p)).length>=4,'o exemplo mostra cartões');
  assert.match(await p.textContent('.exfaixa'),/exemplo[\s\S]*é grátis, sem cadastro/);
  assert.ok(!(await p.url()).includes('exemplo'),'o endereço fica limpo');
  assert.equal((await p.evaluate(()=>window.__rpc.filter(x=>x.n==='contar_analise'))).length,0,'exemplo não conta como análise');
  await p.click('#exmeu');await p.waitForTimeout(300);
  assert.equal(await p.inputValue('#input'),'');
  assert.ok(!(await p.$('.exfaixa')),'faixa some no contrato novo');
  // voltar pelo link não cria outro exemplo
  await p.goto(srv.url+'/app.html?exemplo');await p.waitForSelector('#rest.show',{timeout:20000});
  assert.equal(await p.evaluate(()=>JSON.parse(localStorage.getItem('clausa-convos')||'[]').filter(x=>x.exemplo).length),1);
  // contrato colado de verdade conta
  await p.evaluate(()=>{document.getElementById('new').click()});await p.waitForTimeout(200);
  await p.evaluate(t=>{document.getElementById('input').value=t},'CLÁUSULA 1. A multa por rescisão antecipada será de 50% do valor total do contrato, devida pela parte que der causa.');
  await p.click('#send');await p.waitForSelector('#rest.show',{timeout:20000});
  assert.equal((await p.evaluate(()=>window.__rpc.filter(x=>x.n==='contar_analise'))).length,1);
  assert.deepEqual(p.erros,[]);
  await p.context().close();
});

// ---------- "Não perca o prazo": lembrete no calendário (.ics) ----------
const VIG='CLÁUSULA 1. O presente contrato vigorará pelo prazo de 12 (doze) meses, com início em 15/01/2027.\n';
const REN='CLÁUSULA 2. Findo o prazo, o contrato será renovado automaticamente por iguais períodos, salvo manifestação em contrário com antecedência mínima de 90 (noventa) dias.\n';
async function abrePrazo(texto,{hoje='2026-12-22T12:00:00',opc={}}={}){
  const p=await pagina({timezoneId:'America/Sao_Paulo',...opc});await p.clock.setFixedTime(new Date(hoje+'-03:00'));
  await analisa(p,texto);if(await p.$('#pzabre'))await p.click('#pzabre');return p;
}
const valores=p=>p.evaluate(()=>Object.fromEntries(['pzini','pzdur','pzun','pzfim','pzav','pznome'].map(i=>[i,document.getElementById(i).value])));
const resultado=p=>p.$eval('#pzres',x=>x.innerText.replace(/\s+/g,' ').trim());
async function preenche(p,o){for(const [k,v] of Object.entries(o))k==='pzun'?await p.selectOption('#'+k,v):await p.fill('#'+k,v)}
async function baixaIcs(p){const [d]=await Promise.all([p.waitForEvent('download'),p.click('#pzgera')]);return {nome:d.suggestedFilename(),txt:fs.readFileSync(await d.path(),'utf8')}}

test('prazo: preenche início, duração e aviso de 90 dias e faz a conta em português claro',async()=>{
  const p=await abrePrazo(VIG+REN);
  assert.deepEqual(await valores(p),{pzini:'2027-01-15',pzdur:'12',pzun:'meses',pzfim:'',pzav:'90',pznome:'Contrato: último dia para avisar que não quer renovar'});
  const r=await resultado(p);
  assert.match(r,/O contrato vai até 14\/01\/2028\. Para não renovar, avise até 16\/10\/2027\./);
  assert.match(r,/Confira no contrato: a contagem pode mudar \(dias úteis, forma do aviso\)/);
  assert.match(r,/16\/09\/2027, 09\/10\/2027, 15\/10\/2027/);
  assert.doesNotMatch(await p.$eval('#pz',x=>x.innerText),/notifica[çc][ãa]o do Clausa|\bIA\b/i);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('prazo: sem data clara o início fica em branco; vazio, inválido e aviso maior que a vigência avisam',async()=>{
  let p=await abrePrazo(LONGO); // conta da assinatura e tem a linha "Brasília/DF, 27 de novembro de 2026."
  assert.equal((await valores(p)).pzini,'2026-11-27');assert.match(await p.textContent('#pzd1'),/data de assinatura/);await p.context().close();
  p=await abrePrazo(LONGO.replace(/^.*27 de novembro de 2026.*$/m,'Local e data: ____/____/______'));
  assert.deepEqual(await valores(p),{pzini:'',pzdur:'36',pzun:'meses',pzfim:'',pzav:'90',pznome:'Contrato: último dia para avisar que não quer renovar'});
  await p.click('#pzgera');
  assert.match(await resultado(p),/Preencha a data de início/);
  assert.equal(await p.evaluate(()=>document.activeElement.id),'pzini');
  assert.equal(await p.getAttribute('#pzini','aria-invalid'),'true');
  await preenche(p,{pzini:'2027-01-15',pzdur:'2',pzav:'90'});assert.match(await resultado(p),/maior que a duração do contrato/);
  await preenche(p,{pzdur:'abc'});assert.match(await resultado(p),/número inteiro/);
  await preenche(p,{pzdur:'0'});assert.match(await resultado(p),/número inteiro/);
  await preenche(p,{pzdur:'12',pzav:''});assert.match(await resultado(p),/Preencha com quantos dias/);
  await preenche(p,{pzav:'90',pznome:' '});await p.click('#pzgera');assert.match(await resultado(p),/Dê um nome/);
  await preenche(p,{pznome:'x',pzini:'0202-01-15'});assert.match(await resultado(p),/Data inválida/);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('prazo: o que o contrato diz é lido com cuidado (e o que não diz não é chutado)',async()=>{
  const p=await pagina();
  const casos=[
    ['datas por extenso e fim escrito','CLÁUSULA 1. A vigência deste contrato será de 1º de março de 2027 a 28 de fevereiro de 2028.\n'+REN,{pzini:'2027-03-01',pzfim:'2028-02-28',pzdur:'',pzav:'90'}],
    ['conta da assinatura','CLÁUSULA 1. O contrato terá vigência de 1 (um) ano, contado da data de sua assinatura.\nBrasília/DF, 27 de novembro de 2026.',{pzini:'2026-11-27',pzdur:'1',pzun:'anos',pzav:''}],
    ['data de assinatura solta não vira início','CLÁUSULA 1. O contrato terá vigência de 12 meses.\nBrasília/DF, 27 de novembro de 2026.',{pzini:'',pzdur:'12'}],
    ['duas datas de início = dúvida','CLÁUSULA 1. Vigência com início em 01/02/2027.\nCLÁUSULA 2. O prazo de vigência tem início em 01/03/2027.\n'+REN,{pzini:'',pzav:'90'}],
    ['data que não existe','CLÁUSULA 1. O contrato vigorará por 12 meses, com início em 31/02/2027.',{pzini:'',pzdur:'12'}],
    ['pagamento não é início nem duração','CLÁUSULA 1. O contrato terá vigência de 24 meses.\nCLÁUSULA 2. O prazo de pagamento é de 30 dias, com início em 10/02/2027.',{pzini:'',pzdur:'24',pzav:''}],
    ['aviso para encerrar não é aviso para não renovar',VIG+'CLÁUSULA 2. O contrato renova automaticamente por períodos de 6 meses.\nCLÁUSULA 3. O cancelamento depende de aviso prévio de 60 dias.',{pzdur:'12',pzav:''}],
    ['aviso em meses não é convertido',VIG+'CLÁUSULA 2. O contrato será renovado automaticamente, salvo aviso com 3 meses de antecedência.',{pzdur:'12',pzav:''}],
    ['dias úteis não são convertidos',VIG+'CLÁUSULA 2. O contrato será renovado automaticamente, salvo aviso com 30 (trinta) dias úteis de antecedência.',{pzdur:'12',pzav:''}],
    ['exemplo do app','CLÁUSULA 1. O prazo de vigência é de 24 meses, renovado automaticamente por iguais períodos, salvo aviso prévio de 60 dias.',{pzini:'',pzdur:'24',pzav:'60'}],
  ];
  for(const [nome,texto,esp] of casos){
    await analisa(p,texto);await p.click('#pzabre');const v=await valores(p);
    for(const k in esp)assert.equal(v[k],esp[k],nome+': '+k);
    if(/úteis/.test(nome))assert.match(await p.textContent('#pzd4'),/30 dias úteis.*não converte dias úteis/);
    if(/encerrar/.test(nome))assert.match(await p.textContent('#pzd4'),/60 dias de aviso para encerrar/);
    await p.evaluate(()=>document.getElementById('new').click());
  }
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('prazo: a área não aparece quando não há prazo que faça sentido lembrar',async()=>{
  const p=await pagina();
  for(const t of ['CLÁUSULA 1. A multa por rescisão antecipada será de 50% do valor total do contrato, devida em 30 dias pela parte que der causa.',
    'CLÁUSULA 1. O contrato vigorará por prazo indeterminado.\nCLÁUSULA 2. A multa é de 10% do valor, com pagamento no prazo de 5 dias.',
    'CLÁUSULA 1. O sigilo permanece pelo prazo de 5 (cinco) anos após a vigência deste contrato.\nCLÁUSULA 2. A garantia terá vigência de 12 meses.\nCLÁUSULA 3. A multa é de 10%.',
    'CLÁUSULA 1. A renovação de licenças e alvarás cabe à CONTRATADA, com 30 dias de antecedência.\nCLÁUSULA 2. Não haverá renovação automática. A multa é de 10%.']){
    await analisa(p,t);assert.equal(await p.$('#pz'),null,t);await p.evaluate(()=>document.getElementById('new').click())}
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('prazo: fim de mês, ano bissexto e fusos diferentes dão a mesma conta',async()=>{
  for(const fuso of ['America/Sao_Paulo','Pacific/Kiritimati','Pacific/Pago_Pago']){
    const p=await abrePrazo(VIG+REN,{opc:{timezoneId:fuso}});
    // início, duração, unidade, aviso → fim, limite. O fim é a véspera do dia "cheio" (31/01 + 1 mês = 28 ou 29/02)
    for(const [ini,n,un,av,fim,lim] of [
      ['2027-01-31','1','meses','0','27/02/2027','27/02/2027'],['2028-01-31','1','meses','0','28/02/2028','28/02/2028'],
      ['2027-01-31','3','meses','10','29/04/2027','19/04/2027'],['2028-02-29','12','meses','30','27/02/2029','28/01/2029'],
      ['2027-03-01','1','anos','1','29/02/2028','28/02/2028'],['2027-01-01','90','dias','30','31/03/2027','01/03/2027'],
      ['2026-12-31','2','meses','0','27/02/2027','27/02/2027']]){
      await preenche(p,{pzini:ini,pzdur:n,pzun:un,pzav:av});
      const r=await resultado(p);assert.ok(r.includes(`O contrato vai até ${fim}. Para não renovar, avise até ${lim}.`),`${fuso} ${ini}+${n} ${un}: ${r}`)}
    await p.context().close();
  }
});

test('prazo: data-limite já passada avisa e calcula o próximo ciclo; sem renovação não oferece',async()=>{
  let p=await abrePrazo(VIG+REN,{hoje:'2027-11-01T10:00:00'});
  assert.match(await resultado(p),/já passou: era 16\/10\/2027.*vai até 14\/01\/2028.*pode renovar por mais 12 meses/);
  await p.click('#pzprox');
  assert.match(await resultado(p),/renovou 1 vez, por 12 meses: O contrato vai até 14\/01\/2029\. Para não renovar, avise até 16\/10\/2028\./);
  await preenche(p,{pzini:'2020-01-31'});assert.match(await resultado(p),/já passou/,'mexer na data volta para o 1º ciclo');
  await p.click('#pzprox');assert.match(await resultado(p),/renovou 7 vezes.*vai até 30\/01\/2028\. Para não renovar, avise até 01\/11\/2027\. É hoje/);
  assert.deepEqual(p.erros,[]);await p.context().close();
  // no próprio dia ainda dá tempo: evento sem alarme
  p=await abrePrazo(VIG+REN,{hoje:'2027-10-16T23:30:00'});assert.match(await resultado(p),/avise até 16\/10\/2027\. É hoje\..*sem alarme/);
  assert.ok(!(await baixaIcs(p)).txt.includes('VALARM'));await p.context().close();
  p=await abrePrazo(VIG,{hoje:'2029-01-01T10:00:00'});await preenche(p,{pzav:'0'});
  assert.match(await resultado(p),/já passou: era 14\/01\/2028/);assert.equal(await p.$('#pzprox'),null);
  let baixou=false;p.on('download',()=>{baixou=true});await p.click('#pzgera');await p.waitForTimeout(300);assert.equal(baixou,false);
  await p.context().close();
});

test('prazo: .ics válido (RFC 5545), sem trecho do contrato, com alarmes que ainda não passaram',async()=>{
  const p=await abrePrazo(VIG+REN+'CLÁUSULA 3. A CONTRATADA Empresa Fictícia XYZ prestará os serviços.');
  let {nome,txt}=await baixaIcs(p);
  assert.equal(nome,'lembrete-contrato.ics');assert.match(await resultado(p),/Arquivo criado: lembrete-contrato\.ics/);
  assert.equal(await p.isVisible('#pzbaixa'),false,'sem compartilhar, um botão só');
  assert.ok(txt.endsWith('END:VCALENDAR\r\n'));assert.ok(!/[^\r]\n|\r[^\n]/.test(txt),'só CRLF');
  assert.ok(txt.split('\r\n').every(l=>Buffer.byteLength(l)<=75),'linhas de até 75 octetos');
  let u=txt.replace(/\r\n /g,'');
  for(const l of ['VERSION:2.0','DTSTART;VALUE=DATE:20271016','DTEND;VALUE=DATE:20271017','SUMMARY:Contrato: último dia para avisar que não quer renovar'])assert.ok(u.includes('\r\n'+l+'\r\n'),l);
  assert.match(u,/\r\nUID:[^\r]+@clausa\r\n/);assert.match(u,/\r\nDTSTAMP:20261222T150000Z\r\n/);
  assert.deepEqual(u.match(/TRIGGER:\S+/g),['TRIGGER:-P29DT15H','TRIGGER:-P6DT15H','TRIGGER:-PT15H']); // 9h, 30, 7 e 1 dia antes
  assert.equal(u.match(/BEGIN:VEVENT/g).length,1);assert.equal(u.match(/BEGIN:VALARM/g).length,u.match(/END:VALARM/g).length);
  assert.ok(!/XYZ|CONTRATADA|CLÁUSULA|noventa/.test(u),'nada do contrato no arquivo');
  // caracteres especiais no nome, linha longa e alarme de 30 dias que já passou
  await p.clock.setFixedTime(new Date('2027-10-01T12:00:00-03:00'));
  await p.fill('#pznome','Aviso; locação, sala 2 \\ '+'ção'.repeat(25));
  txt=(await baixaIcs(p)).txt;u=txt.replace(/\r\n /g,'');
  assert.ok(u.includes('SUMMARY:Aviso\\; locação\\, sala 2 \\\\ '+'ção'.repeat(25)));
  assert.ok(txt.split('\r\n').every(l=>Buffer.byteLength(l)<=75));assert.ok(!txt.includes('\ufffd'));
  assert.deepEqual(u.match(/TRIGGER:\S+/g),['TRIGGER:-P6DT15H','TRIGGER:-PT15H']);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('prazo: no modo sigilo, com login, cria o lembrete sem nenhuma requisição de rede',async()=>{
  const p=await pagina({},true);await p.goto(srv.url+'/app.html');await p.evaluate(()=>localStorage.setItem('clausa-sigilo','true'));
  // o app confere sozinho se há versão nova 4 s depois de abrir (só busca o app.html): espera isso passar antes de medir
  const versao=p.waitForRequest(/app\.html\?v=/);await analisa(p,VIG+REN);await versao;await p.waitForTimeout(500);
  const reqs=[];p.on('request',r=>{if(!r.url().startsWith('blob:'))reqs.push(r.url())});const chamadas=await p.evaluate(()=>window.__rpc.length);
  await p.context().setOffline(true);
  await p.click('#pzabre');await p.fill('#pzini','2030-01-15');
  assert.match((await baixaIcs(p)).txt,/DTSTART;VALUE=DATE:20301016/);await p.waitForTimeout(900);
  assert.deepEqual(reqs,[]);assert.equal(await p.evaluate(()=>window.__rpc.length),chamadas);
  assert.deepEqual(await p.evaluate(()=>[window.__salvos,window.__eventos]),[[],[]]);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('prazo no celular: compartilha o arquivo; cancelar não baixa, falha baixa; cabe em 390 px e funciona no teclado',async()=>{
  const p=await pagina({...devices['iPhone 13'],viewport:{width:390,height:844}});
  await p.addInitScript(()=>{window.__comp=[];window.__erro='';navigator.canShare=d=>!!d.files;
    navigator.share=async d=>{window.__comp.push([Object.keys(d).join(),d.files[0].name,d.files[0].type,await d.files[0].text()]);if(window.__erro)throw new DOMException('x',window.__erro)}});
  await analisa(p,VIG+REN);
  assert.equal(await p.getAttribute('#pzabre','aria-expanded'),'false');
  await p.focus('#pzabre');await p.keyboard.press('Enter');assert.equal(await p.getAttribute('#pzabre','aria-expanded'),'true');
  await p.fill('#pzini','2030-01-15');
  const fora=await p.$$eval('#pz *',es=>es.filter(e=>e.offsetParent&&e.getBoundingClientRect().right>innerWidth).map(e=>e.id||e.className));assert.deepEqual(fora,[]);
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  assert.equal(await p.isVisible('#pzbaixa'),true);
  let n=0;p.on('download',()=>n++);
  await p.focus('#pznome');await p.keyboard.press('Enter');await p.waitForTimeout(300);
  const c=await p.evaluate(()=>window.__comp[0]);assert.deepEqual(c.slice(0,3),['files','lembrete-contrato.ics','text/calendar']);assert.match(c[3],/^BEGIN:VCALENDAR\r\n/);
  await p.evaluate(()=>{window.__erro='AbortError'});await p.click('#pzgera');await p.waitForTimeout(400);assert.equal(n,0);
  await p.evaluate(()=>{window.__erro='NotAllowedError'});await p.click('#pzgera');await p.waitForTimeout(600);assert.equal(n,1);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('prazo não muda a demonstração: 1 alto, 12 atenção, 6 sem alerta',async()=>{
  const p=await abrePrazo(fs.readFileSync(path.join(EXEMPLOS,'relatorios','contrato-tecnologia-lgpd.txt'),'utf8'));
  assert.deepEqual(await p.$$eval('.sumbar .stat b',b=>b.slice(0,3).map(x=>x.textContent)),['1','12','6']);
  const v=await valores(p);assert.equal(v.pzdur,'12');assert.equal(v.pzini,'');assert.equal(v.pzav,'');
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('passos do app: manda só o nome do passo, uma vez, e o plano não bloqueia nada',async()=>{
  const p=await pagina({viewport:{width:390,height:844}});const passos=()=>p.evaluate(()=>window.__rpc.filter(x=>x.n==='contar_passo').map(x=>x.a));
  await p.goto(srv.url+'/app.html?exemplo');await p.waitForSelector('#rest.show',{timeout:20000});
  assert.ok(!(await p.$('.fimres')),'no exemplo só aparece o convite para testar');
  await p.click('#exmeu');await p.waitForTimeout(200);
  await p.evaluate(t=>{document.getElementById('input').value=t},LONGO);await p.click('#send');await p.waitForSelector('#rest.show',{timeout:20000});
  assert.match(await p.textContent('#plano'),/30 dias grátis[\s\S]*49,90/);
  assert.equal(await p.getAttribute('#plano a','href'),'advogados.html#inscricao');
  await p.click('[data-aj=ajudou_nao]');assert.match(await p.textContent('#ajudou'),/Obrigado/);
  const a=await passos();
  assert.deepEqual(a.map(x=>x.passo),['abriu_app','viu_exemplo','testar_meu','analisou','viu_plano','ajudou_nao']);
  assert.ok(a.every(x=>Object.keys(x).length===1),'só o nome do passo');
  const [w,iw]=await p.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);assert.ok(w<=iw);
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('plano fundador: o aviso continua depois de 31/01/2027, sem a data antiga',async()=>{
  const p=await pagina();await p.clock.install({time:new Date('2027-02-02T12:00:00-03:00')});await analisa(p,LONGO);
  assert.ok(await p.$('#ajudou'));assert.doesNotMatch(await p.textContent('#plano'),/31\/01/);await p.context().close();
});

test('foto do contrato: lê várias páginas na ordem, no aparelho, e avisa sem botão Cancelar sobrando',async()=>{
  const p=await pagina({viewport:{width:360,height:740}});
  await p.route('**/tesseract.min.js',r=>r.fulfill({contentType:'text/javascript',body:`window.Tesseract={createWorker:function(){var i=0;return Promise.resolve({recognize:function(cv){if(!(cv instanceof HTMLCanvasElement))throw new Error('canvas');i++;return Promise.resolve({data:{text:i===1?'CLÁUSULA 1. Todos os tributos correrão por conta exclusiva da CONTRATADA.':'CLÁUSULA 2. O contrato será renovado automaticamente por 12 meses.'}})},terminate:function(){return Promise.resolve()}})}}`}));
  await p.goto(srv.url+'/app.html');
  const png=Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==','base64');
  await p.setInputFiles('#file',[{name:'p1.png',mimeType:'image/png',buffer:png},{name:'p2.png',mimeType:'image/png',buffer:png}]);
  await p.waitForSelector('.modal.open');assert.match(await p.textContent('.modal'),/2 fotos/);assert.ok(await p.isVisible('#mcancel'));
  await p.click('#mok');await p.waitForSelector('#rest.show',{timeout:20000});
  const t=await p.textContent('#rest');assert.match(t,/Responsabilidade por tributos/);assert.match(t,/Renovação automática/);
  // foto que o navegador não abre: explica o que fazer
  await p.setInputFiles('#file',{name:'x.heic',mimeType:'image/heic',buffer:Buffer.from('nada')});
  await p.waitForSelector('.modal.open');await p.click('#mok');
  await p.waitForFunction(()=>/JPG ou PNG/.test(document.querySelector('.modal.open')?.textContent||''));
  assert.ok(!(await p.isVisible('#mcancel')),'aviso com um botão só');
  assert.deepEqual(p.erros,[]);await p.context().close();
});

test('copiar duas vezes seguidas: o botão volta ao nome certo',async()=>{
  const p=await pagina();await p.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.resolve()}}));
  await analisa(p,LONGO);await p.click('#rep');await p.waitForTimeout(500);await p.click('#rep');
  assert.equal(await p.textContent('#rep'),'Relatório copiado!');await p.waitForTimeout(2300);
  assert.equal(await p.textContent('#rep'),'Copiar relatório');await p.context().close();
});

test('mascote no celular: ao voltar para o topo, o balão não cobre o botão principal',async()=>{
  const p=await pagina({viewport:{width:390,height:780}});await p.goto(srv.url+'/advogados.html');await p.waitForSelector('.guia');
  await p.evaluate(()=>scrollTo(0,document.querySelector('#planos').offsetTop));await p.waitForFunction(()=>!document.querySelector('.guia').classList.contains('calado'));
  await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(900);
  assert.ok(await p.$eval('.guia',g=>g.classList.contains('calado')));await p.context().close();
});

test('abre PDF e Word de verdade pelo botão de arquivo',async()=>{
  const path=require('node:path');const p=await pagina();await p.goto(srv.url+'/app.html');
  // o botão chama o leitor certo: as funções existem e o texto do arquivo chega à análise
  await p.route('**/pdf.min.js',r=>r.fulfill({contentType:'text/javascript',body:`window.pdfjsLib={GlobalWorkerOptions:{},getDocument:function(){return {promise:Promise.resolve({numPages:1,getPage:function(){return Promise.resolve({getTextContent:function(){return Promise.resolve({items:[{str:'CLÁUSULA 1. Todos os tributos correrão por conta exclusiva da CONTRATADA.',hasEOL:true}]})}})}})}}}`}));
  await p.route('**/mammoth.browser.min.js',r=>r.fulfill({contentType:'text/javascript',body:`window.mammoth={extractRawText:function(){return Promise.resolve({value:'CLÁUSULA 2. O contrato será renovado automaticamente por 12 meses, sem aviso.'})}}`}));
  await p.setInputFiles('#file',path.join(__dirname,'..','exemplos','contrato-bufe-ficticio.pdf'));
  await p.waitForSelector('#rest.show',{timeout:15000});assert.match(await p.textContent('#rest'),/Responsabilidade por tributos/);
  await p.click('#new');await p.setInputFiles('#file',{name:'c.docx',mimeType:'application/octet-stream',buffer:Buffer.from('x')});
  await p.waitForFunction(()=>/Renovação automática/.test(document.querySelector('#rest.show')?.textContent||''),null,{timeout:15000});
  await p.click('#new');await p.setInputFiles('#file',{name:'c.txt',mimeType:'text/plain',buffer:Buffer.from('CLÁUSULA 3. A parte renuncia ao direito de indenização por qualquer prejuízo sofrido.')});
  await p.waitForFunction(()=>/enúncia/.test(document.querySelector('#rest.show')?.textContent||''),null,{timeout:15000});
  assert.deepEqual(p.erros,[]);await p.context().close();
});
