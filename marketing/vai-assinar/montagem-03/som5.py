import numpy as np,wave,subprocess as sp
from tl import *
SR=48000;R=np.random.default_rng(5);T=N/60;M=np.zeros((int(T*SR)+SR*5,2));t_=lambda d:np.arange(int(d*SR))/SR
src=open('../bruto-academia/som3.py').read().split('\n');src='\n'.join(l for l in src[1:] if not l.startswith('SR=48000'));exec(src[:src.index('F_=lambda')].replace('from tl2 import *',''))
def whoosh(d=.32,a=500,b=6000):
    t=t_(d);e=np.sin(np.pi*(t/d)**.6)**2;x=filt(no(d),a,b);return n_(x*e)
def motor(d,f0,f1,k=1.4):      # ronco próprio: ordens de um V8 com ruído de escape
    t=t_(d);u=t/d;f=f0+(f1-f0)*u**k;ph=2*np.pi*np.cumsum(f)/SR;j=1+.05*np.sin(2*np.pi*7*t);x=sum(a*np.sin(ph*o+p*3) for p,(o,a) in enumerate(((.5,.7),(1,1),(1.5,.5),(2,.6),(3,.35),(4,.28),(6,.15))));x=np.tanh(1.8*x*j);n=filt(no(d),90,2400)*(.55+.45*np.sin(ph))
    x=x+.7*n;e=np.minimum(1,t/.06)*np.minimum(1,(d-t)/.25);return n_(filt(x,45,5200)*e*(.55+.45*u))
def pneu(d):
    t=t_(d);x=filt(no(d),900,2600)*.5+.5*np.sin(2*np.pi*np.cumsum(1050+120*np.sin(2*np.pi*5*t)+60*R.normal(0,1,len(t)).cumsum()/np.sqrt(len(t)))/SR);return n_(x*np.minimum(1,t/.03)*(1-t/d)**1.5)
def brilho(d=.8):
    x=np.zeros(int(d*SR));t=t_(.16)
    for i in range(46):
        a=int(R.random()**.8*(d-.17)*SR);x[a:a+len(t)]+=np.sin(2*np.pi*R.uniform(2200,7600)*t)*np.exp(-t*38)*R.uniform(.2,1)
    return n_(x+.9*filt(no(d),1800,8000)*np.sin(np.pi*t_(d)/d)**2)
def bip(f=880,d=.12):t=t_(d);return n_((np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.minimum(1,t/.004)*np.exp(-t*14))
HIT=lambda t,g=-13,f=48:poe(t,baque(f,.6,.25),g)
W=lambda t,g=-24,p=0:poe(max(0,t-.10),whoosh(),g,p)
# rosto: barrinhas
for t in(.02,.40,1.44,1.80,2.0,2.64,2.92,3.35,5.98,6.12,6.42,7.08,7.40,22.92,23.28,23.60,23.84,24.40,24.74):poe(t,passa(.07,2500,8000),-31)
HIT(0,-15);poe(.0,whoosh(.4,300,4000),-25)
HIT(.40,-13,42);poe(.40,motor(.8,60,140),-22);W(1.40,-27);HIT(3.94,-10,42);poe(3.90,motor(.82,70,150),-17);W(4.12,-25,.3);poe(4.70,corte(),-24)
W(4.92,-25);HIT(5.10,-17,60);W(5.44,-27);W(6.92,-24)
for t in(7.44,7.72,8.0):poe(t,pop(620,.1),-22)
r=t_(.55);poe(8.02,n_(filt(no(.55),300,5000)*(r/.55)**2.2),-22)
# mundo preto
poe(8.28,brilho(.95),-23);W(8.72,-24);HIT(9.12,-10,40);poe(9.12,motor(3.2,38,52,1),-25);poe(9.14,neon(.3),-28)
for i,t in enumerate((9.38,9.80,10.02)):W(t,-25,.3*(-1)**i);HIT(t+.03,-21,66)
W(10.47,-24);W(10.76,-24,.3);HIT(10.80,-18,56)
for i in range(3):poe(11.80+.03*i,passa(.13,1500,7000),-23)
poe(11.95,brilho(.8),-23);W(12.46,-24);HIT(12.62,-9,40);poe(12.62,ferro(900,.7,1.2),-24)
poe(13.07,brilho(.75),-25);W(13.18,-25);HIT(13.24,-17,50);W(13.98,-25)
poe(14.42,motor(1.35,48,165),-18)
for k in range(1,10):poe(14.42+1.25*float(np.interp(k/10,[(lambda x:x*x*(3-2*x))(x) for x in np.linspace(0,1,200)],np.linspace(0,1,200))),pop(900+60*k,.04),-30)
HIT(15.67,-11,44);poe(15.67,bip(1320,.25),-25);W(16.0,-26)
poe(16.97,brilho(.7),-25);W(17.18,-25);W(17.44,-24,.3);HIT(17.48,-15,38)
for i in range(3):poe(17.55+.42*i,bip(420,.18),-26)
W(18.12,-26);W(18.76,-25);HIT(18.86,-10,42)
for j in range(3):poe(18.86+.13*j,ferro(700+160*j,.5,1),-25,.3*(j-1))
poe(19.48,brilho(.6),-26);W(19.66,-25);HIT(19.72,-17,52);poe(19.80,pop(300,.14),-20);W(20.34,-25);poe(21.12,ferro(1300,.35,1.3),-22)
for t in(21.0,21.14,21.25,21.55,21.80):poe(t,bip(620,.16),-22)
W(21.44,-26);poe(21.40,motor(.72,45,95),-20);poe(22.10,bip(1240,.45),-19);HIT(22.10,-9,40);poe(22.10,motor(.95,85,240,.7),-12);poe(22.10,pneu(.62),-23);W(22.40,-25)
HIT(22.78,-16,55);poe(22.74,corte(),-24)
HIT(24.36,-10,36);poe(24.36,whoosh(.35,300,4000),-25)
M=M[:int(T*SR)];k=int(.08*SR);M[-k:]*=np.linspace(1,0,k)[:,None];w=wave.open('sfx.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(M,-1,1)*32767).astype('<i2').tobytes());w.close()
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','vozb.wav','-i','sfx.wav','-filter_complex','[0]pan=stereo|c0=c0|c1=c0,asplit[v][k];[1]volume=3.5dB[q];[q][k]sidechaincompress=threshold=0.05:ratio=2.6:attack=5:release=150[s];[v][s]amix=inputs=2:normalize=0,volume=-1.0dB,alimiter=limit=0.82:level=0[o]','-map','[o]','mix.wav'],check=True)
print([l.strip() for l in sp.run(['ffmpeg','-nostdin','-i','mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1].splitlines() if 'I:' in l or 'Peak:' in l])
x=np.frombuffer(open('sfx.wav','rb').read()[44:],'<i2').reshape(-1,2).mean(1)/32768;v=np.frombuffer(open('vozb.wav','rb').read()[44:],'<i2')/32768.;db=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-6)
print(' '.join(f'{t:.1f}:{db(x[int(t*SR):int((t+.4)*SR)]):.0f}/{db(v[int(t*SR):int((t+.4)*SR)]):.0f}' for t in np.arange(0,25.2,.4)))
