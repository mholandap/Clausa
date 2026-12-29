import numpy as np,wave
R=48000;D=64;x=np.zeros(R*D);g=np.random.default_rng(3)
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
# colher de pedreiro, estouro da parede
for k in range(2):ad(.05+k*.2,ru(.14,1200,5000)*env(.14,22),.1)
wh(.2,.5,.3);baque(.42,.7)
for k in range(26):ad(.45+k*.03,tq(g.uniform(500,1500),.07,70)+.6*ru(.07,900,5000)*env(.07,60),.12)
sino(2.5,(330,294,247),.13,.17);pop(2.9);pop(5.3,500)
for t in(8.2,8.9,12,17,21.1,24,26,28.5,31.7,38.9,42,44.6,46.8,49.2,50.6,52.8,55.9,58.4,60.6):pop(t)
wh(7,.9,.16)
for k in range(20):ad(11.78+k*.075,tq(420*2**(k%10/12*1.0),.09,40),.1)
sino(14.5,(659,784,988),.13,.08)
for k in range(12):ad(17+k*.12,tq(2600,.02,150),.06)
sino(20.9,(523,659,784,1047));moedas(23.4);moedas(24.6);ad(26,tq(196,.6,6)+.5*tq(185,.6,6),.22)
wh(28.1,.9,.25);baque(28.55,.5);ad(28.9,tq(98,1,3.5)+.5*tq(104,1,3.5),.26)
sino(32,(440,554,659),.1)
for a,b in((33.5,.4),(34,.5),(35.3,.7),(36,1.8)):ad(a,ru(b,1800,7000)*(.55+.45*np.sin(2*np.pi*17*np.arange(int(R*b))/R)),.1)
for t in(33.9,34.5,36):ad(t,tq(1300,.1,30),.12)
for k in range(9):ad(38.7+k*.31,ru(.12,300,1500)*env(.12,25),.12)
# trovão e derrubada
ad(42.05,ru(2.2,40,420)*env(2.2,1.6),.6);baque(42.2,.95)
for k in range(48):ad(42.25+k*.035,tq(g.uniform(160,700),.1,42)+.7*ru(.1,300,3500)*env(.1,45),.17*(1-k/70))
for D0 in(44,45):
    for k in range(18):ad(D0+k*.036+.15,tq(g.uniform(2500,3600),.13,35),.07)
sino(45.2,(330,311,294,262),.12,.16)
sino(46.5,(523,659,784),.12);ad(50.2,tq(170,.15,30)+.4*tq(900,.15,50),.3);ad(50.36,tq(190,.15,30)+.4*tq(980,.15,50),.3);wh(50.6,.9,.14);sino(53.4,(523,659,784,1047),.11)
ad(56.2,tq(900,.05,50),.15);ad(57.0,tq(130,.25,18),.5);ad(57.4,tq(150,.2,22),.22);ad(57.75,tq(165,.15,26),.12)
sino(58.4,(392,494),.12,.18);sino(60.4,(523,659,784),.1);wh(63.3,.6,.14)
# ambiente: vento leve, chuva, passarinhos de dia
x+=ru(D,200,900)*.005;a,b=int(tempo.real(38.4)*R),int(tempo.real(46.4)*R);c=ru((b-a)/R,900,9000)[:b-a];x[a:a+len(c)]+=c*.055*np.minimum(1,np.minimum(np.arange(len(c)),np.arange(len(c))[::-1])/2400)
for t in(1.4,6.4,9.2,13,19,22.4,55.7,59.4,61.8):
    for k in range(3):
        q=np.arange(int(R*.07))/R;ad(t+k*.11,np.sin(2*np.pi*(3100*q+6500*q*q))*np.sin(np.pi*q/.07),.025)
x=np.tanh(x*1.6);x*=.7/np.abs(x).max()
w=wave.open('som.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
