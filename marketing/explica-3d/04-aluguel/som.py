import numpy as np,wave
R=48000;D=59;x=np.zeros(R*D);g=np.random.default_rng(3)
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
def ding(t,f,v=.3):ad(t,tq(f,1.1,4)+.5*tq(f*2.01,1.1,6)+.2*tq(f*3.02,1.1,9),v)
def chave_(t):
    for k in range(4):ad(t+k*.07,tq(g.uniform(2300,3900),.12,35),.09)
for i,t in enumerate((.15,.4,.65,.85,1.05,1.25,1.5)):pop(t,520+i*70,.24)
wh(2.05,.4,.14);sino(2.12,(523,659,784),.11);sino(3.0,(392,494),.08)
for t in(3.2,4.55,5.8,7.85,13.9,16.5,20.3,21.1,22.95,24,25,27.4,28.9,31.1,32.9,34.9,36.1,38.8,41,43.2,44.8,47.6,50.2,54,55.45):pop(t,v=.18)
for k in range(3):ad(4.45+k*.35,tq(95,.12,30)+.3*ru(.12,300,1500)*env(.12,50),.22)
chave_(5.0);chave_(6.0);sino(5.85,(330,311),.10,.16)
for k in range(5):ad(7.3+k*.71,ru(.12,1500,7000)*env(.12,40),.09)
chave_(10.3);ad(10.55,tq(1700,.08,60)+.6*tq(700,.08,60),.22);ad(11.05,tq(2100,.07,70)+.5*tq(900,.07,60),.3);ad(11.33,tq(1500,.1,60)+.8*tq(420,.1,50),.4)
range_(11.8,.55,150,290,.13);wh(12.4,.25,.25);baque(12.55,.6);sino(12.6,(440,415),.14,.12)
for k in range(26):ad(12.75+rnd_(k)*.75,tq(700+900*rnd_(k+.4),.05,90),.09)
chave_(14.0);chave_(14.7);sino(16.45,(294,277,262),.10,.14)
for k in range(3):ad(16.7+k*.66,ru(.12,1500,7000)*env(.12,40),.08)
q_=np.arange(int(R*.42))/R;ad(18.95,ru(.42,400,5000)*(np.sin(2*np.pi*(900*q_-900*q_*q_)))*np.sin(np.pi*q_/.42),.34)
wh(19.25,.3,.16);chave_(20.15);sino(21.15,(523,659,784,1047),.12)
q_=np.arange(int(R*1.0))/R;ad(22.8,np.sin(2*np.pi*np.cumsum(760+240*np.sin(2*np.pi*2.6*q_))/R)*np.sin(np.pi*q_)**.4,.11)
wh(23.95,.25,.2);baque(24.2,.8);toc(24.2,.7)
sino(24.95,(784,988,1175),.08);
for k in range(3):ad(24.95+k*.25,tq(95,.1,35),.2)
ding(25.75,196,.42);baque(25.75,.4);wh(25.8,.6,.2)
wh(26.95,.35,.16);baque(27.3,.85);sino(27.45,(523,784),.1)
n=int(R*1.9);ad(28.33,ru(1.9,900,8000)*np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/(R*.12)),.09);sino(28.5,(294,262,220),.1,.25)
folha(30.5,.4,.12);folha(31.6,.3,.09);range_(32.5,.45,220,300,.10)
wh(34.2,.35,.16);toc(34.5,.35)
for k in range(12):ad(34.7+k*.17,tq(1900,.03,140),.13)
ding(36.1,784,.16);folha(36.15,.25,.14);wh(37.6,.35,.18);baque(37.95,.6);toc(37.95,.5)
for k in range(6):ad(38.7+k*.18,tq(110,.1,40)+.3*ru(.1,400,1800)*env(.1,50),.16)
wh(40.75,.3,.14);ad(41.05,ru(.09,300,3000)*env(.09,45)+tq(180,.09,40),.4);ding(41.15,784,.12)
n=int(R*2.3);ad(42.35,tq(82,2.3,.8)+.6*tq(87,2.3,.8),.12)
for k in range(9):ad(42.5+k*.24,tq(g.uniform(900,1600),.05,80),.045)
for k in range(5):toc(42.7+k*.4,.2)
range_(43.6,.5,190,260,.1);q_=np.arange(int(R*1.7))/R;ad(44.65,np.sin(2*np.pi*np.cumsum(700+260*np.sign(np.sin(2*np.pi*2.6*q_)))/R)*np.sin(np.pi*q_/1.7)**.4,.1)
sino(46.5,(440,554,659),.09);chave_(47.6);chave_(48.3)
ding(50.0,784,.42);ding(50.32,622,.42);range_(50.5,.3,230,320,.08);sino(51.1,(523,659,784),.11)
for k in range(5):ad(52.0+k*.24,tq(105,.1,40)+.3*ru(.1,400,1800)*env(.1,50),.2)
moe_=lambda t:[ad(t+k*.06,tq(g.uniform(2500,3600),.16,30),.08) for k in range(6)]
moe_(53.4);moe_(54.5);sino(54.0,(330,311,294),.12,.13);sino(55.3,(523,659,784),.1);wh(57.8,.45,.12)
for t in(3.3,20.6,34.6,39.3,52.4):
    for k in range(3):
        q=np.arange(int(R*.07))/R;ad(t+k*.11,np.sin(2*np.pi*(3100*q+6500*q*q))*np.sin(np.pi*q/.07),.025)
x+=ru(D,200,900)*.005
x=np.tanh(x*1.6);x*=.7/np.abs(x).max()
w=wave.open('som.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
