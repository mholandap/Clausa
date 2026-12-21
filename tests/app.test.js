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
  assert.equal(await p.isVisible('#selosig'),true);await p.context().close();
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
  assert.match(await p.textContent('.exfaixa'),/exemplo[\s\S]*grátis até 31\/01/);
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

