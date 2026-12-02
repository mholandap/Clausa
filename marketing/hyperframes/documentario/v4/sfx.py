import numpy as np,wave,subprocess,sys
SR=48000;rng=np.random.default_rng(5)
def ler(f):
    a=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(a,np.int16).astype(float)/32768
voz=ler('voz2/final.wav')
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
voz=np.concatenate([voz,np.zeros(int(SR*2.6))])
mix=np.zeros(len(voz)+SR*2)
def put(s,t,g):
    i=int(t*SR)
    if i<0: s=s[-i:];i=0
    mix[i:i+len(s)]+=s[:len(mix)-i]*g
W,Bm,Br,C,K,P,S=whoosh(),boom(),brilho(),carimbo(),clique(),papel(),subida()
for t in [0.55,1.42,2.70,4.00,6.38,12.2,14.55,18.85,21.6,28.9,32.3,39.3,40.82,42.4,49.4,55.6,58.6,62.0,72.85,80.0,80.35,80.7,81.05]: put(W,t-0.15,0.22)
for t in [0.60,1.44,8.45,12.76,19.05,23.14,44.3,47.5,61.4,64.55,68.9,71.15,80.05]: put(Bm,t-0.02,0.30)
for t in [3.60,14.61,17.66,27.44,29.72,32.43,40.84,49.58,84.12]: put(Br,t-0.02,0.09)
for i in range(30): put(K,1.46+i*0.03,0.05)
put(K,7.0,0.3); put(K,64.7,0.3); put(C,42.55,0.4)
put(P,6.38,0.12); put(P,28.9,0.1); put(P,49.4,0.14); put(P,55.6,0.1)
put(S,70.5,0.12); put(Br,85.05,0.12); put(W,84.85,0.2)
out=np.clip(voz+mix[:len(voz)],-1,1)
with wave.open('mix.wav','wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok', len(out)/SR)
