// boneco de palitinho desenhado a tinta. Pés em y=0, para cima é negativo, cabeça com raio 100.
const INK='#17110f',PAP='#fbf7ee';
export const EX={neutro:{ab:.9,so:.1,an:0,cu:.15},panico:{ab:1.3,so:.9,an:-.55,cu:-.5,pu:.55,den:1},choque:{ab:1.45,so:1.15,an:-.15,cu:-.2,pu:.45},bravo:{ab:.62,so:-.35,an:.95,cu:-.5,sl:.6},serio:{ab:.68,so:-.1,an:.45,cu:-.15,sl:.3},duvida:{ab:.82,so:.35,an:.05,asy:1,cu:-.25},esperto:{ab:.52,so:.15,an:.15,asy:.6,cu:.75},triste:{ab:.72,so:.35,an:-.95,cu:-.9,sl:-.5},feliz:{ab:1.05,so:.55,an:-.1,cu:1,bo2:.5},rindo:{ab:1,so:.6,an:-.1,cu:1,den:1,tp:1},aperta:{ab:1,so:-.1,an:.5,cu:-.4,den:1,tp:2},cansado:{ab:.4,so:-.05,an:-.35,cu:-.35}};
const DEF={ab:1,so:0,an:0,asy:0,cu:0,pu:1,sl:0,den:0,tp:0,bo2:0};
export const expr=(t,K)=>{let a=K[0],b=a;for(const k of K)if(t>=k[0]){b=a===k?a:b;a=k}let i=K.indexOf(a),p=K[Math.max(0,i-1)];const u=Math.min(1,(t-a[0])/.13),s=u*u*(3-2*u),A={...DEF,...EX[p[1]]},B={...DEF,...EX[a[1]]},o={};for(const k in DEF)o[k]=A[k]+(B[k]-A[k])*s;o.tp=u>.35?B.tp:A.tp;o.den=u>.35?B.den:A.den;o.k=1+.06*Math.sin(Math.PI*u)*(i>0);return o};
let sd=1;const rj=()=>{sd=(sd*16807+11)%2147483647;return sd/2147483647-.5};
const J=a=>rj()*a;
function cam(c,pts,fecha){c.beginPath();c.moveTo(pts[0][0]+J(1.6),pts[0][1]+J(1.6));for(const p of pts.slice(1))p.length==2?c.lineTo(p[0]+J(1.6),p[1]+J(1.6)):p.length==4?c.quadraticCurveTo(p[0]+J(2),p[1]+J(2),p[2]+J(1.6),p[3]+J(1.6)):c.bezierCurveTo(p[0]+J(2),p[1]+J(2),p[2]+J(2),p[3]+J(2),p[4]+J(1.6),p[5]+J(1.6));if(fecha)c.closePath()}
const pinta=(c,cor,l=8.5)=>{if(cor){c.fillStyle=cor;c.fill()}if(l){c.lineWidth=l;c.strokeStyle=INK;c.lineJoin=c.lineCap='round';c.stroke()}};
const ova=(c,x,y,a,b,r=0)=>{c.beginPath();c.ellipse(x+J(1.2),y+J(1.2),Math.max(.1,a),Math.max(.1,b),r,0,7)};
function membro(c,a,b,cv,l=13,cor=INK){const mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1;c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(mx-dy/L*cv*2+J(2),my+dx/L*cv*2+J(2),b[0],b[1]);c.lineWidth=l;c.strokeStyle=cor;c.lineCap='round';c.stroke()}
function mao(c,p,tipo,lado,ang=0){c.save();c.translate(p[0],p[1]);c.rotate(ang);if(tipo=='punho'||!tipo){ova(c,0,0,15,15);pinta(c,INK,0)}else if(tipo=='aponta'){ova(c,0,0,15,14);pinta(c,INK,0);c.beginPath();c.moveTo(0,0);c.lineTo(lado*34,-7);c.lineWidth=9;c.strokeStyle=INK;c.lineCap='round';c.stroke()}else{ova(c,0,0,15,14);pinta(c,INK,0);for(const a of(tipo=='aberta'?[-1.1,-.45,.2,.9]:[-.5,0,.5])){c.beginPath();c.moveTo(0,0);c.lineTo(Math.sin(a)*31,-Math.cos(a)*31);c.lineWidth=8;c.strokeStyle=INK;c.lineCap='round';c.stroke()}}c.restore()}
export function boca(c,e,v,ab){ // v: forma; ab: abertura 0..1
 const k=e.cu,w=36+14*Math.abs(k);if(v=='R'||ab<.1){
  if(e.den){const h=e.tp==1?19:15,W=e.tp==1?46:40;c.beginPath();const y=-k*9;c.moveTo(-W,y-h*(.55+.2*k));c.quadraticCurveTo(0,y-h+k*18,W,y-h*(.55+.2*k));c.quadraticCurveTo(W+9,y+h*.3,W-7,y+h*.75-k*3);c.quadraticCurveTo(0,y+h+k*22,-W+7,y+h*.75-k*3);c.quadraticCurveTo(-W-9,y+h*.3,-W,y-h*(.55+.2*k));pinta(c,'#fffdf6',7);c.save();c.clip();c.lineWidth=3.5;c.strokeStyle=INK;for(let i=-3;i<4;i++){c.beginPath();c.moveTo(i*13,-50);c.lineTo(i*13,50);c.stroke()}c.beginPath();c.moveTo(-60,y+k*6);c.quadraticCurveTo(0,y+k*22,60,y+k*6);c.stroke();c.restore();return}
  if(e.bo2>.2&&ab<.1){c.beginPath();c.moveTo(-42,-12);c.quadraticCurveTo(0,-2,42,-12);c.quadraticCurveTo(34,34,0,34);c.quadraticCurveTo(-34,34,-42,-12);pinta(c,'#5d1620',7);c.save();c.clip();ova(c,0,34,24,15);pinta(c,'#e8707a',0);c.fillStyle='#fffdf6';c.fillRect(-50,-16,100,13);c.restore();return}
  c.beginPath();c.moveTo(-w,-k*12);c.quadraticCurveTo(J(2),k*26,w*(1+.15*e.asy),-k*12-e.asy*8);pinta(c,null,8.5);if(Math.abs(k)>.5)for(const s of[-1,1]){c.beginPath();c.moveTo(s*w-4,-k*12-8);c.quadraticCurveTo(s*(w+5),-k*12,s*w-3,-k*12+8);pinta(c,null,5.5)}return}
 const H=ab;
 if(v=='O'){ova(c,0,4,15+13*H,13+29*H);pinta(c,'#5d1620',7.5);c.save();c.clip();ova(c,0,16+28*H,17,13);pinta(c,'#e8707a',0);c.restore()}
 else if(v=='E'){const W=36+16*H,h=9+13*H;c.beginPath();c.moveTo(-W,-h*.5-k*7);c.quadraticCurveTo(0,-h*.9+k*10,W,-h*.5-k*7);c.quadraticCurveTo(W*.85,h+k*4,0,h+4+k*9);c.quadraticCurveTo(-W*.85,h+k*4,-W,-h*.5-k*7);pinta(c,'#fffdf6',7.5);c.save();c.clip();c.lineWidth=3.2;c.strokeStyle=INK;for(let i=-3;i<4;i++){c.beginPath();c.moveTo(i*14,-50);c.lineTo(i*14,50);c.stroke()}c.beginPath();c.moveTo(-60,2);c.quadraticCurveTo(0,4+k*12,60,2);c.stroke();c.restore()}
 else if(v=='M'){c.beginPath();c.moveTo(-26,-k*5);c.quadraticCurveTo(0,k*9,26,-k*5);pinta(c,null,10)}
 else if(v=='F'){c.beginPath();c.moveTo(-28,-6);c.quadraticCurveTo(0,-10,28,-6);c.quadraticCurveTo(16,13,0,13);c.quadraticCurveTo(-16,13,-28,-6);pinta(c,'#5d1620',7);c.save();c.clip();c.fillStyle='#fffdf6';c.fillRect(-40,-14,80,15);c.restore()}
 else{const W=28+14*H,h=16+48*H;c.beginPath();c.moveTo(-W,-h*.3-k*6);c.quadraticCurveTo(0,-h*.45+k*6,W,-h*.3-k*6);c.bezierCurveTo(W*1.05,h*.5,W*.55,h*.8,0,h*.8);c.bezierCurveTo(-W*.55,h*.8,-W*1.05,h*.5,-W,-h*.3-k*6);pinta(c,'#5d1620',7.5);c.save();c.clip();ova(c,0,h*.78,W*.72,h*.34);pinta(c,'#e8707a',0);c.beginPath();c.moveTo(-60,-60);c.lineTo(60,-60);c.lineTo(60,-h*.3-k*6+8);c.quadraticCurveTo(0,-h*.42+k*6+15,-60,-h*.3-k*6+8);pinta(c,'#fffdf6',4);c.restore()}
}
function olho(c,x,y,e,l,ol,pisca,pele,esc=1){const ab=pisca?0.04:e.ab,a=21*esc,b=27*esc*(e.ab>1?.86+.14*e.ab*1.2:1);
 if(e.tp==1&&!pisca){c.beginPath();c.moveTo(x-22,y+9);c.quadraticCurveTo(x,y-26,x+22,y+9);pinta(c,null,9);return}
 if(e.tp==2){c.beginPath();c.moveTo(x-l*18,y-16);c.lineTo(x+l*15,y);c.lineTo(x-l*18,y+16);pinta(c,null,9);return}
 if(ab<.12){c.beginPath();c.moveTo(x-22,y+3);c.quadraticCurveTo(x,y+13,x+22,y+3);pinta(c,null,8.5);return}
 ova(c,x,y,a,b);pinta(c,'#ffffff',7.5);c.save();c.beginPath();c.ellipse(x,y,a,b,0,0,7);c.clip();const pr=11.5*esc*e.pu;ova(c,x+ol[0]*9,y+ol[1]*12,pr,pr*1.12);pinta(c,INK,0);ova(c,x+ol[0]*9-pr*.35,y+ol[1]*12-pr*.4,pr*.3,pr*.3);pinta(c,'#fff',0);
 if(ab<1){const yl=y-b+2*b*(1-ab)*.98,s=e.sl*13*l;c.beginPath();c.moveTo(x-40,y-60);c.lineTo(x+40,y-60);c.lineTo(x+40,yl-s);c.quadraticCurveTo(x,yl-5,x-40,yl+s);c.closePath();pinta(c,pele,7.5);}
 if(e.cu>.6&&ab<1.2){c.beginPath();c.moveTo(x-40,y+b+12);c.quadraticCurveTo(x,y+b*.42,x+40,y+b+12);pinta(c,pele,5)}c.restore()}
// p: {semente,x(inclina corpo),dy,esm,cab:[dx,dy,rot,vira(-1..1),sobe],me,md,tme,tmd,cme,cmd,pe,pd,e,v,ab,ol,pisca,suor,choro,costas}
export function boneco(c,q,p){
 sd=(Math.floor(p.semente||1)*7919+13)%2147483647;const mu=q.tipo=='mae',dn=q.tipo=='dono',sc=q.sem,es=p.esm||0,inc=p.inc||0;
 const quad=[inc*.25,-188+(p.dy||0)],omb=[inc*.8,-388+(p.dy||0)+es*14];
 const pe=p.pe||[-34,0],pd=p.pd||[34,0];
 const perna=(pp,s)=>{const l=mu?12:13;membro(c,[quad[0]+s*26,quad[1]-6],[pp[0],pp[1]-7],(p['cp'+(s<0?'e':'d')]??s*7),l);c.beginPath();c.moveTo(pp[0]-s*2,pp[1]-6);c.lineTo(pp[0]+s*25,pp[1]-4);c.lineWidth=mu?17:15;c.strokeStyle=mu?'#c75c86':INK;c.lineCap='round';c.stroke();if(mu){c.lineWidth=4;c.strokeStyle=INK}};
 perna(pe,-1);perna(pd,1);
 const me=p.me||[-92,-205],md=p.md||[92,-205];const braco=(m,s,tm,cv)=>{membro(c,[omb[0]+s*52,omb[1]+34],m,cv??s*-16,13);mao(c,m,tm,s,p['am'+(s<0?'e':'d')]||0)};
 if(p.tras)(p.tras=='e'?braco(me,-1,p.tme,p.cme):braco(md,1,p.tmd,p.cmd));
 // corpo
 c.save();const g=mu?c.createLinearGradient(-90,0,95,0):c.createLinearGradient(-80,0,85,0);
 const x0=omb[0],y0=omb[1],x1=quad[0],y1=quad[1];
 if(mu){g.addColorStop(0,'#86c9cc');g.addColorStop(.6,'#a7dedd');g.addColorStop(1,'#6fb2b9');cam(c,[[x0-48,y0+4],[x0-74,y0+60,x1-98,y1+62],[x1,y1+84,x1+98,y1+62],[x0+74,y0+60,x0+48,y0+4],[x0,y0-14,x0-48,y0+4]],1);pinta(c,g,9);c.save();c.clip();c.fillStyle='#4f97a3';for(let i=0;i<9;i++)for(let j=0;j<8;j++){c.beginPath();c.arc(x0-110+i*29+(j%2)*14,y0+18+j*36,4.4,0,7);c.fill()}c.restore();c.beginPath();c.moveTo(x0-26,y0-2);c.lineTo(x0,y0+40);c.lineTo(x0+26,y0-2);pinta(c,'#f4efe2',6);cam(c,[[x0-60,y0+108],[x0,y0+122,x0+61,y0+106]]);pinta(c,null,6)}
 else if(dn){const P=[[x0-58,y0+12],[x0-84,y0+70,x1-116,y1-62,x1-92,y1-20],[x1-62,y1+18,x1+62,y1+18,x1+92,y1-20],[x1+116,y1-62,x0+84,y0+70,x0+58,y0+12],[x0+44,y0-16,x0-44,y0-16,x0-58,y0+12]];const h=c.createLinearGradient(-100,0,100,0);h.addColorStop(0,'#1d6f74');h.addColorStop(.5,'#2c9a98');h.addColorStop(1,'#1b6268');cam(c,P,1);pinta(c,h,9);c.save();c.clip();
  for(let i=0;i<7;i++)for(let j=0;j<5;j++){const X=x0-116+i*38+(j%2)*19,Y=y0+8+j*46;c.fillStyle=(i+j)%2?'#ffd45c':'#ff7f6b';for(let k=0;k<5;k++){const a=k*1.257+i;c.beginPath();c.ellipse(X+Math.cos(a)*8,Y+Math.sin(a)*8,6.5,4.6,a,0,7);c.fill()}c.fillStyle='#fff6df';c.beginPath();c.arc(X,Y,3.6,0,7);c.fill()}
  c.beginPath();c.moveTo(x0-32,y0-20);c.lineTo(x0,y0+62);c.lineTo(x0+32,y0-20);pinta(c,PAP,7);if(!p.costas){c.beginPath();c.moveTo(x0-25,y0-4);c.quadraticCurveTo(x0,y0+58,x0+25,y0-4);c.lineWidth=7;c.strokeStyle='#e3ac2b';c.stroke();ova(c,x0,y0+32,8,9);pinta(c,'#ffd34d',4);c.beginPath();c.moveTo(x0,y0+62);c.lineTo(x1,y1+12);pinta(c,null,5.5)}
  c.fillStyle='#d8c49a';c.fillRect(-170,y1-22,340,60);c.beginPath();c.moveTo(-170,y1-22);c.quadraticCurveTo(x1,y1-8,170,y1-22);pinta(c,null,7);const so=c.createLinearGradient(0,y0,0,y1+20);so.addColorStop(.45,'rgba(10,20,40,0)');so.addColorStop(1,'rgba(10,20,40,.36)');c.fillStyle=so;c.fillRect(-170,y0-40,340,300);c.restore();cam(c,P,1);pinta(c,null,9)}
 else{cam(c,[[x0-58,y0+14],[x0-66,y0+70,x1-80,y1-70,x1-70,y1-34],[x1-52,y1+12,x1+52,y1+12,x1+70,y1-34],[x1+80,y1-70,x0+66,y0+70,x0+58,y0+14],[x0+44,y0-16,x0-44,y0-16,x0-58,y0+14]],1);pinta(c,p.costas?'#f4722b':'#f5f1e6',9);c.save();c.clip();
  const lar=c.createLinearGradient(-85,0,90,0);lar.addColorStop(0,'#d9561a');lar.addColorStop(.5,'#ff8433');lar.addColorStop(1,'#e2621f');
  if(sc){c.fillStyle='#2f63c9';const a=c.createLinearGradient(-85,0,90,0);a.addColorStop(0,'#2450a8');a.addColorStop(.5,'#3f7cf0');a.addColorStop(1,'#234c9c');c.fillStyle=a;c.fillRect(-140,y0-40,280,y1-y0+10);c.beginPath();c.moveTo(-140,y1-32);c.lineTo(140,y1-32);pinta(c,null,7);c.fillStyle='#34323f';c.fillRect(-140,y1-30,280,70);c.beginPath();c.moveTo(x0-24,y0-14);c.quadraticCurveTo(x0,y0+20,x0+24,y0-14);pinta(c,PAP,6);for(const s of[-1,1]){c.beginPath();c.moveTo(x0+s*44,y0-14);c.quadraticCurveTo(x0+s*56,y0+60,x0+s*70,y0+118);c.lineWidth=19;c.strokeStyle=INK;c.stroke();c.lineWidth=9;c.strokeStyle='#f2b233';c.stroke()}}else if(!p.costas){ // gravata e colete
   cam(c,[[x0-13,y0-4],[x0+13,y0-4],[x0+9,y0+22],[x0-9,y0+22]],1);pinta(c,'#b3202c',6);cam(c,[[x0-9,y0+22],[x0+9,y0+22],[x0+19+(p.grav||0),y0+112],[x0+(p.grav||0)*1.2,y0+134],[x0-19+(p.grav||0),y0+112]],1);pinta(c,'#c9283a',6);c.lineWidth=5;c.strokeStyle='#8c1724';for(let i=0;i<3;i++){c.beginPath();c.moveTo(x0-14+(p.grav||0)*i*.3,y0+52+i*24);c.lineTo(x0+14+(p.grav||0)*i*.3,y0+40+i*24);c.stroke()}
   for(const s of[-1,1]){cam(c,[[x0+s*100,y0-30],[x0+s*36,y0-24],[x0+s*24,y0+60,x1+s*26,y1+20],[x1+s*100,y1+20]],1);pinta(c,lar,7)}
   for(const s of[-1,1]){c.save();c.beginPath();c.moveTo(x0+s*100,y0-30);c.lineTo(x0+s*36,y0-24);c.quadraticCurveTo(x0+s*24,y0+60,x1+s*26,y1+20);c.lineTo(x1+s*100,y1+20);c.closePath();c.clip();for(const yy of[86,132]){c.beginPath();c.moveTo(-120,y0+yy);c.lineTo(120,y0+yy+3);c.lineWidth=23;c.strokeStyle='#e9f27a';c.stroke();c.lineWidth=9;c.strokeStyle='#d8dde2';c.stroke()}c.beginPath();c.moveTo(x0+s*50,y0-30);c.lineTo(x0+s*50,y0+78);c.lineWidth=14;c.strokeStyle='#e9f27a';c.stroke();c.restore()}
   cam(c,[[x0+40,y0+30],[x0+66,y0+30],[x0+64,y0+62],[x0+42,y0+62]],1);pinta(c,'#f7f4ea',5);c.fillStyle='#2d57a8';c.fillRect(x0+45,y0+37,17,7)
  }else{c.fillStyle=lar;c.fillRect(-140,-420,280,300);for(const yy of[96,142]){c.beginPath();c.moveTo(-120,y0+yy);c.lineTo(120,y0+yy+3);c.lineWidth=25;c.strokeStyle='#e9f27a';c.stroke();c.lineWidth=10;c.strokeStyle='#d8dde2';c.stroke()}for(const s of[-1,1]){c.beginPath();c.moveTo(x0+s*52,y0-20);c.lineTo(x0-s*40,y0+96);c.lineWidth=22;c.strokeStyle='#e9f27a';c.stroke();c.lineWidth=8;c.strokeStyle='#d8dde2';c.stroke()}}
  const so=c.createLinearGradient(0,y0,0,y1+20);so.addColorStop(.5,'rgba(40,10,30,0)');so.addColorStop(1,'rgba(40,10,30,.34)');c.fillStyle=so;c.fillRect(-140,y0-40,280,300);c.restore();
  cam(c,[[x0-58,y0+14],[x0-66,y0+70,x1-80,y1-70,x1-70,y1-34],[x1-52,y1+12,x1+52,y1+12,x1+70,y1-34],[x1+80,y1-70,x0+66,y0+70,x0+58,y0+14],[x0+44,y0-16,x0-44,y0-16,x0-58,y0+14]],1);pinta(c,null,9)}
 c.restore();
 // cabeça
 const h=p.cab||[0,0,0,0],vi=h[3]||0,cb=p.cabCostas;c.save();c.translate(omb[0]+h[0],omb[1]-82+h[1]);c.rotate(h[2]);const z=(p.e?.k||1);c.scale(z*(1-es*.05),z*(1+es*.05));
 const pg=c.createRadialGradient(-25,-35,20,0,0,125);pg.addColorStop(0,'#ffffff');pg.addColorStop(.62,PAP);pg.addColorStop(1,'#d8cfc2');
 const DX=vi*30,DY=(h[4]||0)*-22;
 if(mu){ // cabelo atrás
  for(const[x,y,r]of[[-88,-36,34],[-100,10,28],[88,-36,34],[100,10,28],[-60,-82,38],[60,-82,38],[0,-100,42]]){ova(c,x-DX*.3,y,r,r);pinta(c,'#d3cdd0',8)}}
 else if(!cb){for(const s of[-1,1]){if(s*vi>.5)continue;ova(c,s*99-DX*.5,8,17,22);pinta(c,PAP,8)}}
 ova(c,0,0,100,98);pinta(c,cb?'#2b1c17':pg,9.5);
 if(cb){c.save();c.beginPath();c.ellipse(0,0,96,94,0,0,7);c.clip();c.strokeStyle='#4a332a';c.lineWidth=7;for(let i=0;i<34;i++){const x=-95+i*5.9+J(3),y=-30+((i*37)%90);c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+9,y+12,x,y+26);c.stroke()}c.beginPath();c.moveTo(-110,62);c.quadraticCurveTo(0,92,110,62);c.lineTo(110,130);c.lineTo(-110,130);pinta(c,PAP,7);c.restore();for(const s of[-1,1]){ova(c,s*98,14,16,23);pinta(c,PAP,8)}}
 else{const e=p.e,fx=DX,fy=DY+5;c.save();c.beginPath();c.ellipse(0,0,98,96,0,0,7);c.clip();
  if(!mu){for(const s of[-1,1]){cam(c,[[s*104,-60],[s*74-DX*.4,-52],[s*80-DX*.4,-8,s*92,10],[s*120,10]],1);pinta(c,dn?'#cfcac6':'#2b1c17',6)}}
  const sq=1-Math.abs(vi)*.12,ol=p.ol||[vi*.6,0],pi=p.pisca;
  for(const s of[-1,1]){const k=s*vi>0?sq*.9:1;olho(c,fx+s*33*sq,fy-8,e,s,ol,pi,PAP,k*(mu?.9:1))}
  if(mu)for(const s of[-1,1]){ova(c,fx+s*35*sq,fy-7,33,34);pinta(c,'rgba(190,160,255,.10)',8.5);c.lineWidth=5;c.strokeStyle='#7c4fc4';c.stroke()}
  if(mu){c.beginPath();c.moveTo(fx-4,fy-10);c.lineTo(fx+4,fy-10);pinta(c,null,7)}
  // sobrancelhas
  for(const s of[-1,1]){const up=-43-e.so*13-(s>0?e.asy*13:-e.asy*5)-(mu?4:0),a=e.an*15;c.beginPath();c.moveTo(fx+s*(33*sq+24),fy+up-a*.75+3);c.quadraticCurveTo(fx+s*34*sq,fy+up-9,fx+s*(33*sq-22),fy+up+a);c.lineWidth=mu?9:13;c.strokeStyle=mu?'#8d858b':dn?'#77706f':INK;c.lineCap='round';c.stroke()}
  // bochecha, nariz
  c.globalAlpha=.3+.25*Math.max(0,e.cu);for(const s of[-1,1]){ova(c,fx+s*62*sq,fy+28,15,10);pinta(c,'#f08a7c',0)}c.globalAlpha=1;
  c.beginPath();c.moveTo(fx+vi*5-5,fy+17);c.quadraticCurveTo(fx+vi*12+7,fy+27,fx+vi*5-6,fy+28);pinta(c,null,6);
  if(mu){for(const s of[-1,1]){c.beginPath();c.moveTo(fx+s*50,fy+32);c.quadraticCurveTo(fx+s*58,fy+46,fx+s*52,fy+58);pinta(c,null,4)}}
  c.save();c.translate(fx+vi*6,fy+50);c.scale(.94,.94);if(dn)c.translate(0,9);boca(c,e,p.v||'R',p.ab||0);c.restore();
  if(dn){const k=(p.ab||0)*3,X=fx+vi*6,Y=fy+35-k;c.beginPath();c.moveTo(X,Y-5);c.bezierCurveTo(X+20,Y-15,X+40,Y-4,X+57,Y-9);c.bezierCurveTo(X+46,Y+15,X+20,Y+15,X,Y+6);c.bezierCurveTo(X-20,Y+15,X-46,Y+15,X-57,Y-9);c.bezierCurveTo(X-40,Y-4,X-20,Y-15,X,Y-5);pinta(c,'#eceae6',6)}
  if(p.oculos)for(const s of[-1,1]){const O=-7-(1-p.oculos)*60;c.beginPath();c.roundRect(fx+s*34-31,fy+O-22,62,42,10);pinta(c,'#14141c',7);c.beginPath();c.moveTo(fx+s*34-18,fy+O-12);c.lineTo(fx+s*34-2,fy+O-12);c.lineWidth=5;c.strokeStyle='rgba(255,255,255,.7)';c.stroke()}
  if(p.choro)for(const s of[-1,1]){const u=(p.choro*1.2+(s>0?.4:0))%1;c.beginPath();const y=fy+20+u*62,x=fx+s*40;c.moveTo(x,y-17);c.quadraticCurveTo(x+13,y+5,x,y+9);c.quadraticCurveTo(x-13,y+5,x,y-17);pinta(c,'#7fc7f2',4.5)}
  c.restore()}
 if(mu){for(const[x,y,r]of[[-58,-74,30],[-22,-88,31],[18,-90,31],[56,-76,30]]){ova(c,x+DX*.25,y-12+DY*.3,r,r*.86);pinta(c,'#e6e1e3',8);c.beginPath();c.arc(x+DX*.25,y-12+DY*.3,r*.45,.3,4.2);pinta(c,null,4)}}
 else if(dn){const dx=DX*.35,dy=DY*.35-28;const g1=c.createLinearGradient(-90,-150,90,-40);g1.addColorStop(0,'#fff3cf');g1.addColorStop(1,'#d9b878');cam(c,[[-80+dx,-34+dy],[-82+dx,-112+dy,-52+dx,-132+dy,-22+dx,-122+dy],[dx,-112+dy,22+dx,-122+dy],[52+dx,-132+dy,82+dx,-112+dy,80+dx,-34+dy]],1);pinta(c,g1,9);cam(c,[[-83+dx,-66+dy],[dx,-90+dy,83+dx,-66+dy],[82+dx,-38+dy],[dx,-62+dy,-82+dx,-38+dy]],1);pinta(c,'#7c2a22',7);cam(c,[[-142+dx,-42+dy],[-60+dx,-74+dy,60+dx,-74+dy,142+dx,-42+dy],[150+dx,-30+dy,120+dx,-16+dy,92+dx,-26+dy],[dx,-52+dy,-92+dx,-26+dy],[-120+dx,-16+dy,-150+dx,-30+dy,-142+dx,-42+dy]],1);pinta(c,'#f0d79f',8)}
 else if(sc){const dx=DX*.35;cam(c,[[-98,-30],[-108+dx,-120,-30+dx,-138,10+dx,-122],[60+dx,-136,112+dx,-96,98,-28],[84+dx,-58,60+dx,-70],[30+dx,-56,8+dx,-74],[-20+dx,-52,-46+dx,-68],[-78+dx,-60,-98,-30]],1);pinta(c,'#2b1c17',8);c.beginPath();c.moveTo(-60+dx,-98);c.quadraticCurveTo(-40+dx,-116,-14+dx,-114);c.lineWidth=7;c.strokeStyle='#6b4a3c';c.stroke()}
 else{ // capacete
  const gg=c.createLinearGradient(-100,-140,90,-30);gg.addColorStop(0,'#ffe27a');gg.addColorStop(.45,'#ffc21f');gg.addColorStop(1,'#d98c0c');const dx=DX*.35,dy=DY*.35-25;
  cam(c,[[-96+dx,-38+dy],[-100+dx,-128+dy,-40+dx,-152+dy,dx,-152+dy],[40+dx,-152+dy,100+dx,-128+dy,96+dx,-38+dy],[dx,-62+dy,-96+dx,-38+dy]],1);pinta(c,gg,9);
  c.beginPath();c.moveTo(-17+dx*1.5,-148+dy);c.quadraticCurveTo(-26+dx*1.9,-100+dy,-21+dx*1.9,-56+dy);c.lineTo(21+dx*1.9,-56+dy);c.quadraticCurveTo(26+dx*1.9,-100+dy,17+dx*1.5,-148+dy);pinta(c,'#ffd34d',6.5);
  cam(c,[[-112+dx,-36+dy],[dx,-84+dy,112+dx,-36+dy],[116+dx,-22+dy],[dx,(cb?-62:-58)+dy,-116+dx,-22+dy]],1);pinta(c,'#f4b012',8);
  c.beginPath();c.moveTo(-72+dx,-112+dy);c.quadraticCurveTo(-58+dx,-132+dy,-36+dx,-138+dy);c.lineWidth=8;c.strokeStyle='rgba(255,255,255,.75)';c.stroke()}
 if(p.suor)for(let i=0;i<3;i++){const u=(p.suor*1.6+i/3)%1,a=[-2.3,-.75,-.35][i],d=118+u*46,x=Math.cos(a)*d,y=Math.sin(a)*d+u*u*40;c.globalAlpha=1-u;c.beginPath();c.moveTo(x,y-15);c.quadraticCurveTo(x+11,y+4,x,y+8);c.quadraticCurveTo(x-11,y+4,x,y-15);pinta(c,'#9fd8f7',4.5);c.globalAlpha=1}
 if(p.raiva){c.save();c.translate(70,-118);c.scale(p.raiva,p.raiva);c.strokeStyle='#d3262c';c.lineWidth=8;c.lineCap='round';for(let i=0;i<4;i++){c.rotate(Math.PI/2);c.beginPath();c.arc(16,16,11,Math.PI,Math.PI*1.5);c.stroke()}c.restore()}
 c.restore();
 if(p.tras!='e')braco(me,-1,p.tme,p.cme);if(p.tras!='d'&&p.tras!==1)braco(md,1,p.tmd,p.cmd);
}
export function guarda(c,ab,sem){sd=Math.floor(sem)*31+5;const w=70+190*ab,h=250-120*ab,N=6;c.beginPath();c.moveTo(0,-h-22);c.lineTo(0,215);c.lineWidth=11;c.strokeStyle=INK;c.lineCap='round';c.stroke();c.beginPath();c.arc(-17,215,17,0,Math.PI);c.lineWidth=12;c.strokeStyle='#8a4a24';c.stroke();for(let i=0;i<N;i++){const a=-1+2*i/N,b=-1+2*(i+1)/N;const X=k=>Math.sin(k*1.5)*w,Y=k=>14*(1-k*k)*ab;c.beginPath();c.moveTo(0,-h);c.quadraticCurveTo(X(a)*.82,-h*.9,X(a),Y(a));c.quadraticCurveTo((X(a)+X(b))/2,Y((a+b)/2)-26,X(b),Y(b));c.quadraticCurveTo(X(b)*.82,-h*.9,0,-h);const g=c.createLinearGradient(0,-h,0,20);g.addColorStop(0,i%2?'#ffffff':'#e23b46');g.addColorStop(1,i%2?'#cfc6cf':'#96182b');pinta(c,g,8)}}
