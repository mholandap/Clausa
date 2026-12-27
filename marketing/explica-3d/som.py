import numpy as np,wave
R=48000;D=16;x=np.zeros(R*D);g=np.random.default_rng(3)
def ad(t,w,v):
    i=int(t*R);w=w[:len(x)-i];x[i:i+len(w)]+=w*v
def tq(f,d,q=60):
    t=np.arange(int(R*d))/R;return np.sin(2*np.pi*f*t)*np.exp(-t*q)
def ru(d,a,b):
    n=int(R*d);w=np.fft.rfft(g.standard_normal(n));f=np.fft.rfftfreq(n,1/R);w[(f<a)|(f>b)]=0;w=np.fft.irfft(w,n);return w/np.abs(w).max()
for k in range(95):
    n=int(R*.06);ad(.12+k*.0195,tq(g.uniform(900,1900),.06,90)+.5*ru(.06,1500,6000)*np.exp(-np.arange(n)/R*120),g.uniform(.05,.13))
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
x+=ru(D,200,900)*.006;x=np.tanh(x*1.6);x*=.7/np.abs(x).max()
w=wave.open('som.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
