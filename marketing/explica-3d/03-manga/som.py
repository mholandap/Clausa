import numpy as np,wave
R=48000;D=48;x=np.zeros(R*D);g=np.random.default_rng(3)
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
def baque(t,v=.5):ad(t,tq(72,.6,8)+.45*ru(.6,150,1400)*env(.6,12),v)

def toc(t,v=.3):ad(t,tq(210,.12,34)+.35*tq(620,.12,50)+.25*ru(.12,300,2200)*env(.12,60),v)
def folha(t,d,v):ad(t,ru(d,2200,9000)*(.5+.5*np.sin(2*np.pi*15*np.arange(int(R*d))/R))*np.sin(np.pi*np.arange(int(R*d))/int(R*d)),v)
def range_(t,d,a,b,v):
    q=np.arange(int(R*d))/R;p=2*np.pi*np.cumsum(a+(b-a)*q/d+18*np.sin(q*31))/R;ad(t,(np.sign(np.sin(p))*.25+np.sin(p*2)*.2)*np.sin(np.pi*q/d),v)
wh(.36,.6,.16);toc(1.0,.75);toc(1.33,.3);toc(1.55,.16)
for t in(1.25,3.35,4.75,7.75,11.9,15.2,17,24.3,28.5,31.85,34.6,42.25,43.5,44.8):pop(t)
sino(3.4,(392,370),.13,.16);wh(3.25,.4,.13);wh(9.3,.5,.12);wh(11.2,.35,.18);sino(11.95,(330,311,294),.12,.13)
ad(14.12,tq(1318,.7,5)+.5*tq(2637,.7,7),.16)
for k in range(9):folha(14.95+k*.19,.2,.11)
for k in range(11):
    if k%3==1:ad(16.95+k*.17+.37,tq(520,.16,26)+.5*tq(1330,.16,40),.42)
    else:toc(16.95+k*.17+.7,.36)
folha(16.9,1.2,.09)
for k in range(3):ad(19.75+k*.36,tq(300,.08,45),.16)
# noite: vento e mangas caindo
n=int(R*2.75);q=np.arange(n)/R;ad(21.1,ru(2.75,120,900)*(.6+.4*np.sin(q*5.2))*np.sin(np.pi*q/2.75)**.6,.42);folha(21.4,2.2,.12)
rnd=lambda i:(np.sin(i*127.1+3.7)*43758.5)%1
for k in range(0,30,2):toc(21.35+rnd(k+.2)*1.75+.74,.2+.12*rnd(k))
for t in(23.75,24.1,24.42):ad(t,np.sin(2*np.pi*(620+260*np.sin(np.arange(int(R*.22))/R*28))*np.arange(int(R*.22))/R)*np.sin(np.pi*np.arange(int(R*.22))/int(R*.22)),.05)
sino(24.3,(523,659,784),.11)
for t in(26.3,27.1,28.05,29.0,29.6):ad(t,tq(1450,.12,30)+.6*tq(2210,.12,34),.07)
range_(26.25,.5,240,310,.10);sino(28.5,(330,294),.11,.15)
for k in range(5):ad(30.05+k*.33,tq(65,.3,12),.32)
for k in range(30):ad(31.85+k*.05,tq(523*2**([0,2,4,7,9][k%5]/12+k//5/6),.18,20),.075)
sino(31.85,(523,659,784,1047),.13);sino(34.7,(659,988),.13)
for k in range(7):ad(36.2+k*.35,tq(120,.1,40)+.3*ru(.1,400,1800)*env(.1,50),.2)
for k in range(4):ad(36.3+k*.62,tq(980,.14,24),.06)
sino(37.9,(294,262,220),.11,.2)
ad(39.3,ru(.45,500,2600)*(.5+.5*np.sin(2*np.pi*27*np.arange(int(R*.45))/R)),.08);sino(39.95,(659,784),.09)
ad(41.0,ru(.4,500,2600)*(.5+.5*np.sin(2*np.pi*27*np.arange(int(R*.4))/R)),.06)
for t in(42.2,42.34):ad(t,tq(2100,.07,70)+.5*tq(900,.07,60),.24)
range_(42.55,.5,170,330,.17);wh(42.6,.4,.16);sino(42.72,(220,208),.2,.1);sino(44.9,(523,659,784),.1);wh(47.2,.45,.12)
for t in(4.6,8.4,13.4,25.3,27.6,33,45.6):
    for k in range(3):
        q=np.arange(int(R*.07))/R;ad(t+k*.11,np.sin(2*np.pi*(3100*q+6500*q*q))*np.sin(np.pi*q/.07),.025)
x+=ru(D,200,900)*.005
x=np.tanh(x*1.6);x*=.7/np.abs(x).max()
w=wave.open('som.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
