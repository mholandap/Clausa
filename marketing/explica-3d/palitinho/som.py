# trilha e efeitos feitos em código (tudo nosso): lê falas.json + voz.npy e grava mix0.wav
import re
from scipy.io import wavfile
import numpy as np,json
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;J=json.load(open('falas.json'));D=J['dur'];N=int(D*SR);rg=np.random.default_rng(5)
mx=np.zeros((N+SR*3,2));voz=np.zeros((N+SR*3,2));mus=np.zeros((N+SR*3,2))
fl=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x,axis=0)
lp=lambda x,b,o=2:sosfilt(butter(o,b,'low',fs=SR,output='sos'),x,axis=0);hp=lambda x,b,o=2:sosfilt(butter(o,b,'high',fs=SR,output='sos'),x,axis=0)
ru=lambda d:rg.standard_normal(int(d*SR));tt=lambda d:np.arange(int(d*SR))/SR
def ir(d,c):x=rg.standard_normal((int(d*SR),2))*np.exp(-tt(d)*6.9/d)[:,None];x=lp(x,c);return x/np.sqrt((x**2).sum(0))
SALA=ir(.45,4200);GR=ir(2.6,2600)
def poe(al,t,x,g=1,pan=0,rev=.12,R=SALA):
    x=np.asarray(x,float);x=np.stack([x*np.sqrt((1-pan)/2)*1.414,x*np.sqrt((1+pan)/2)*1.414],1) if x.ndim==1 else x
    if rev:w=np.stack([fftconvolve(x[:,c],R[:,c]) for c in(0,1)],1)*rev;w[:len(x)]+=x;x=w
    i=int(t*SR);n=min(len(x),len(al)-i);al[i:i+n]+=x[:n]*g
pico=lambda x:x/np.abs(x).max()
L=J['l'];P=J['w']
env=lambda d,a,r:np.minimum(1,tt(d)/a)*np.exp(-np.maximum(0,tt(d)-a)/r)
def toc(f=150,d=.25,br=.5):t=tt(d);return pico(np.sin(2*np.pi*f*t*(1-.12*t/d))*np.exp(-t*26)+br*fl(ru(d),500,3200)*np.exp(-t*70))
def papel(d=.35):t=tt(d);m=np.interp(t,np.linspace(0,d,14),np.r_[0,rg.uniform(.2,1,12),0]);return pico(hp(ru(d),1800)*m)
def arr(d=.8,a=220,b=1700):t=tt(d);m=np.sin(np.pi*t/d)**.6*(1+.35*np.sin(2*np.pi*31*t));return pico(fl(ru(d),a,b)*m)
def sub(d=2.2,f=46):t=tt(d);return pico(np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*9))/9))*np.exp(-t*2.1)+.25*lp(ru(d),300)*np.exp(-t*12))
def sobe(d):t=tt(d);return pico(fl(ru(d),300,5000)*(t/d)**3)
def corte(d=.35):t=tt(d);return pico(fl(ru(d),700,7000)*np.sin(np.pi*t/d)**2)
def nota(f,d,br=700,a=.9,r=1.4):
    t=tt(d+r);x=sum(((t*f*(1+dt)+p)%1*2-1) for dt,p in((-.003,.1),(.0,.5),(.0032,.8)));return lp(x/3,br)*np.minimum(1,t/a)*np.clip((d+r-t)/r,0,1)
q=lambda n:L[n]['i'];fq=lambda n:L[n]['i']+L[n]['d'];pal=lambda n,r:next((w['i'] for w in P if w['l']==n and re.search(r,w['t'],re.I)),q(n))
v=np.load('voz.npy');v=v/np.sqrt(np.mean(v[np.abs(v)>.02]**2))*.14;poe(voz,0,v[:N],1,0,.05)

Q=[q(i)-.08 for i in range(11)];T2=Q[1];Tcru=pal(3,'cobrar')-.1;Tz=q(5)-.25;Tpou=pal(5,'poupan')-.1;Tren=pal(5,'rendeu')-.08;Tmeu=pal(5,'meu')-.05;Tq=q(6)-.42;Tpg=pal(6,'pago')-.12;Tf=q(7)-.1;Tfil=pal(7,'^filma')-.1;Trod=pal(7,'at')-.12;Tmos=pal(8,'mostra')-.1;Tn=q(9)-.1;Tb=pal(10,'barulho')-.1
din=lambda f:np.sin(2*np.pi*f*tt(.7))*np.exp(-tt(.7)*7)+.5*np.sin(2*np.pi*f*2.01*tt(.7))*np.exp(-tt(.7)*10)
apito=lambda a,b,d:np.sin(np.cumsum(2*np.pi*np.linspace(a,b,int(d*SR))/SR))*np.hanning(int(d*SR))
# rua: passos dos dois, vento, notas voando, latido longe
for i in range(int(T2*6.2)):
    poe(mx,i/6.2,toc(120+30*(i%2),.12,1.3),.30,(-.35,.25)[i%2],.12);poe(mx,i/6.2+.07,pico(hp(ru(.05),1800))*np.exp(-tt(.05)*60),.06,(.35,-.3)[i%2],.1)
poe(mx,0,pico(fl(ru(T2),300,2200))*np.clip((T2-tt(T2))/.1,0,1),.08,.2,0)
for i in range(16):poe(mx,i*.17,pico(fl(ru(.09),1800,7000))*np.hanning(int(.09*SR)),.05,(-.6,.6)[i%2],.1)
def lat():z=tt(.14);return pico(lp(np.sign(np.sin(np.cumsum(2*np.pi*(420-900*z)/SR))),1500))*np.hanning(len(z))
for a in(.5,.78,1.9,2.15):poe(mx,a,lat(),.05,.7,.5)
poe(mx,T2-.12,corte(.3),.2);poe(mx,T2+.1,toc(85,.3,1),.3)
poe(mx,pal(1,'era')+.02,apito(700,240,.45),.06,0,.3)
for a in Q[2:5]:poe(mx,a-.1,corte(.26),.13,.2)
for i in range(6):poe(mx,Q[2]+.12+i*.12,toc(900+i*40,.04,.4),.05,.2,.1)
poe(mx,pal(2,'desbotou'),sub(.9,60),.28,0,.25,GR)
for f in(784,1174.7):poe(mx,pal(3,'normal')-.04,din(f),.07,.2,.3)
for i in(0,.1):poe(mx,Tcru+i,pico(fl(ru(.1),700,5000))*np.hanning(int(.1*SR)),.22,.3,.1)
# planta azul, cofrinho e moedas
w=tt(1.5);cris=sum(np.sin(2*np.pi*f*w)*np.exp(-((w-.1*i)%9)*3)*(w>.1*i) for i,f in enumerate((880,1108,1318,1760,2217,2637)))
poe(mx,Tz-.1,pico(cris),.07,.2,.4,GR);poe(mx,Tz-.1,sobe(.35),.1);poe(mx,Tz+.15,sub(1.6,48),.3,0,.2,GR)
for i in range(30):poe(mx,Tpou+.34+i*.085+(.35 if i>12 else 0),din(2100+(i*397)%900)[:int(.25*SR)]*np.exp(-tt(.25)*12),.045,(-.3,.5)[i%2],.2)
for i,f in enumerate((523.3,659.3,784,1046.5,1318.5)):poe(mx,Tren+i*.06,din(f),.06,(-.3,.3)[i%2],.3)
poe(mx,Tmeu,toc(90,.3,1),.34);poe(mx,Tmeu,din(1568),.1,0,.3);poe(mx,Tmeu+.07,din(2093),.09,0,.3)
# porta no chão
z=tt(1.1);poe(mx,Tq-.02,pico(lp(ru(1.1),1400)*np.exp(-z*9)+1.3*np.sin(2*np.pi*(46*z+2*(1-np.exp(-z*14))))*np.exp(-z*6)),.62,.2,.3,GR)
for i in range(9):poe(mx,Tq+.1+i*.055+.03*(i%3),toc(420+(i*211)%700,.09,.9),.12*(1-i*.08),.5-.1*i,.2)
z=tt(.16);poe(mx,Tpg+.1,pico(hp(ru(.16),2500))*np.exp(-z*22),.12,.1,.1);poe(mx,Tpg+.22,din(1318),.09,.2,.3);poe(mx,Tpg+.3,din(1760),.09,.2,.3)
# manhã e câmera
poe(mx,Tf-.25,sobe(.35),.09)
for i in range(7):poe(mx,Tf+.3+i*.55,np.sin(np.cumsum(2*np.pi*(3200+900*np.sin(2*np.pi*17*tt(.1)))/SR))*np.hanning(int(.1*SR)),.014,rg.uniform(-.8,.8),.5)
for a in(0,.13):poe(mx,Tfil+a,np.sin(2*np.pi*1500*tt(.07))*np.hanning(int(.07*SR)),.06,0,.05)
poe(mx,Trod-.05,corte(.24),.13);poe(mx,Trod+.28,din(1046),.07,.1,.3);poe(mx,Q[8]-.1,corte(.26),.12)
poe(mx,Tmos,sub(1.3,52),.36,0,.25,GR);poe(mx,Tmos-.02,corte(.2),.14);poe(mx,Tmos+.45,apito(520,300,.35),.05,.4,.3)
for i,f in enumerate((784,1046.5,1318.5)):poe(mx,Tb+i*.07,din(f),.08,0,.35,GR)
poe(mx,Tb,toc(88,.35,1),.4)
# música (composta aqui): perseguição, malandragem, suspense, manhã, pancadão do vizinho
bat=60/138
def bumbo():z=tt(.24);return np.sin(2*np.pi*(48*z+5*(1-np.exp(-z*38))))*np.exp(-z*13)
def chi():return pico(hp(ru(.06),6500))*np.exp(-tt(.06)*60)
def baixo(f,d=.2):z=tt(d);return lp(((z*f)%1*2-1),700)*np.exp(-z*6)*np.minimum(1,z/.004)
def dedo(f,d=1.1):z=tt(d);return sum(np.sin(2*np.pi*f*h*z)*np.exp(-z*(3+h*1.6))/h**1.4 for h in(1,2,3,4))*np.minimum(1,z/.004)

t=0.;k=0;LA=(55,65.4,49,58.3)
while t<T2-.05:
    if k%2==0:poe(mus,t,bumbo(),.3,0,0)
    poe(mus,t,chi(),.06,.3,0);poe(mus,t,baixo(LA[(k//4)%4]*(2 if k%4==3 else 1)),.18,0,0);poe(mus,t,dedo((220,261.6,329.6,311.1)[k%4]*(2 if k%8>5 else 1)),.05,-.3,.2);t+=bat/2;k+=1
t=T2+.1;k=0;BX=(110,0,130.8,0,138.6,146.8,0,110,0,98,0,103.8)
while t<Tz-.15:
    f=BX[k%12];sus=t>Q[4]
    if f:poe(mus,t,dedo(f,.5),.11 if not sus else .05,-.15,.15);poe(mus,t,baixo(f/2),.09,0,0)
    if k%4==2 and not sus:poe(mus,t,pico(fl(ru(.07),1200,5000))*np.exp(-tt(.07)*50),.06,.3,.15)
    if k%3==0 and not sus:poe(mus,t,chi(),.03,.4,0)
    t+=bat*.55;k+=1
CL=[(65.4,261.6,329.6,392),(55,220,261.6,329.6),(43.65,220,261.6,349.2),(49,246.9,293.7,392)]
def claro(a,b,g=1.):
    t=a;i=0
    while t<b-.05:
        c=CL[i%4];d=min(bat*4,b-t)
        for j,f in enumerate(c):poe(mus,t,nota(f,d,1300,.06,.4),(.03 if j else .06)*g,(-.5,.5,-.25,.25)[j],.3,GR)
        for n in range(8):
            u=t+n*bat/2
            if u<b-.1:
                poe(mus,u,dedo(c[1+n%3]*2),.05*g,(-.4,.4)[n%2],.3);poe(mus,u,baixo(c[0]),.1*g,0,0);poe(mus,u,chi(),.03*g,.3,0)
                if n%2==0:poe(mus,u,bumbo(),.2*g,0,0)
        t+=d;i+=1
claro(Tz+.1,Tq-.05);t=Tq+.7;k=0
while t<Tf-.2:
    f=BX[k%12]
    if f:poe(mus,t,dedo(f,.5),.09,-.15,.15);poe(mus,t,baixo(f/2),.07,0,0)
    t+=bat*.55;k+=1
claro(Tf,Tn-.06)
# festa: som abafado pela parede, abre no convite final
n=int((D-Tn)*SR);fe=np.zeros(n+SR);b2=1/2.1;rif=(110,110,130.8,110,164.8,146.8,130.8,98)
def sm2(y,a,g):i=int(a*SR);m=min(len(y),len(fe)-i);fe[i:i+m]+=y[:m]*g
for k in range(int((D-Tn)/b2*4)):
    a=k*b2/4
    if k%4==0:sm2(bumbo(),a,1.)
    if k%16 in(3,6,10,12):sm2(pico(fl(ru(.12),900,6000))*np.exp(-tt(.12)*28),a,.5)
    if k%4==2:sm2(chi(),a,.3)
    if k%2==0:sm2(baixo(rif[(k//2)%8]/2,.22),a,.55);sm2(np.sign(np.sin(2*np.pi*rif[(k//2)%8]*4*tt(.12)))*np.exp(-tt(.12)*16),a,.13)
ab=lp(fe,420);u=np.arange(len(fe))/SR;k=np.clip((u-(q(10)-.1-Tn))/.25,0,1);fe=ab*(1-k)*1.25+fe*k;poe(mus,Tn,fe[:n],.30,0,.08)
e=np.abs(voz).max(1);e=np.sqrt(lp(np.maximum(0,lp(e**2,6)),4,1).clip(0));mus*=(1-.5*np.clip(e/.06,0,1))[:,None]
ap=np.clip((D-np.arange(len(mx))/SR)/.3,0,1)[:,None];out=((voz+mx*.55+mus*.95)*ap)[:N]
wavfile.write('mix0.wav',SR,(out/max(1,np.abs(out).max()*1.02)).astype(np.float32));r=lambda x:20*np.log10(np.sqrt(np.mean(x[:N]**2)));print('voz',r(voz),'fx',r(mx*.55),'mus',r(mus*.95))
