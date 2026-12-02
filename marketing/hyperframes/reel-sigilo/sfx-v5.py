import numpy as np,wave,subprocess,sys
SR=48000;rng=np.random.default_rng(5)
def ler(f):
    a=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(a,np.int16).astype(float)/32768
voz=ler('v5/voz.wav')
import json
MAPA=[[0,0,0]]
def RM(t):
    m=MAPA[0]
    for x in MAPA:
        if t>=x[0]: m=x
    return t
def lpf(x,cut):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=1/(1+(f/cut)**4);return np.fft.irfft(X,len(x))
def hpf(x,cut):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=1/(1+(cut/np.maximum(f,1))**4);return np.fft.irfft(X,len(x))
def nrm(x): return x/(np.max(np.abs(x))+1e-9)
def whoosh(d=0.35):
    n=int(SR*d);t=np.arange(n)/SR;x=rng.standard_normal(n);env=np.sin(np.pi*t/d)**3
    lo=lpf(x,900);hi=hpf(lpf(x,5000),1500);mix=lo*(1-t/d)+hi*(t/d);return nrm(mix*env)
def boom(d=0.9):
    n=int(SR*d);t=np.arange(n)/SR
    y=np.sin(2*np.pi*(48+80*np.exp(-t*18))*t)*np.exp(-t*4.5)+0.35*lpf(rng.standard_normal(n),300)*np.exp(-t*9)
    return nrm(y)
def brilho(d=0.8):
    n=int(SR*d);t=np.arange(n)/SR
    y=sum(np.sin(2*np.pi*f*t)*np.exp(-t*(5+k)) for k,f in enumerate([1760,2637,3520]))*np.minimum(1,t/0.01)
    return nrm(y)
def carimbo(d=0.4):
    n=int(SR*d);t=np.arange(n)/SR
    y=np.sin(2*np.pi*(90+60*np.exp(-t*40))*t)*np.exp(-t*14)+0.6*lpf(rng.standard_normal(n),1800)*np.exp(-t*40)
    return nrm(y)
def clique(d=0.05):
    n=int(SR*d);t=np.arange(n)/SR;return nrm(hpf(rng.standard_normal(n),2000)*np.exp(-t*160))
def papel(d=0.7):
    n=int(SR*d);t=np.arange(n)/SR;x=hpf(lpf(rng.standard_normal(n),7000),800)
    return nrm(x*(0.4+0.6*np.abs(np.sin(2*np.pi*7*t)))*np.sin(np.pi*t/d))
def subida(d=0.7):
    n=int(SR*d);t=np.arange(n)/SR;x=rng.standard_normal(n)
    y=np.array([0.0]*n);y=hpf(lpf(x,800+6000*(t/d)**2 if False else 4000),300)*(t/d)**2
    return nrm(y+0.3*np.sin(2*np.pi*(200+500*(t/d))*t)*(t/d)**2)
voz=np.concatenate([voz,np.zeros(max(0,int(SR*54.0)-len(voz)))])[:int(SR*54.0)]
mix=np.zeros(len(voz)+SR*2)
def put(s,t,g):
    i=int(t*SR);g=g*0.55
    if i<0: s=s[-i:];i=0
    mix[i:i+len(s)]+=s[:len(mix)-i]*g
W,Bm,Br,K=whoosh(),boom(),brilho(),clique()
for t in [6.266699999999999, 15.4733, 34.4733, 40.966]: put(W,t-0.12,0.24)
for t in [11.78, 28.3333, 43.83]: put(W,t-0.34,0.16)
for t in [12.28, 40.3, 48.44, 52.2]: put(Bm,t-0.02,0.30)
for t in [3.54, 45.88, 17.78, 21.98, 25.7, 26.74, 42.9]: put(Br,t-0.04,0.10)
for t in [6.88, 7.52, 8.56, 9.22, 9.96]: put(K,t-0.05,0.35)
for t in [6.1667, 28.3333, 41.1]: put(K,t,0.12)
out=np.clip(voz+mix[:len(voz)],-1,1)
with wave.open('v5/mix.wav','wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok')
