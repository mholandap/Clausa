import numpy as np,wave
R=48000;D=58;x=np.zeros(R*D);g=np.random.default_rng(3)
def ad(t,w,v):
    i=int(t*R)
    if i>=len(x):return
    w=w[:len(x)-i];x[i:i+len(w)]+=w*v
def tq(f,d,q=60):
    t=np.arange(int(R*d))/R;return np.sin(2*np.pi*f*t)*np.exp(-t*q)
def ru(d,a,b):
    n=int(R*d);w=np.fft.rfft(g.standard_normal(n));f=np.fft.rfftfreq(n,1/R);w[(f<a)|(f>b)]=0;w=np.fft.irfft(w,n);return w/np.abs(w).max()
def tijolos(t0,v=1,n=95,p=.0195):
    for k in range(n):
        m=int(R*.06);ad(t0+k*p,tq(g.uniform(900,1900),.06,90)+.5*ru(.06,1500,6000)*np.exp(-np.arange(m)/R*120),v*g.uniform(.05,.13))
def wh(t,d,v):
    w=ru(d,300,3500);n=len(w);ad(t,w*np.sin(np.pi*np.arange(n)/n)**2,v)
def pop(t,f=620,v=.22):
    q=np.arange(int(R*.14))/R;ad(t,np.sin(2*np.pi*(f*q+1500*q*q))*np.exp(-q*28),v)
def moedas(t):
    for k in range(20):ad(t+.7+k*.055,tq(g.uniform(2500,3600),.16,30)+.5*tq(g.uniform(5000,6500),.16,45),.07)
def sino(t,fs,v=.13,p=.09):
    for k,f in enumerate(fs):ad(t+k*p,tq(f,.6,7)+.3*tq(2*f,.6,11),v)

def env(d,k):return np.exp(-np.arange(int(R*d))/R*k)
rnd_=lambda i:(np.sin(i*127.1+3.7)*43758.5)%1
def baque(t,v=.5):ad(t,tq(72,.6,8)+.45*ru(.6,150,1400)*env(.6,12),v)

def toc(t,v=.3):ad(t,tq(210,.12,34)+.35*tq(620,.12,50)+.25*ru(.12,300,2200)*env(.12,60),v)
def folha(t,d,v):ad(t,ru(d,2200,9000)*(.5+.5*np.sin(2*np.pi*15*np.arange(int(R*d))/R))*np.sin(np.pi*np.arange(int(R*d))/int(R*d)),v)
def range_(t,d,a,b,v):
    q=np.arange(int(R*d))/R;p=2*np.pi*np.cumsum(a+(b-a)*q/d+18*np.sin(q*31))/R;ad(t,(np.sign(np.sin(p))*.25+np.sin(p*2)*.2)*np.sin(np.pi*q/d),v)
def chave_(t):
    for k in range(4):ad(t+k*.07,tq(g.uniform(2300,3900),.12,35),.09)
import json,re
K=json.loads(re.sub(r'(\w+):',r'"\1":',re.search(r'\{.*\}',open('ancora.js').read()).group()))
for a in 'A2 A3 B C D D2 E F G G2 H H3 I J J2'.split():wh(K[a]-.2,.62,.17)
def sobe(t):sino(t,(523,659,784),.10,.07)
def desce(t):sino(t,(392,330,262),.13,.1);ad(t,tq(110,.3,12),.25)
for a,d in(('B3',0),('C2',.3),('D3',0),('F',0),('H2',.2),('H3',1.3)):sobe(K[a]+d)
for a,d in(('A2',.6),('E2',0),('G3',0)):desce(K[a]+d)
for a,d in(('A2',.5),('A3',.35),('B',.5),('B2',.1),('C2',0),('D2',.5),('D3',.1),('E2',.3),('F2',.1),('G1',.35),('G3',.05),('H',.5),('H2',.05),('H3',.4),('J',.6),('J2',.35)):pop(K[a]+d,v=.15)
chave_(K['A1']+.3);chave_(K['A1']+.7)
for k in range(6):ad(K['A2']+.2+k*.27,tq(150,.07,45)+.2*ru(.07,600,2500)*env(.07,60),.13)
ad(K['B2']-.08,tq(300,.12,20)+.6*ru(.12,800,6000)*env(.12,35),.45);sino(K['B2']+.05,(784,988,1175,1568),.09,.06)
ad(K['B3'],tq(1700,.08,60)+.7*tq(620,.08,50),.32);ad(K['B3']+.09,tq(420,.1,45),.3)
def moe_(t,n=6,v=.08):
    for k in range(n):ad(t+k*.06,tq(g.uniform(2500,3600),.16,30),v)
for i in range(3):
    t=K['C']+.35+i*(K['C2']-K['C']-.2)/3+.32;baque(t,.3);moe_(t,4,.05)
baque(K['C2']+1.0,.35);ad(K['C2']+1.0,tq(160,.35,9)+.6*np.sign(tq(155,.35,9)),.15)
for i in range(14):
    t=K['D2']+.5+i*(K['E']-K['D2']-1.2)/14+.43;ad(t,tq(2100+i*90,.18,26)+.5*tq(3300+i*120,.18,34),.12)
q_=np.arange(int(R*1.6))/R;ad(K['D3']-.1,np.sin(2*np.pi*np.cumsum(180+150*q_)/R)*np.sin(np.pi*q_/1.6),.09)
folha(K['F']+.08,.38,.4);folha(K['F']+.55,.6,.08)
range_(K['G1']-.05,.25,260,180,.14);baque(K['G1']+.42,.95);toc(K['G1']+.44,.7)
q_=np.arange(int(R*.5))/R
for d,f in((.62,1500),(1.0,1250)):
    q_=np.arange(int(R*.28))/R;ad(K['G1']+d,np.sin(2*np.pi*(f*q_+350*np.sin(2*np.pi*3*q_)/9))*np.sin(np.pi*q_/.28),.06)
folha(K['G2']+.15,.3,.14)
n=int((K['H3']-K['H2'])*2.6)
for k in range(n):t=K['H2']+k/2.6;ad(t,ru(.05,2000,9000)*env(.05,70),.3);ad(t+.06,ru(.05,1200,6000)*env(.05,80),.2);ad(t+.02,tq(3800,.3,14),.03)
folha(K['H3']+.1,.35,.14)
for i in range(3):ad(K['H3']+.78+i*.35,tq(880+i*180,.15,22)+.4*tq(1760+i*360,.15,30),.17)
sino(K['I2']+.05,(523,659,784,1047,1319),.16,.075);moe_(K['I2']+.5,14,.08);ad(K['I2'],ru(.5,900,7000)*env(.5,9),.16)
# vizinho: batidão próprio
t=K['J']+.15;k=0
while t<K['J2']-.05:
    ad(t,np.sin(2*np.pi*(52*np.arange(int(R*.2))/R+7*(1-np.exp(-np.arange(int(R*.2))/R*30))))*env(.2,13),.42);ad(t+.143,ru(.05,5000,11000)*env(.05,70),.07)
    ad(t+.07,np.tanh(3*tq([110,110,131,98][k//2%4],.13,9)),.07);t+=.2856;k+=1
wh(K['FIM']-.6,.45,.12)
x+=ru(D,200,900)*.005
x=np.tanh(x*1.6);x*=.7/np.abs(x).max()
w=wave.open('som.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
