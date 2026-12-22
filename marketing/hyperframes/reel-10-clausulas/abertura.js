// Abertura v2 (14 tempos de 105 bpm): letras montadas em linhas de construção, pontinho que vira lupa, câmera entra na lente, palavras trocando.
const CL='#F3F0E9';
const guias=(t,c,x0,x1,y0,y1)=>{let r='';[[x0,1],[x1,1],[y0,0],[y1,0]].forEach(([v,vert],i)=>{const p=an(t,.02+i*.05,.5);r+=vert?P(`M${v} ${960-960*p}V${960+960*p}`,c,2,'stroke-dasharray="10 12"'):P(`M${540-540*p} ${v}H${540+540*p}`,c,2,'stroke-dasharray="10 12"')});return r};
const bola=(f,t,r,c=OU)=>{let s='';for(let i=5;i>=0;i--){const[x,y]=f(t-i*.012);s+=C(x,y,typeof r=='function'?r(t):r,c,`opacity="${i?.15:1}"`)}return s};
// palavra montada letra por letra, cada uma com um rastro dourado
function monta(s,x,y,z,t,cor,passo=.07,sai=0){let r='',X=x;[...s].forEach((ch,j)=>{const p=out((t-j*passo)/.34);if(p>0){const o={y:(1-p)*z*.35-sai*80,o:cl(p*1.5)*(1-sai),by:(1-p)*18+sai*20};if(p<1)r+=g(T(ch,X+7*(1-p)+3,y,z,OU,{ff:'CG',w:700}),{...o,o:.6*(1-p)});r+=g(T(ch,X,y,z,cor,{ff:'CG',w:700}),o)}X=x+larg(s.slice(0,j+1),z,'CG',700)});return r}
const LG=['CLÁUSULA 4. Prazo de 12 meses, renovação automática.','4.1. O valor sofrerá reajuste anual pelo índice.','CLÁUSULA 5. O atraso gera juros, multa e correção.','5.1. O fiador responde pela dívida até a entrega.','CLÁUSULA 6. A saída antecipada gera multa sobre o saldo.','6.1. O aviso prévio será dado por escrito.','CLÁUSULA 7. O contratante atuará com exclusividade.','7.1. Os dados pessoais poderão ser compartilhados.','CLÁUSULA 8. O contratante renuncia ao direito a reparo.','CLÁUSULA 9. Fica eleito o foro de outra comarca.'];
function lupa(t,X,Y,S,rot,dentro){const R0=392,id='lp';
  defs+=`<linearGradient id="aro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5A6A88"/><stop offset=".22" stop-color="#1A2438"/><stop offset=".5" stop-color="#0B111D"/><stop offset=".78" stop-color="#27344D"/><stop offset="1" stop-color="#070B13"/></linearGradient>
  <linearGradient id="our" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF1CF"/><stop offset=".3" stop-color="#C9B183"/><stop offset=".55" stop-color="#7A5F30"/><stop offset=".8" stop-color="#E3CB98"/><stop offset="1" stop-color="#8C6F3E"/></linearGradient>
  <linearGradient id="cabo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05080F"/><stop offset=".28" stop-color="#4A5A78"/><stop offset=".42" stop-color="#1B263B"/><stop offset="1" stop-color="#04070D"/></linearGradient>
  <radialGradient id="vid" cx=".5" cy=".5" r=".5"><stop offset=".72" stop-color="#0A1322" stop-opacity="0"/><stop offset=".93" stop-color="#0A1322" stop-opacity=".28"/><stop offset="1" stop-color="#0A1322" stop-opacity=".62"/></radialGradient>
  <linearGradient id="bri" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <path id="vl" d="M0 432A432 432 0 1 1 .1 432"/>`;
  const c=`<g transform="rotate(${47+rot})">`+R(470,-46,150,92,10,'url(#our)')+R(600,-62,760,124,60,'url(#cabo)')+R(640,-40,640,9,5,'#8FA0C0','opacity=".35"')+'</g>'
  +C(0,18,484,'#000',`opacity=".5" ${blur(26,26)}`)+C(0,0,478,'url(#aro)')+C(0,0,470,'none','stroke="#7C8CAB" stroke-opacity=".5" stroke-width="2"')
  +`<g transform="rotate(${rot*4+t*9})"><text font-family="In" font-weight="600" font-size="25" letter-spacing="8" fill="${OU}" opacity=".85"><textPath href="#vl">CLAUSA · LEIA ANTES DE ASSINAR · CLAUSA · LEIA ANTES DE ASSINAR ·</textPath></text></g>`
  +C(0,0,R0+13,'url(#our)')+C(0,0,R0+3,'#05080F')+`<g ${clip(C(0,0,R0,'#000'))}>${R(-R0,-R0,R0*2,R0*2,0,PAP)}${dentro}</g>`+C(0,0,R0,'url(#vid)')
  +`<path d="M-318 -118A340 340 0 0 1 -96 -326L-66 -262A270 270 0 0 0 -248 -98z" fill="url(#bri)" opacity=".75"/>`+`<path d="M300 170A345 345 0 0 1 176 297L150 262A300 300 0 0 0 262 148z" fill="#fff" opacity=".22"/>`;
  return g(c,{x:X,y:Y,s:S})}
function abertura(t){idf=0;defs='<linearGradient id="bg" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#0A1322"/><stop offset="1" stop-color="#13213A"/></linearGradient>';
  document.getElementById('fone').style.display='none';const t1=b5*3,t2=b5*6,t3=b5*10,t4=b5*14;let r='';
  if(t<t1){ // 1. "Você assinou." no escuro; o acento chega voando e vira o dia
    const cl0=t>.62,cor=cl0?NV:IV,z=250,w=larg('Voce',z,'CG',700),x=540-w/2,l=t+.16,sai=io((t-t1+.2)/.2);
    r=R(0,0,1080,1920,0,cl0?CL:'url(#bg)')+guias(t+.3,cl0?'#D3CCBC':'#2C3D5C',x-6,x+w+6,712,882);
    const pa=an(t,.34,.3,io),ex=x+larg('Voc',z,'CG',700);
    r+=pa<1?monta('Voce',x,880,z,l,cor,.07):g(T('Você',x,880,z,cor,{ff:'CG',w:700}),{y:-sai*80,o:1-sai,by:sai*20});
    if(pa>0&&pa<1){const[ax,ay]=pulo(980,420,ex+26,770,pa,90);r+=g(P('M0 26L24 0L48 26',OU,13),{x:ax,y:ay,r:(1-pa)*160,ox:24,oy:13})}
    const z2=170,w2=larg('assinou',z2,'CG',700),x2=540-(w2+34)/2;if(t>.6)r+=monta('assinou',x2,1080,z2,t-.62,cor,.035,sai);
    if(t>.98)r+=g(bola(q=>[x2+w2+22,q<1.18?mix(-60,1066,cl((q-.98)/.2)**2):1066-Math.sin(cl((q-1.18)/.22)*Math.PI)*46],t,17,cl0?OE:OU),{o:1-sai});
    r+=risco(2,x2-10,1105,w2+20,20,t-.92,OE,6,.45)
  }else if(t<t2){ // 2. "Mas leu tudo?"; o "o" vira o pontinho
    const l=t-t1,z=230,s1=io((l-1.02)/.25);r=R(0,0,1080,1920,0,CL);
    const wl=larg('Mas leu',170,'CG',700);r+=monta('Mas leu',540-wl/2,800,170,l,NV,.03,s1);
    const w=larg('tudo?',z,'CG',700),x=540-w/2,xo=x+larg('tud',z,'CG',700),wo=larg('o',z,'CG',700),cx=xo+wo/2,cy=1000-52;
    r+=g(monta('tud',x,1000,z,l-.2,NV,.05),{x:-s1*160,o:1-s1,bx:s1*24});r+=g(monta('?',xo+wo,1000,z,l-.42,OE,.05),{x:s1*160,o:1-s1,bx:s1*24});
    const en=an(l,.85,.2,back);r+=g(monta('o',xo,1000,z,l-.35,NV,.05),{o:1-cl(en*1.4-.4)});
    if(l<1.05)r+=risco(0,x-50,825,w+90,225,l-.42,OE,5,.4);
    if(en>0){const v=q=>{const a=cl((q-1.12)/.6);return a<=0?[cx,cy]:[mix(cx,540,a),cy-Math.sin(a*Math.PI*.98)*560+(900-cy)*a]},gr=out((l-1.5)/.24);
      r+=PDR('M80 1500C360 1380 700 900 1010 330',NV,3,an(l,1.12,.32,io),an(l,1.34,.34,io));
      r+=g(bola(v,l,q=>50*en+0*q,OE),{});if(gr>0)r+=C(...v(l),mix(50,1500,gr*gr),NV)}
  }else if(t<t3){ // 3. a lupa lê o contrato, e a câmera entra nela
    const l=t-t2,D3=t3-t2,en=back(l/.55),zo=cl((l-(D3-.55))/.55)**2.6,mx=mix(-150,150,io((l-.35)/1.25)),my=mix(120,-160,io((l-.35)/1.25));
    const X=540+mx*(1-zo)*.9,Y=890+my*(1-zo)*.9,ab=io((l-1.18)/.42);r=R(0,0,1080,1920,0,'url(#bg)');
    LG.forEach((s,i)=>{for(const dy of[0,1000])r+=T(s,-40,130+i*100+dy,42,'#33476B',{ff:'SS',e:`opacity="${.75*an(l,.1,.4)}"`})});
    const M=2.15;let d='';LG.forEach((s,i)=>{for(const dy of[0,1000]){const y=(130+i*100+dy-Y)*M,x=(-40-X)*M;if(Math.abs(y)<520){const ch=['renovação automática','reajuste','juros','fiador','multa','aviso prévio','exclusividade','dados pessoais','renuncia','foro'][i],a=s.indexOf(ch);
      d+=R(x+larg(s.slice(0,a).replace(/ $/,'\u00a0'),42*M,'SS')-8,y-36*M,larg(ch,42*M,'SS')+16,48*M,10,'#E9C98B')+T(s.replace(/ /g,'\u00a0'),x,y,42*M,NV,{ff:'SS'})}}});
    d=g(d,{o:1-ab,bx:ab*14,by:ab*14})+`<g ${clip(C(0,0,560*ab,'#000'))}>${R(-400,-400,800,800,0,CL)}${g(T('10',0,40,330,OE,{ff:'CG',w:700,a:'middle'})+T('coisas que você',0,132,74,NV,{ff:'CG',w:700,a:'middle'})+T('assina sem ver',0,208,74,NV,{ff:'CG',w:600,it:1,a:'middle'}),{o:an(l,1.32,.25)*(1-cl(zo*4-2.6)),s:mix(.8,1,an(l,1.3,.5,back))})}</g>`;
    r+=lupa(l,X,Y,mix(.08,1,en)+zo*6,Math.sin(l*1.6)*5-(1-en)*40,d);if(zo>.55)r+=R(0,0,1080,1920,0,CL,`opacity="${cl((zo-.55)/.3)}"`)
    for(let i=0;i<3;i++)r+=PDR(`M${X-560+i*20} ${Y+80*i}A560 ${520+i*20} 0 0 1 ${X+480} ${Y-300+i*60}`,OU,2.5,an(l,.12+i*.12,.35,io),an(l,.32+i*.12,.35,io));
  }else{ // 4. palavras trocando, cada uma com um risco à mão
    const l=t-t3,k=cl(Math.floor(l/b5),0,3),q=l-k*b5,W=['multa','fiança','juros','e nem vê.'],s=io((l-(t4-t3)+.14)/.14);r=R(0,0,1080,1920,0,CL);
    const e=out(l/.4),wv=larg('Você assina',132,'CG',700);r+=g(T('Você assina',540,840,132,NV,{ff:'CG',w:600,a:'middle'}),{s:mix(1.18,1,e),ox:540,oy:900,o:e*(1-s),by:s*20,y:-s*90});
    const tr=(i,y,o,b)=>g(T(W[i],540,1060,i==3?210:236,i==3?OE:NV,{ff:'CG',w:i==3?600:700,it:i==3,a:'middle'}),{y,o,by:b});
    if(k&&q<.16)r+=tr(k-1,-q/.16*70,1-q/.16,q*110);const p=out(q/.26);r+=tr(k,(1-p)*90,p*(1-s),(1-p)*22+s*20);
    const w=larg(W[k],236,'CG',700);if(k<3)r+=[()=>risco(0,540-w/2-50,868,w+100,250,q-.12,OE,6,.32),()=>risco(1,540-w/2-24,880,w+48,235,q-.12,OE,6,.32),()=>risco(3,540-w/2-6,1080,w+12,22,q-.12,OE,8,.32)][k]();else r+=risco(3,290,1085,500,24,q-.14,NV,6,.9);
    r+=[0,1,2,3].map(i=>C(486+i*36,1290,i<=k?8:5,i<=k?OE:'#CFC7B6')).join('')}
  document.getElementById('s').innerHTML=`<defs>${defs}</defs>`+r;document.getElementById('s2').innerHTML=''}
const PDR=(d,c,w,a,b)=>a<=b?'':P(d,c,w,`pathLength="1" stroke-dasharray="${a-b} 3" stroke-dashoffset="${-b}"`);
