# python3 gera.py && node exporta.js : slides 1080x1440 no formato "não faça / faça"
import math
N=8
# risco de caneta contínuo: sai de um slide e entra no próximo
def y(x):return 726+7*math.sin(x/170)+4*math.sin(x/61+1)
def risco(i):
    a=i*1080;fim=8640 if i<N-1 else a+0
    p=' '.join(f"{'M' if k==0 else 'L'}{x-a:.0f} {y(x):.1f}" for k,x in enumerate(range(a-10,a+1100,10)))
    return f'<svg class="r" viewBox="0 0 1080 1440"><path d="{p}"/></svg>'
X='<svg class="ic" viewBox="0 0 48 48"><path d="M9 9 39 39M39 9 9 39" stroke="#C2273A" stroke-width="10" stroke-linecap="round"/></svg>'
V='<svg class="ic" viewBox="0 0 48 48"><rect x="1" y="1" width="46" height="46" rx="10" fill="#1F8A54"/><path d="M12 25 21 34 37 15" fill="none" stroke="#fff" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def l(*w):return ''.join(f'<i class="l" style="width:{k}%"></i>' for k in w)
def doc(t,c,k='',s=''):return f'<div class="doc {k}" style="{s}"><b class="dt">{t}</b>{c}</div>'
def par(nao,vn,sim,vs,obs=''):
    return f'''<section class="m a"><div class="t"><h2><em>NÃO</em> FAÇA ISSO {X}</h2><p>{nao}</p></div><div class="v">{vn}</div></section>
<section class="m b"><div class="t"><h2>FAÇA ISSO {V}</h2><p>{sim}</p>{f'<small>{obs}</small>' if obs else ''}</div><div class="v">{vs}</div></section>'''
S=[]
S.append('''<div class="capa"><h1>Assinar<br><i>correndo</i> <span>🏃</span></h1></div><div class="vs">VS</div><div class="capa dois"><h1>Assinar<br><span>😎</span> <i>esperto</i></h1></div>''')
S.append(par('Assinar com espaço em branco.',doc('CONTRATO',l(100,92,70)+'<p class="cp">Valor: R$ <u></u></p><p class="cp">Prazo: <u></u></p>'+l(96,60)+'<p class="ass">João</p>'),
 'Risque tudo o que sobrou vazio.',doc('CONTRATO',l(100,92,70)+'<p class="cp">Valor: R$ 1.200,00</p><p class="cp">Prazo: 12 meses</p><svg class="z" viewBox="0 0 300 130"><path d="M8 12H290L12 118H292"/></svg><p class="ass">João</p>'),'O que entrar ali depois fica <b>em cima da sua assinatura.</b>'))
S.append(par('Acreditar no “isso a gente nem cobra”.','<div class="zap"><div class="bo">E essa multa aqui?</div><div class="be">Relaxa, isso a gente nem cobra 😅</div><div class="bo">Ah, então tá!</div></div>',
 'Peça pra escrever no contrato.',doc('CONTRATO',l(100,84)+'<p class="cl ok"><b>Cláusula 8.</b> Não haverá multa por desistência.</p>'+l(96,70)),'Se nem cobra mesmo, <b>não custa nada escrever.</b>'))
S.append(par('Olhar só o valor da parcela.','<div class="pre"><s>só</s><b>12x</b><strong>R$ 99</strong><s>*leia as letras miúdas</s></div>',
 'Procure a multa e a renovação.',doc('LETRAS MIÚDAS',l(100)+'<p class="cl am"><b>Cláusula 9.</b> Multa de saída.</p>'+l(90)+'<p class="cl am"><b>Cláusula 14.</b> Renova sozinho por mais 12 meses.</p>'+l(70)),'Multa exagerada <b>o juiz tem que reduzir</b> (Código Civil, art. 413).'))
S.append('''<div class="meio"><div class="conta"><span class="av">C</span><div><b>Clausa</b><br>@clausa.app</div></div><p>Já assinou sem ler?<br>Dá <em>dois toques</em> aqui ❤️<br>A gente não conta pra ninguém.</p><p><b>Bora pros últimos…</b></p></div>''')
cal=''.join(f'<i class="{"hj" if d==10 else "ve" if d==27 else ""}">{d}</i>' for d in range(1,32))
S.append(par('Deixar o prazo na memória.','<div class="pen"><span>🤔</span><div>Acho que vence em…<br><b>março?</b></div></div>',
 'Ponha um aviso no calendário.',f'<div class="cal"><b>MARÇO</b><div>{cal}</div><p><i class="hj"></i> avisar que vai sair</p><p><i class="ve"></i> renova sozinho</p></div>','Coloque o aviso <b>antes do último dia</b> pra cancelar.'))
S.append(par('Assinar e ir embora sem cópia.','<div class="pen"><span>🙃</span><div>“Depois a gente<br><b>te manda.</b>”</div></div>',
 'Saia com a sua via completa.','<div class="pil">'+doc('ANEXOS',l(100),'','transform:rotate(7deg) translate(26px,-10px)')+doc('PÁG. 2',l(100),'','transform:rotate(3deg) translate(12px,-4px)')+doc('SUA VIA',l(100,92,97,70,100,86)+'<p class="ass">João</p><p class="ass d">Empresa</p>')+'</div>','Com <b>todas as páginas</b>, os anexos e a assinatura dos dois.'))
S.append('''<div class="meio f"><div class="conta"><span class="av">C</span><div><b>Clausa</b><br>@clausa.app</div></div><h3>Quem lê antes, negocia.<br><em>Quem lê depois, paga.</em></h3><p><b>Salva</b> pro dia da próxima assinatura.<br>E manda pra quem assina tudo correndo.</p><p class="cta">Teste com um contrato seu.<br><b>É grátis, o link tá na bio.</b></p></div>''')
css='''@font-face{font-family:C;src:url(../../img/fontes/cormorant-600.woff2)}@font-face{font-family:C;font-style:italic;src:url(../../img/fontes/cormorant-600-italico.woff2)}
*{box-sizing:border-box;margin:0;padding:0}body{background:#777;font-family:"Inter Display",Inter,"Noto Color Emoji";color:#0A1322}
.s{position:relative;width:1080px;height:1440px;background:#FBF9F5;overflow:hidden}.r{position:absolute;inset:0}.r path{fill:none;stroke:#23409A;stroke-width:5;stroke-linecap:round}
.m{position:absolute;left:76px;right:76px;display:flex;align-items:center;gap:44px}.a{top:130px;height:560px}.b{top:764px;height:560px;flex-direction:row}.t{flex:1.12}.v{flex:1;display:flex;justify-content:center}
h2{font-size:67px;line-height:1.04;font-weight:800;letter-spacing:-1.6px}h2 em{font-style:normal;color:#C2273A}.ic{width:58px;height:58px;vertical-align:-8px;margin-left:4px}
.t p{font-size:46px;line-height:1.14;font-weight:700;margin-top:22px;letter-spacing:-.6px}small{display:block;font-size:32px;line-height:1.32;margin-top:26px;color:#33405A}
.doc{width:392px;min-height:470px;background:#fff;border:2px solid #E4DDCE;border-radius:10px;padding:34px 32px;box-shadow:0 22px 46px rgba(10,19,34,.17);position:relative}.dt{display:block;font-size:25px;letter-spacing:3px;margin-bottom:24px;color:#0A1322}
.l{display:block;height:11px;border-radius:6px;background:#DAD8D3;margin:0 0 15px}.cp{font-size:30px;font-weight:600;margin:20px 0}.cp u{display:inline-block;width:150px;height:44px;border:3px dashed #C2273A;border-radius:6px;vertical-align:-10px;background:#FCECEE}
.ass{font-family:C;font-style:italic;font-size:50px;color:#23409A;border-top:3px solid #0A1322;margin-top:44px;padding:2px 10px;line-height:1.1}.ass.d{margin-top:20px}.z{width:100%;margin-top:14px}.z path{fill:none;stroke:#23409A;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}.z+.ass{margin-top:22px}
.cl{font-size:30px;line-height:1.28;padding:16px 18px;border-radius:8px;margin:10px 0 24px}.ok{background:#DDF1E6;border-left:7px solid #1F8A54}.am{background:#F6E9C8;border-left:7px solid #C9A24B}
.zap{width:410px;background:#0A1322;border-radius:34px;padding:38px 26px;display:flex;flex-direction:column;gap:20px;font-size:32px;line-height:1.25;box-shadow:0 22px 46px rgba(10,19,34,.25)}.zap div{padding:18px 22px;border-radius:22px;max-width:88%}.bo{background:#C9B183;align-self:flex-end}.be{background:#fff;align-self:flex-start}
.pre{width:410px;height:430px;background:#0A1322;border-radius:22px;color:#fff;padding:44px 38px;display:flex;flex-direction:column;box-shadow:0 22px 46px rgba(10,19,34,.25)}.pre s{text-decoration:none;font-size:20px;opacity:.6}.pre s:first-child{font-size:36px;opacity:1}.pre b{font-size:84px;line-height:1;color:#C9B183}.pre strong{font-size:116px;line-height:1.1;letter-spacing:-5px;font-weight:800;flex:1}
.pen{width:410px;height:400px;background:#0A1322;color:#fff;border-radius:22px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;text-align:center;font-size:38px;line-height:1.25;box-shadow:0 22px 46px rgba(10,19,34,.25)}.pen span{font-size:128px;line-height:1}.pen b{color:#E4CB97;font-size:52px}
.cal{width:430px;background:#fff;border:2px solid #E4DDCE;border-radius:18px;overflow:hidden;box-shadow:0 22px 46px rgba(10,19,34,.17);padding-bottom:22px}.cal>b{display:block;background:#0A1322;color:#fff;text-align:center;font-size:32px;letter-spacing:5px;padding:16px}.cal div{display:grid;grid-template-columns:repeat(7,1fr);gap:7px 0;padding:18px 16px}.cal i{font-style:normal;font-size:27px;font-weight:600;width:50px;height:50px;display:grid;place-items:center;border-radius:50%;margin:auto}.cal .hj{background:#1F8A54;color:#fff}.cal .ve{background:#C2273A;color:#fff}.cal p{font-size:28px;padding:3px 28px;font-weight:600}.cal p i{display:inline-block;width:22px;height:22px;margin:0 8px 0 0;vertical-align:-2px}
.pil{position:relative;width:392px;height:500px}.pil .doc{position:absolute;inset:0}
.capa{position:absolute;left:0;right:0;top:118px;height:560px;display:flex;justify-content:center;align-items:center}.dois{top:760px}h1{font-family:C,"Noto Color Emoji";font-weight:600;font-size:226px;line-height:.86;letter-spacing:-7px}h1 span{font-family:"Noto Color Emoji";font-size:158px;letter-spacing:0;vertical-align:6px}
.vs{position:absolute;left:104px;top:670px;background:#0A1322;color:#FBF9F5;font-weight:800;font-size:58px;padding:16px 34px;border-radius:12px}
.meio{position:absolute;left:84px;right:84px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:56px;font-size:80px;line-height:1.2;letter-spacing:-1.5px}.meio em{font-style:normal;color:#C2273A;font-weight:800}.conta{display:flex;gap:26px;align-items:center;letter-spacing:0;font-size:40px;line-height:1.25}.av{width:126px;height:126px;border-radius:50%;background:#0A1322;color:#C9B183;font-family:C;font-size:94px;display:grid;place-items:center;padding-bottom:8px}
h3{font-size:86px;line-height:1.1;letter-spacing:-2px;font-weight:800}.f em{color:#C2273A}.f{font-size:50px;gap:60px;letter-spacing:-.8px}.cta{background:#0A1322;color:#FBF9F5;border-radius:22px;padding:44px 48px}.cta b{color:#E4CB97}
.pe{position:absolute;bottom:54px;left:0;right:0;text-align:center;font-size:25px;color:#4A5570}'''
h='<!doctype html><html lang="pt-BR"><meta charset="utf-8"><style>'+css+'</style><body>'
for i,c in enumerate(S):h+=f'<div class="s">{"" if i in(4,7) else risco(i)}{c}<div class="pe">@clausa.app | o que olhar antes de assinar</div></div>'
open('carrossel.html','w').write(h)
