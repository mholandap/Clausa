// Reel "10 cláusulas": cada quadro é uma função pura do tempo. seek(t) desenha tudo.
const BT=60/84,T0=BT*6,D=BT*4,N=10,TF=T0+D*N,DUR=TF+BT*8;
const V2=!!window.V2,b5=60/105,AB=V2?T0-b5*4:0;   // V2: abertura nova (abertura.js) entra antes de AB
const VI=V2?T0-1.62:.45,VD=V2?1.0:1.7;                // quando a linha dourada lê a folha
const NV='#0A1322',NV2='#16253D',IV='#EEE9DF',OU='#C9B183',OE='#8C6F3E',VM='#C2483F',CZ='#9AA3B2',LN='#22314A',PAP='#F1ECE2',LP='#D9D1C1',CP='#6F6A60';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,p)=>a+(b-a)*p;
const out=x=>1-Math.pow(1-cl(x),4),io=x=>{x=cl(x);return x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2},back=x=>{x=cl(x);const c=1.5;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
const an=(l,a,d,f=out)=>f((l-a)/d);
const rnd=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
let idf=0,defs='';
const blur=(x,y)=>{if(x<.4&&y<.4)return'';const i='b'+idf++;defs+=`<filter id="${i}" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="${x.toFixed(2)} ${y.toFixed(2)}"/></filter>`;return`filter="url(#${i})"`};
const clip=inner=>{const i='c'+idf++;defs+=`<clipPath id="${i}">${inner}</clipPath>`;return`clip-path="url(#${i})"`};
const g=(c,{x=0,y=0,s=1,r=0,o=1,ox=0,oy=0,bx=0,by=0}={})=>o<=.003?'':`<g transform="translate(${x+ox} ${y+oy}) rotate(${r}) scale(${s}) translate(${-ox} ${-oy})" opacity="${o}"><g ${blur(bx,by)}>${c}</g></g>`;
const R=(x,y,w,h,r,f,e='')=>`<rect x="${x}" y="${y}" width="${Math.max(0,w)}" height="${Math.max(0,h)}" rx="${r}" fill="${f}" ${e}/>`;
const C=(x,y,r,f,e='')=>`<circle cx="${x}" cy="${y}" r="${Math.max(0,r)}" fill="${f}" ${e}/>`;
const P=(d,c,w,e='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
const PD=(d,c,w,p,e='')=>p<=0?'':P(d,c,w,`pathLength="1" stroke-dasharray="${cl(p)} 2" ${e}`);
const T=(s,x,y,z,f,{ff='In',w=400,a='start',it=0,ls=0,e=''}={})=>`<text x="${x}" y="${y}" font-family="${ff}" font-size="${z}" font-weight="${w}" fill="${f}" text-anchor="${a}" ${it?'font-style="italic"':''} letter-spacing="${ls}" ${e}>${s}</text>`;
const cv=document.createElement('canvas').getContext('2d');
const larg=(s,z,ff,w=400,it=0)=>{cv.font=`${it?'italic ':''}${w} ${z}px ${ff}`;return cv.measureText(s).width};
const ok=(x,y,r,p,c1=OU,c2=NV)=>C(x,y,r*back(p),c1)+PD(`M${x-r*.42} ${y+r*.02}L${x-r*.1} ${y+r*.34}L${x+r*.45} ${y-r*.32}`,c2,r*.2,(p-.35)/.65);
const chip=(s,x,y,o={})=>{const z=o.z||30,w=larg(s,z,'In',600)+52,h=z*1.9;return R(x-(o.c?w/2:0),y-h/2,w,h,h/2,o.f||NV,o.st?`stroke="${o.st}" stroke-width="2.5"`:'')+T(s,x+(o.c?0:w/2),y+z*.36,z,o.t||IV,{w:600,a:'middle'})};

// ---------- as dez cenas, dentro do cartão de 960 x 640 ----------
const ANEL=(p,c=VM,rot=0)=>C(270,330,170,'none',`stroke="${LP}" stroke-width="26"`)+`<g transform="rotate(${-90+rot} 270 330)">${PD('M440 330A170 170 0 1 1 439.99 329',c,26,p)}</g>`;
const grifo=(s,x,y,z,p,c='#E9C98B',ff='SS')=>{const w=larg(s,z,ff);return R(x-8,y-z*.86,(w+16)*io(p),z*1.18,6,c)+T(s,x,y,z,NV,{ff})};
const cenas=[
{n:'multa',t:['Multa'],s:'quanto custa sair antes do fim',d(l){const p=an(l,.25,1.3,io);
  return ANEL(.30*p)+T(Math.round(30*p)+'%',270,362,104,VM,{ff:'CG',w:700,a:'middle'})+T('do valor que falta',520,250,40,NV,{ff:'SS',e:`opacity="${an(l,.5,.4)}"`})+g(grifo('pagar até o fim',520,310,40,(l-.95)/.6),{o:an(l,.62,.4)})
  +g(R(520,372,360,44,22,LP)+R(520,372,360*.3*an(l,1.1,.9,io),44,22,VM)+T('exemplo de cláusula',520,470,30,CP),{o:an(l,.9,.4)})}},
{n:'renovação automática',t:['Renovação','automática'],s:'se ninguém avisa, ele continua',d(l){const q=an(l,0,.55,io),v=l*70+an(l,.2,2.4,io)*300;
  let r=ANEL(mix(.3,.86,q),q>.5?OE:VM,v)+g(P('M0 -26L26 0L0 26',OE,20),{x:270+170*Math.cos((v-90+310)*Math.PI/180),y:330+170*Math.sin((v-90+310)*Math.PI/180),r:v+310,o:q});
  r+=T('mais',270,318,34,CP,{a:'middle'})+T('12 meses',270,370,56,NV,{ff:'CG',w:700,a:'middle'});
  ['1º ano','2º ano','3º ano'].forEach((a,i)=>{const p=an(l,.35+i*.5,.5,back);r+=g(R(520,150+i*124,370,100,24,i?'#FBF8F1':NV,i?`stroke="${LP}" stroke-width="2.5"`:'')+T(a,552,213+i*124,38,i?NV:IV,{ff:'CG',w:700})+T(i?'renovou sozinho':'você assinou',866,211+i*124,25,i?OE:OU,{a:'end',w:600}),{x:(1-p)*90,o:cl(p)})});return r}},
{n:'reajuste',t:['Reajuste'],s:'qual índice corrige o seu preço',d(l){let r=P('M70 500H890',LP,4),pts=[];
  for(let i=0;i<5;i++){const h=(150+i*62)*an(l,.25+i*.16,.7,back);r+=R(90+i*108,500-h,80,h,14,i==4?OE:'#D8C7A4')+T(`ano ${i+1}`,130+i*108,542,25,CP,{a:'middle'});pts.push([130+i*108,500-(150+i*62)-34])}
  r+=PD('M'+pts.map(p=>p.join(' ')).join('L'),VM,8,an(l,.7,1.1,io));
  ['IPCA','IGP-M','outro?'].forEach((a,i)=>{const f=Math.floor(l/.42)%3==i;r+=g(chip(a,772,180+i*92,{c:1,z:34,f:f?NV:'#FBF8F1',t:f?OU:CP,st:f?NV:LP}),{o:an(l,.45+i*.1,.35),x:(1-an(l,.45+i*.1,.5))*60})});return r}},
{n:'juros por atraso',t:['Juros','por atraso'],s:'multa, juros e correção se somam',d(l){const gl=l>.75&&l<1.12,j=gl?Math.floor(l*30):0,tot=an(l,1.15,1.2,io);
  let b=R(70,90,820,150,24,'#FBF8F1',`stroke="${LP}" stroke-width="2.5"`)+T('boleto',105,150,30,CP)+T(l<.93?'vence hoje':'1 dia de atraso',105,206,50,l<.93?NV:VM,{ff:'CG',w:700});
  for(let i=0;i<34;i++)b+=R(560+i*8.6,125,2+rnd(i)*4,80,0,NV);
  let r=b;if(gl){r='';for(let i=0;i<6;i++){const dx=(rnd(j+i*7)-.5)*70;r+=`<g ${clip(R(0,90+i*25,960,25,0,'#000'))}><g transform="translate(${dx} 0)" >${b.replaceAll('#FBF8F1',i%2?'#F3D9D3':'#FBF8F1')}</g></g>`}}
  ['multa','juros','correção'].forEach((a,i)=>{const p=an(l,1.15+i*.28,.4,back);r+=g(T('+',80,336+i*66,46,VM,{w:600})+T(a,126,334+i*66,42,NV,{ff:'SS'})+P(`M${150+larg(a,42,'SS')} ${322+i*66}H650`,LP,4,'stroke-dasharray="1 14"'),{o:cl(p),y:(1-p)*30})});
  r+=R(700,280,190,220,24,LP)+R(700,500-220*mix(.25,1,tot),190,220*mix(.25,1,tot),24,VM)+T('a conta',795,548,30,CP,{a:'middle'});return r}},
{n:'fiança',t:['Fiança'],s:'quem paga quando o outro não paga',d(l){const p=an(l,.85,.8,io),x=mix(250,710,p),y=250-Math.sin(p*Math.PI)*62,nao=an(l,.55,.3);
  const pes=(x,c,o)=>g(C(x,300,62,c)+`<path d="M${x-112} 470a112 96 0 0 1 224 0z" fill="${c}"/>`,{o});
  return P('M330 420H630',LP,5,'stroke-dasharray="2 18"')+pes(250,NV,mix(1,.28,nao))+pes(710,p>.9?VM:OE,1)+T('quem deve',250,535,34,CP,{a:'middle'})+T('quem assinou de fiador',710,535,34,p>.9?VM:CP,{a:'middle',w:p>.9?600:400})
  +g(R(-88,-52,176,104,16,'#fff',`stroke="${NV}" stroke-width="4"`)+T('a dívida',0,13,36,NV,{ff:'CG',w:700,a:'middle'}),{x,y:y-60,r:Math.sin(p*Math.PI)*14+Math.sin(l*3)*2,s:mix(1,1.12,p)})}},
{n:'exclusividade',t:['Exclusividade'],s:'quando você fica preso a um só',d(l){let r='',c=[480,330];
  for(let i=0;i<6;i++){const a=-Math.PI/2+i*Math.PI/3+Math.sin(l*.9)*.05,x=c[0]+Math.cos(a)*330*1.0,y=c[1]+Math.sin(a)*205,e=an(l,.08+i*.05,.4,back),k=i==1?0:an(l,.8+((i+5)%6)*.17,.35);
    r+=PD(`M${c[0]} ${c[1]}L${mix(x,c[0],k*.72)} ${mix(y,c[1],k*.72)}`,i==1?OE:LP,i==1?9:6,e)+g(C(x,y,48,i==1?OE:'#FBF8F1',i==1?'':`stroke="${k>.5?LP:NV}" stroke-width="4"`)+(i==1?ok(x,y,30,an(l,1.7,.5,x=>x),IV,OE):k>0?PD(`M${x-17} ${y-17}L${x+17} ${y+17}M${x+17} ${y-17}L${x-17} ${y+17}`,VM,8,k):''),{s:cl(e,.01,1.2),ox:x,oy:y,o:i==1?1:mix(1,.6,k)})}
  return r+C(c[0],c[1],84,NV)+T('você',480,346,46,IV,{ff:'CG',w:700,a:'middle'})}},
{n:'aviso prévio',t:['Aviso prévio'],s:'com quantos dias você precisa avisar',d(l){const f=an(l,.3,1.7,io)*30;let r='';
  for(let i=0;i<30;i++){const x=96+(i%10)*85,y=150+Math.floor(i/10)*92,e=an(l,i*.012,.35,back),on=cl(f-i);r+=C(x,y,31*e,'#FBF8F1',`stroke="${LP}" stroke-width="3"`)+C(x,y,31*on,i==29?VM:NV)+T(i+1,x,y+9,24,on>.5?IV:CP,{a:'middle',w:500,e:`opacity="${cl(e)}"`})}
  return r+T(Math.round(f)+' dias antes',70,500,84,NV,{ff:'CG',w:700})+g(T('perdeu o prazo? ele pode continuar',72,552,31,CP),{o:an(l,1.5,.4)})}},
{n:'seus dados',t:['Seus dados'],s:'o que fazem com as suas informações',d(l){let r='';
  [['nome','Maria de Exemplo'],['CPF','000.000.000-00'],['endereço','Rua Fictícia, 10']].forEach(([a,b],i)=>{const y=70+i*128,p=an(l,.9+i*.2,.45,io),e=an(l,.1+i*.1,.45);
    r+=g(R(70,y,530,104,20,'#FBF8F1',`stroke="${LP}" stroke-width="2.5"`)+T(a,100,y+38,24,CP)+`<g ${clip(R(100+470*p,y+40,470,60,0,'#000'))}>${T(b,100,y+81,36,NV,{ff:'SS'})}</g><g ${clip(R(90,y+40,480*p,60,0,'#000'))}>${Array.from({length:12},(_,k)=>C(110+k*30,y+69,9,NV)).join('')}</g>`+(p>0&&p<1?R(97+470*p,y+42,5,50,2,OE):''),{x:(1-e)*-60,o:e})});
  r+=['quem usa?','para quê?','até quando?'].map((a,i)=>{const p=an(l,1.05+i*.2,.45,back);return PD(`M610 ${122+i*128}H668`,OE,5,an(l,.95+i*.2,.3))+g(T(a,690,133+i*128,38,VM,{ff:'CG',w:700}),{o:cl(p),x:(1-p)*30})}).join('');
  return r+g(ok(100,517,26,an(l,1.7,.5,x=>x),OE,IV)+T('a LGPD exige que isso esteja claro',142,529,33,NV,{w:500}),{o:an(l,1.65,.4)})}},
{n:'foro',t:['Foro'],s:'em que cidade a briga vai parar',d(l){let r=`<g ${clip(R(0,0,960,640,36,'#000'))}><g transform="rotate(${-7+l*.8} 480 320)">`;
  for(let i=-2;i<14;i++)r+=P(`M${i*92} -200V900`,'#E3DBCB',i%4==0?14:5)+P(`M-200 ${i*78}H1200`,'#E3DBCB',i%3==0?14:5);
  r+=P('M-100 520C200 430 330 600 560 470S900 380 1100 300','#CFDAE0',40)+'</g></g>';
  const pin=(x,y,c,e,s)=>g(`<path d="M0 0C-46 -62 -56 -84 -56 -112a56 56 0 0 1 112 0C56 -84 46 -62 0 0z" fill="${c}"/>`+C(0,-112,21,PAP),{x,y:y-(1-e)*170,o:cl(e*2)})+g(chip(s,x,y+46,{c:1,z:30,f:c}),{o:cl(e*2-1)});
  return r+PD('M200 430C330 170 600 120 760 270',NV,7,an(l,.75,1,io))+pin(200,430,NV,an(l,.15,.5,back),'você')+pin(760,270,VM,an(l,1.35,.5,back),'o processo')}},
{n:'renúncia de direitos',t:['Renúncia','de direitos'],s:'do que você abre mão ao assinar',d(l){const p=an(l,.5,.7,io),z=42;let r=T('O contratante, desde já,',80,150,z,NV,{ff:'SS'});
  const a='renuncia',b=' ao direito de',w=larg(a,z,'SS');
  r+=g(R(66,176,(w+28)*p,62,12,'#E6BE72'),{bx:14+5*Math.sin(l*5),by:14+5*Math.sin(l*5),o:.9*p})+R(72,182,(w+16)*p,54,8,'#E9C98B')+T(a,80,222,z,NV,{ff:'SS'})+T(b,80+w+10,222,z,NV,{ff:'SS'})+T('reclamar de qualquer defeito.',80,294,z,NV,{ff:'SS'});
  r+=PD(`M80 281H${80+larg('reclamar de qualquer defeito.',z,'SS')}`,VM,6,an(l,1.15,.5,io));
  return r+P('M80 500H880',LP,4)+PD('M130 480C170 380 210 370 200 450S250 500 280 440 330 400 330 460 400 480 430 430 500 400 500 462 590 470 640 420 700 470 780 440',NV,7,an(l,1.45,1.1,io))+T('assinatura',80,545,30,CP)}},
];
// passagens entre as cenas: nenhuma se repete
const cena=(k,l)=>g(cenas[k].d(l));
function passa(k,l){const q=io(l/.5),B=k?cena(k-1,D+l):'',A=cena(k,l),v=Math.sin(cl(l/.5)*Math.PI);if(l>=.5||!k)return A;
  const cp=(x,inner)=>`<g ${clip(inner)}>${x}</g>`,fundo=R(0,0,960,640,36,PAP);
  switch(k){
    case 1:return A;                                                                            // match cut: o anel é o mesmo
    case 2:{const x=mix(-240,1220,q);return B+cp(fundo+A,`<path d="M-300 0H${x+180}L${x} 640H-300z"/>`)+P(`M${x+180} 0L${x} 640`,OU,12)}  // wipe
    case 3:return g(B,{x:-1100*q,bx:46*v})+g(A,{x:1100*(1-q),bx:46*v});                           // chicote com motion blur
    case 4:return g(B,{y:-700*q,by:40*v})+g(A,{y:700*(1-q),by:40*v});                             // subida
    case 5:return B+cp(fundo+A,C(710,300,mix(0,900,q)));                                          // track matte: abre de dentro do fiador
    case 6:return g(B,{s:1+q*5,ox:480,oy:330,o:1-q,bx:10*v,by:10*v})+g(A,{s:mix(.6,1,q),ox:480,oy:330,o:q});      // atravessa o "você"
    case 7:{let s='';for(let i=0;i<8;i++)s+=R(i*120,0,121*io((l-i*.025)/.33),640,0,'#000');return B+cp(fundo+A,s)}    // persianas
    case 8:return g(B,{o:1-cl(q*2)})+g(A,{s:mix(6,1,out(l/.62)),ox:200,oy:430,o:cl(q*3),bx:8*v,by:8*v});                // pull back
    case 9:return fundo+A+cp(g(fundo+B,{y:-660*q}),R(0,-700,960,1020,0,'#000'))+cp(g(fundo+B,{y:660*q}),R(0,320,960,1100,0,'#000')); // abre ao meio
  }return A}
function titulo(k,l){const c=cenas[k],n=c.t.length;let r='',y0=n>1?704:738;const sai=io((l-(D-.2))/.2);
  r+=g(T(String(k+1).padStart(2,'0'),60,594,84,OU,{ff:'CG',w:600,it:1}),{x:(1-an(l,0,.4))*-40,o:an(l,0,.25)*(1-sai)});
  c.t.forEach((s,i)=>{const y=y0+i*96,z=112;
    if(k%3==0){let x=60;[...s].forEach((ch,j)=>{const p=out((l-.05-i*.12-j*.022)/.42);r+=g(T(ch==' '?'\u00a0':ch,x,y,z,IV,{ff:'CG',w:700}),{y:(1-p)*70-sai*60,o:p*(1-sai),by:(1-p)*16+sai*14});x=60+larg(s.slice(0,j+1),z,'CG',700)})}   // split text
    else if(k%3==1){const p=out((l-.05-i*.12)/.5);r+=`<g ${clip(R(40,y-104,1040,142,0,'#000'))}>${g(T(s,60,y,z,IV,{ff:'CG',w:700}),{y:(1-p)*146-sai*146})}</g>`}                                    // mask reveal
    else{const p=out((l-.05-i*.12)/.45);r+=g(T(s,60,y,z,IV,{ff:'CG',w:700}),{x:(1-p)*220-sai*160,o:cl(p*1.6)*(1-sai),bx:(1-p)*34+sai*24})}});                                                       // motion blur
  c.s.split(' ').reduce((x,w,j)=>{const p=out((l-.32-j*.05)/.35);r+=g(T(w,x,y0+(n-1)*96+64,40,'#C6CBD4'),{y:(1-p)*18,o:p*(1-sai),by:(1-p)*5});return x+larg(w+' ',40,'In')},62);return r}
// traço à mão: desenha e depois recolhe. tipo 0 elipse, 1 caixa, 2 sublinhado, 3 sublinhado duplo
const risco=(tp,x,y,w,h,l,c=OU,e=5,dura=1.5)=>{const a=an(l,0,.5,io),b=an(l,dura,.45,io);if(a-b<.03)return'';const j=(k,m)=>(rnd(k+tp*9+Math.round(w))-.5)*m;
  const d=tp==0?`M${x+w*.12} ${y+h*.12}C${x+w*.5} ${y-h*.16+j(1,8)} ${x+w*1.08} ${y-h*.05} ${x+w*1.03} ${y+h*.52}S${x+w*.3} ${y+h*1.16+j(2,8)} ${x-w*.03} ${y+h*.72}S${x+w*.2} ${y-h*.1} ${x+w*.7} ${y+j(3,8)}`
  :tp==1?`M${x-12} ${y+j(1,6)}L${x+w+14} ${y+j(2,8)}L${x+w+4+j(3,6)} ${y+h+10}L${x+j(4,6)} ${y+h+j(5,8)}L${x-3} ${y-14}`
  :`M${x} ${y+h}C${x+w*.3} ${y+h-10} ${x+w*.7} ${y+h-8} ${x+w} ${y+h-4}`+(tp==3?`C${x+w*.7} ${y+h+4} ${x+w*.4} ${y+h+8} ${x+w*.16} ${y+h+17}`:'');
  return P(d,c,e,`pathLength="1" stroke-dasharray="${a-b} 3" stroke-dashoffset="${-b}"`)};
const pulo=(x0,y0,x1,y1,p,alt)=>[mix(x0,x1,p),mix(y0,y1,p)-Math.sin(p*Math.PI)*alt];
const fimTit=k=>{const c=cenas[k],n=c.t.length;return[60+larg(c.t[n-1],112,'CG',700)+22,(n>1?704:738)+(n-1)*96-11]};
function ponto(t){if(!V2||t<T0-.1||t>TF+1.4)return'';const k=cl(Math.floor((t-T0)/D),0,9),l=t-T0-k*D;let pos,r=11;const f=q=>{ // posição em um instante
    const kk=cl(Math.floor((q-T0)/D),0,9),ll=q-T0-kk*D,[fx,fy]=fimTit(kk),px=60+Math.floor(kk/5)*490+12,py=266+(kk%5)*52-9;
    if(q>=TF)return pulo(1000,520,540,262-240*.62+136*.62,io((q-TF)/.7),260);
    if(ll<.3)return[fx,mix(-60,fy,cl(ll/.3)**2)];if(ll<.62){const u=(ll-.3)/.32;return[fx,fy-Math.sin(u*Math.PI)*34]}
    if(ll<D*.68)return[fx,fy];const u=io((ll-D*.68)/(D*.14));return pulo(fx,fy,px,py,u,120)};
  if(t<TF&&l>D*.83)return'';let s='';for(let i=5;i>=0;i--){const[x,y]=f(t-i*.012);s+=C(x,y,r-(i?1.2:0),OU,`opacity="${i?.16:1}"`)}return s}
function lista(t){let r='';const q=(t-T0)/D,sai=an(t,TF+.05,.45,io),k=Math.min(9,Math.floor(q));
  r+=g(T('O Clausa procura no contrato',60,212,31,CZ)+T(String(cl(k+1,1,10)).padStart(2,'0')+'/10',1020,212,31,OU,{a:'end',w:600}),{o:an(t,T0-.25,.4),y:-sai*300});
  const px=i=>60+Math.floor(i/5)*490,py=i=>266+(i%5)*52;
  if(q>-.1&&t<TF){const i=Math.max(0,k),l=t-T0-i*D,p=i?io(l/.38):1,a=i?i-1:0;r+=g(R(mix(px(a),px(i),p)-16,mix(py(a),py(i),p)-33,474,48,24,NV2,`stroke="${OU}" stroke-opacity=".55" stroke-width="2"`),{o:an(t,T0-.1,.3)})}
  cenas.forEach((c,i)=>{const f=q-i,ativo=f>=0&&f<1,feito=cl((t-T0-i*D-D*.80)/.35),e=out((t-T0+.3-i*.03)/.4);
    r+=g(C(px(i)+12,py(i)-9,12,'none',`stroke="${ativo||feito?OU:'#4A5A76'}" stroke-width="2.5"`)+(feito?ok(px(i)+12,py(i)-9,14.5,feito):'')+T(c.n,px(i)+42,py(i)+1,29,ativo?IV:feito?'#B9C0CC':'#5D6B84',{w:ativo?600:400}),{o:e*(1-sai),y:(1-e)*20-sai*300-i*0})});return r}

// folha de contrato da abertura
const LINHAS=['CLÁUSULA 4. Prazo de 12 meses, |renovação automática|.','4.1. O valor sofrerá |reajuste| anual pelo índice da cláusula 9.','CLÁUSULA 5. O atraso gera |juros|, multa e correção.','5.1. O |fiador| responde pela dívida até a entrega.','CLÁUSULA 6. A saída antecipada gera |multa| sobre o saldo.','6.1. O |aviso prévio| será dado por escrito.','CLÁUSULA 7. O contratante atuará com |exclusividade|.','7.1. Os |dados pessoais| poderão ser compartilhados.','CLÁUSULA 8. O contratante |renuncia| ao direito a reparo.','CLÁUSULA 9. Fica eleito o |foro| de outra comarca.'];
function folha(t){let r=T('CONTRATO DE EXEMPLO',480,86,30,CP,{a:'middle',w:600,ls:5});LINHAS.forEach((s,i)=>{const y=160+i*62,z=31,[a,b,c]=s.split('|'),wa=larg(a.replace(/ $/,'\u00a0'),z,'SS'),wb=larg(b,z,'SS'),p=an(t,VI+VD*(28+i*62)/690,.3,io);
  r+=T(a.replace(/ /g,'\u00a0'),50,y,z,'#5B564C',{ff:'SS'})+R(50+wa-5,y-29,(wb+10)*p,40,6,'#E9C98B')+T(b,50+wa,y,z,NV,{ff:'SS'})+T(c.replace(/ /g,'\u00a0'),50+wa+wb,y,z,'#5B564C',{ff:'SS'})});return r}
function balanca(x,y,s,p){return g(PD('M256 146V345M212 345H300M157 212V186H355V212M128 207Q160 258 192 207M320 207Q352 258 384 207',OU,15,p)+C(256,136,12*cl(p*2),OU),{x:x-256*s,y:y-240*s,s})}

var seek=function(t){idf=0;defs='<linearGradient id="bg" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#0A1322"/><stop offset="1" stop-color="#13213A"/></linearGradient><radialGradient id="luz"><stop offset="0" stop-color="#2A4068" stop-opacity=".55"/><stop offset="1" stop-color="#2A4068" stop-opacity="0"/></radialGradient>';
  let r=R(0,0,1080,1920,0,'url(#bg)')+C(540+Math.sin(t*.35)*340,1150+Math.cos(t*.28)*260,820,'url(#luz)');
  // linhas de contrato ao fundo, em três camadas (parallax)
  for(let c=0;c<3;c++)for(let i=0;i<16;i++){const v=[10,19,32][c],y=((i*150+c*47-t*v)%2400+2400)%2400-200;r+=R([-60,300,640][c]+rnd(i+c*20)*160,y,180+rnd(i*3+c)*330,6+c*2,4,'#1B2B47',`opacity="${(.35+.18*c)*(1-.85*cl((900-y)/250)*an(t,T0-.6,.5)*(1-an(t,TF,.5)))}"`)}
  const m=an(t,T0-.62,.62,io),fim=an(t,TF+.02,.6,io);
  // abertura
  if(t<T0){const s1=an(t,T0-2.0+.15,.35,io),s2=an(t,T0-.55,.35,io),e=x=>out((t+.35-x)/.5);
    let a=V2?'':g(T('10',540,560,430,OU,{ff:'CG',w:700,a:'middle'}),{s:mix(1.12,1,out(t/1.6)),ox:540,oy:420});
    if(!V2)['coisas que você assina','sem perceber.'].forEach((s,i)=>{a+=g(T(s,540,680+i*104,i?116:92,IV,{ff:'CG',w:i?600:700,it:i,a:'middle'}),{y:(1-e(i*.35))*60,o:e(i*.35),by:(1-e(i*.35))*14})});
    r+=g(a,{y:-s1*260,o:1-s1,by:s1*22});
    let b='';[['O Clausa procura',0],['uma por uma.',1]].forEach(([s,i])=>{const p=out((t-(T0-(V2?1.95:1.75))-i*.16)/.45);b+=`<g ${clip(R(0,i?590:440,1080,170,0,'#000'))}>${g(T(s,540,i?720:570,i?136:118,i?OU:IV,{ff:'CG',w:i?600:700,it:i,a:'middle'}),{y:(1-p)*170})}</g>`});
    if(t>T0-2)r+=g(b,{y:-s2*220,o:1-s2,by:s2*18})}
  // cartão: é a folha do contrato que se encolhe (pull back) e vira o palco das dez cenas
  const k=cl(Math.floor((t-T0)/D),0,9),l=t-T0-k*D,fl=Math.sin(t*1.5)*5;
  if(fim<1){const z2=V2?1-io((t-AB)/.6):0,cy=mix(960-an(t,0,1.4)*70,930,m)+fl-z2*1010,s=mix(1.10-.04*out(t/3),1,m)+z2*1.5,h=mix(900,640,m);
    let c=R(0,14,960,h,36,'#000',`opacity=".45" ${blur(30,30)}`)+R(0,0,960,h,36,PAP);
    let miolo='';if(m<1)miolo+=g(folha(t),{o:(1-cl(m*1.5))*(V2?an(t,AB+.05,.4):1),s:1-.25*m,ox:480,oy:300});
    if(t<T0&&m<.5){const y=120+an(t,VI,VD,x=>x)*690;miolo+=R(0,y,960,5,2,OE)+R(0,y-70,960,70,0,OU,'opacity=".13"')}
    if(t>=T0-.35)miolo+=t<T0?g(cenas[0].d(0),{o:an(t,T0-.35,.35)}):passa(k,Math.min(l,D+.3));
    c+=`<g ${clip(R(0,0,960,h,36,'#000'))}>${miolo}</g>`;
    r+=g(c,{x:60,y:cy+fim*1300,s,ox:480,oy:0,r:Math.sin(t*.9)*.35*(1-fim)+fim*6,by:Math.sin(fim*Math.PI)*24})}
  if(t>=T0&&t<TF){r+=titulo(k,l);if(V2){const c=cenas[k],n=c.t.length,w=larg(c.t[n-1],112,'CG',700),y=(n>1?704:738)+(n-1)*96,tp=[2,3,1,2,0,3,1,2,0,3][k];r+=tp>1?risco(tp,62,y-2,w-6,16,l-.75,OU,5,.95):n>1?risco(tp,46,y-84,w+28,104,l-.75,OU,4,.95):risco(tp,tp?40:64,y-90,w+(tp?72:42),112,l-.75,OU,4,.95)}}
  if(t>T0-.4)r+=lista(t);
  if(t>T0&&t<TF+.4)r+=g(R(60,1622,960,6,3,'#22314A')+R(60,1622,960*cl((t-T0)/(D*10)),6,3,OU)+C(60+960*cl((t-T0)/(D*10)),1625,11,OU),{o:an(t,T0,.4)*(1-fim)});
  r+=ponto(t);
  // fecho: a tela real do app
  let z='';const f=t-TF,fo=document.getElementById('fone');
  if(f>0){const p=out((f-.15)/1.0);fo.style.display='block';fo.style.transform=`translateY(${mix(2000,1010,p)-f*9}px) rotate(${(1-p)*7}deg) scale(.96)`;
    r+=balanca(540,262,.62,an(f,.25,.8,io))+g(T('Clausa',540,400,66,IV,{ff:'CG',w:700,a:'middle'}),{o:an(f,.6,.4)});
    [['Teste com um',0],['contrato seu.',1]].forEach(([s,i])=>{const q=out((f-.55-i*.14)/.5);r+=`<g ${clip(R(0,425+i*112,1080,148,0,'#000'))}>${g(T(s,540,532+i*116,126,i?OU:IV,{ff:'CG',w:i?600:700,it:i,a:'middle'}),{y:(1-q)*150})}</g>`});
    r+=g(T('Grátis até 31/01',540,738,42,IV,{a:'middle',w:500}),{o:an(f,1.15,.4),y:(1-an(f,1.15,.4))*20});
    const ck=an(f,2.5,.12)-an(f,2.62,.2),lg=f>2.6;
    r+=g(R(330,786,420,100,50,lg?OU:NV2,`stroke="${OU}" stroke-width="3"`)+T(lg?'link na bio  ✓':'link na bio',540,850,42,lg?NV:IV,{a:'middle',w:600}),{o:an(f,1.4,.35),s:back((f-1.4)/.5)*(1-.07*ck),ox:540,oy:836});
    const mp=an(f,1.8,.7,io);z+=g(`<path d="M0 0V58L14 45L24 68L35 63L25 41H44z" fill="#fff" stroke="${NV}" stroke-width="4" stroke-linejoin="round"/>`,{x:mix(1000,660,mp),y:mix(1250,846,mp),o:an(f,1.75,.2),s:1.15*(1-.12*ck)});
    z+=g(R(0,1560,1080,360,0,'url(#pe)')+T('O Clausa aponta. Quem decide é você.',540,1660,40,IV,{a:'middle',w:500}),{o:an(f,1.0,.5)});
  }else fo.style.display='none';
  const d2='<linearGradient id="pe" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1322" stop-opacity="0"/><stop offset=".22" stop-color="#0A1322" stop-opacity=".94"/><stop offset="1" stop-color="#0A1322"/></linearGradient>';
  document.getElementById('s').innerHTML=`<defs>${defs}</defs>`+r;document.getElementById('s2').innerHTML=`<defs>${d2}</defs>`+z};
if(V2){const v1=seek;window.OFF=b5*14-AB;seek=t=>t<b5*14?abertura(t):v1(t-OFF)}
window.DUR=DUR+(window.OFF||0);window.TEMPOS={T0,D,TF,BT};window.pronto=Promise.all(['700 20px CG','600 20px CG','italic 600 20px CG','400 20px In','500 20px In','600 20px In','20px SS'].map(f=>document.fonts.load(f))).then(()=>document.querySelector('img').decode());
