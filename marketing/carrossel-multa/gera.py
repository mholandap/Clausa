# Carrossel "A multa do seu contrato pode ser ilegal" no visual do Reel "Vai assinar?"
CSS='''@font-face{font-family:ID;font-weight:700;src:local("Inter Display Bold"),url(file:///usr/share/fonts/opentype/inter/InterDisplay-Bold.otf)}
@font-face{font-family:ID;font-weight:600;src:url(file:///usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf)}
@font-face{font-family:ID;font-weight:500;src:url(file:///usr/share/fonts/opentype/inter/InterDisplay-Medium.otf)}
*{margin:0;padding:0;box-sizing:border-box}body{font-family:ID,sans-serif;font-weight:500;background:#222}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;color:#101c34;background:radial-gradient(560px 520px at 72% 24%,#f7e6c6,transparent 75%),linear-gradient(#f7f3ea,#eae5da)}
.s.e{color:#fff8ea;background:radial-gradient(620px 560px at 60% 26%,#1d2b46,transparent 76%),linear-gradient(#0b1423,#080f1b)}
.s.m{color:#fff9ed;background:radial-gradient(760px 760px at 50% 34%,#8a6a4c,transparent 80%),linear-gradient(#4a3729,#241a13)}
.o{position:absolute;filter:drop-shadow(8px 34px 30px rgba(14,16,28,.36))}
.n{position:absolute;left:76px;top:74px;font-weight:700;font-size:38px;opacity:.5}
.b{position:absolute;left:76px;right:76px;bottom:128px}
h2{font-weight:700;font-size:96px;line-height:1.0;letter-spacing:-.028em;text-wrap:balance}
.c{margin:38px 0 34px;background:#fff;border-radius:30px;padding:32px 38px;font-size:37px;line-height:1.42;color:#2a3040;box-shadow:0 18px 44px rgba(30,24,10,.13)}
.e .c{background:#17233a;color:#dfe2e8;box-shadow:0 18px 44px rgba(0,0,0,.35)}
.c i{font-style:normal;font-weight:600;background:linear-gradient(#f3cf6b,#f3cf6b) 0 60%/100% 86% no-repeat;color:#1b1b1b;padding:1px 7px;border-radius:5px;-webkit-box-decoration-break:clone}
.c small{display:block;font-size:26px;color:#6c6f78;margin-bottom:8px}.e .c small{color:#a5adbb}
.l{font-weight:600;font-size:46px;line-height:1.26;letter-spacing:-.012em;text-wrap:pretty}
.a{margin-top:22px;font-weight:600;font-size:30px;color:#8a6a1f}.e .a{color:#d9bf8b}
.f{position:absolute;left:76px;right:76px;bottom:54px;display:flex;justify-content:space-between;font-weight:600;font-size:29px;opacity:.62}
'''
def obj(n,x,y,t,g=0):return f'<img class="o" src="img/{n}.webp" style="left:{x-t/2}px;top:{y-t/2}px;width:{t}px;transform:rotate({g}deg)">'
def pag(i,h,cl,lei,art,o,esc=''):
    return f'<section class="s {esc}"><div class="n">{i}</div>{o}<div class="b"><h2>{h}</h2><div class="c"><small>Se estiver escrito assim (exemplo):</small>{cl}</div><div class="l">{lei}</div><div class="a">{art}</div></div><div class="f"><span>@clausa.app</span><span>{i+1}/7</span></div></section>'
S=['''<section class="s m"><style>.t{position:absolute;left:0;right:0;top:120px}.t p{font-weight:700;font-size:62px;letter-spacing:-.015em}.t h1{font-weight:700;font-size:372px;line-height:.86;letter-spacing:-.045em;text-align:center;background:linear-gradient(#fffaf0 25%,#b29c84 92%);-webkit-background-clip:text;color:transparent;padding-bottom:20px}
.pp{position:absolute;left:150px;top:640px;width:780px;height:900px;background:linear-gradient(#f4efe4,#d9d0bf);transform:perspective(1600px) rotateX(16deg) rotate(-5deg);padding:70px 66px;color:#2b2b30;font-size:35px;line-height:1.5;box-shadow:0 50px 90px rgba(0,0,0,.5)}.pp b{display:block;font:700 46px "Cormorant Garamond",serif;text-align:center;letter-spacing:.03em;margin-bottom:30px;color:#1b1b1f}.pp i{font-style:normal;background:#f3cf6b;padding:2px 5px}</style>
<div class="t"><p style="margin-left:96px">A sua</p><h1>Multa</h1><p style="text-align:right;margin-right:96px">pode ser ilegal</p></div>
<div class="pp"><b>CONTRATO</b><span style="font-weight:700">Cláusula 7. Multa</span><br>Em caso de desistência, o CLIENTE <i>pagará multa de 150% do valor do contrato.</i><br><br><span style="opacity:.55">Exemplo fictício</span></div>'''
+obj('moeda',850,1100,360,6)+'<div class="f" style="opacity:1;text-shadow:0 2px 14px #000;z-index:3;font-size:36px;bottom:44px;justify-content:flex-start"><span style="background:rgba(20,20,24,.9);padding:20px 34px;border-radius:16px">Confere essas 5 cláusulas →</span></div></section>',
pag(1,'A multa passou do valor da dívida?','“Pagará <i>multa de 150% do valor do contrato</i>.”','Você não precisa aceitar calado: a multa não pode ser maior que a dívida. Se for exagerada, o juiz tem que reduzir.','Código Civil, arts. 412 e 413',obj('moeda',770,270,430)),
pag(2,'Vai sair antes do fim do aluguel?','“Pagará <i>3 aluguéis de multa</i>, seja qual for o tempo restante.”','Quanto mais tempo você já cumpriu, menor fica a multa. Ela é proporcional.','Lei do Inquilinato, art. 4º',obj('chave',790,270,470)),
pag(3,'Te mandaram resolver em outra cidade?','“Fica eleito o <i>foro de Manaus/AM</i>.” E as duas partes moram em São Paulo.','A cidade precisa ter ligação com você, com a outra parte ou com o negócio. Se for abusiva, o juiz pode afastar.','CPC, art. 63, §§ 1º e 3º',obj('pino',800,265,450)),
pag(4,'Podem encerrar com você do nada?','“Pode ser rescindido <i>a qualquer tempo, por simples aviso</i>.”','Se você investiu pesado pra cumprir o contrato, o fim só vale depois de um prazo compatível com o que você gastou.','Código Civil, art. 473, parágrafo único',obj('mar',800,265,430)),
pag(5,'Falaram que não dá pra cancelar?','“Contratado por telefone. <i>Não há cancelamento após a assinatura.</i>”','É consumidor e contratou por telefone, em casa ou pela internet? Você tem 7 dias pra desistir.','Código de Defesa do Consumidor, art. 49',obj('cadeado',800,275,450),'e'),
'<section class="s"><div style="position:absolute;left:76px;right:76px;top:100px"><h2 style="font-size:112px">Vai assinar um contrato?</h2><div class="l" style="margin-top:30px;width:620px">Passa ele no Clausa antes. Ele aponta essas 5 cláusulas e mostra a lei de cada uma.</div></div>'+obj('lupa',890,385,360,8)
+'<img src="img/app.png" style="position:absolute;left:76px;top:546px;width:928px;border-radius:24px;box-shadow:0 30px 60px rgba(20,20,30,.32)"><div class="b" style="bottom:132px;text-align:center"><div style="background:#101c34;color:#fff8ea;font-weight:700;font-size:46px;padding:32px;border-radius:26px">Testa com um contrato seu</div><div class="a" style="font-size:34px;margin-top:22px">Grátis até 31/01 · link na bio</div></div><div class="f" style="font-size:23px;font-weight:500"><span>Exemplos fictícios. Conteúdo informativo, não é aconselhamento jurídico.</span><span>7/7</span></div></section>']
open('carrossel.html','w').write('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Carrossel: a multa do seu contrato pode ser ilegal</title><style>'+CSS+'</style>'+''.join(S)+'</html>')
