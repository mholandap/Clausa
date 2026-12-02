import numpy as np,wave,subprocess,sys
SR=48000;rng=np.random.default_rng(5)
def ler(f):
    a=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(a,np.int16).astype(float)/32768
voz=ler('voz2.wav')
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
voz=np.concatenate([voz,np.zeros(int(SR*51.4)-len(voz))])[:int(SR*51.4)]
mix=np.zeros(len(voz)+SR*2)
OLD=[0,5.66,14.51,20.64,23.51,29.46,33.14,35.14,45.31];NEW=[0,6.1667,15.8333,22.5,25.6667,32.1667,36.2,38.4333,49.5333]
def put(s,t,g):
    t=float(np.interp(t,OLD,NEW));g=g*0.55
    i=int(t*SR)
    if i<0: s=s[-i:];i=0
    mix[i:i+len(s)]+=s[:len(mix)-i]*g
W,Bm,Br,K,P=whoosh(),boom(),brilho(),clique(),papel()
for t in [5.75,16.95,23.0,32.95,35.02]: put(W,t-0.12,0.24)
for t in [10.9,20.66,26.36,35.02,37.64]: put(W,t-0.34,0.16)
for t in [11.32,23.1,34.46,41.92,45.3]: put(Bm,t-0.02,0.30)
for t in [3.3,15.48,22.4,29.2,39.54,19.2,36.8]: put(Br,t-0.04,0.10)
for t in [6.3,6.9,7.86,8.46,9.1]: put(K,t,0.35)
for t in [2.82,12.15,14.51,26.36,29.46,31.45,37.64,42.62]: put(K,t,0.12)
out=np.clip(voz+mix[:len(voz)],-1,1)
with wave.open('mix2.wav','wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok')
