import numpy as np,wave
R=48000;D=65;x=np.zeros(R*D);g=np.random.default_rng(3)
import tempo
def ad(t,w,v):
    i=int(tempo.real(t)*R)
    if i>=len(x):return
    w=w[:len(x)-i];x[i:i+len(w)]+=w*v
def tq(f,d,q=60):
    t=np.arange(int(R*d))/R;return np.sin(2*np.pi*f*t)*np.exp(-t*q)
def ru(d,a,b):
    n=int(R*d);w=np.fft.rfft(g.standard_normal(n));f=np.fft.rfftfreq(n,1/R);w[(f<a)|(f>b)]=0;w=np.fft.irfft(w,n);return w/np.abs(w).max()
def tijolos(t0,v=1,n=95,p=.0195):
    for k in range(n):
        m=int(R*.06);ad(t0+k*p,tq(g.uniform(900,1900),.06,90)+.5*ru(.06,1500,6000)*np.exp(-np.arange(m)/R*120),v*g.uniform(.05,.13))
tijolos(.12)
def wh(t,d,v):
    w=ru(d,300,3500);n=len(w);ad(t,w*np.sin(np.pi*np.arange(n)/n)**2,v)
wh(1.8,.7,.14)
for k in range(9):ad(2.05+k*.045,tq(420+k*25,.12,40),.14)
wh(2.5,.8,.2);ad(3.3,tq(85,.5,9)+.3*tq(170,.5,14),.5)
def pop(t,f=620,v=.22):
    q=np.arange(int(R*.14))/R;ad(t,np.sin(2*np.pi*(f*q+1500*q*q))*np.exp(-q*28),v)
for t in(.2,4,5.85,8.1,10.6):pop(t)
wh(5.4,1.8,.16);wh(9.8,1.6,.14)
for k in range(8):ad(10.5+k*.19,tq(150,.09,45),.25)
for k,f in enumerate((392,370,349,330)):ad(12.1+k*.2,tq(f,.35,8)+.3*tq(2*f,.35,12),.16)
def moedas(t):
    for k in range(20):ad(t+.7+k*.055,tq(g.uniform(2500,3600),.16,30)+.5*tq(g.uniform(5000,6500),.16,45),.07)
for t in(18.5,32.2,48):moedas(t)
def sino(t,fs,v=.13,p=.09):
    for k,f in enumerate(fs):ad(t+k*p,tq(f,.6,7)+.3*tq(2*f,.6,11),v)
for t in(15.6,20.7,22.2,24,26.2,29.1,34.5,42.4,43.6,46.5,50.3,53.2,55.1,57,60.3,63.2):pop(t)
wh(20.4,1.5,.15);ad(24.15,tq(70,.5,8),.5);wh(24.05,.6,.12);wh(26.4,1.6,.14)
sino(29.1,(523,659,784,1047));wh(33.9,1.6,.13);ad(34.5,tq(98,.9,4)+.5*tq(104,.9,4),.3)
wh(36.7,1,.3);ad(37.7,tq(75,.5,9)+.3*ru(.5,200,1500)*np.exp(-np.arange(int(R*.5))/R*18),.55)
sino(38.9,(330,294,262,220),.13,.2)
tijolos(41.0,.8,95,.0275);wh(43.6,.9,.13)
for k in range(9):ad(43.85+k*.065,tq(420+k*25,.12,40),.11)
wh(44.5,1,.16);ad(45.6,tq(85,.5,9),.4)
for k in range(60):ad(50.25+k*.02,tq(1900-k*18,.05,90),.07)
wh(50.1,1.4,.2);wh(53.1,.6,.12)
for k in range(3):ad(55.1+k*.6,tq(880,.2,20),.14)
for k in range(4):ad(57.35+k*.18,tq(180,.15,30)+.3*tq(900,.15,50),.3)
for k in range(4):ad(57.9+k*.28,tq(600+k*90,.2,18),.08)
ad(61.0,tq(65,.6,8)+.25*ru(.6,150,1200)*np.exp(-np.arange(int(R*.6))/R*14),.5);wh(65.2,1.2,.13)
x+=ru(D,200,900)*.006;x=np.tanh(x*1.6);x*=.7/np.abs(x).max()
w=wave.open('som.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
