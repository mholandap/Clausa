import numpy as np,wave,subprocess,sys
SR=48000;rng=np.random.default_rng(5)
def ler(f):
    a=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(a,np.int16).astype(float)/32768
voz=ler('voz.wav')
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
voz=np.concatenate([voz,np.zeros(max(0,int(SR*98)-len(voz)))])[:int(SR*98)]
mix=np.zeros(len(voz)+SR*2)
def put(s,t,g):
    i=int(t*SR)
    if i<0: s=s[-i:];i=0
    mix[i:i+len(s)]+=s[:len(mix)-i]*g
W,Bm,Br,C,K,P,S=whoosh(),boom(),brilho(),carimbo(),clique(),papel(),subida()
for t in [1.39,3.41,6.0,8.0,13.6,16.6,20.4,22.9,25.45,28.5,33.1,34.7,36.1,41.2,46.1,48.3,49.1,50.2,52.9,55.7,58.7,64.0,65.5,69.2,73.1,81.0,88.9,89.3,89.7,90.1,90.5]: put(W,t-0.15,0.2)
for t in [0.37,1.39,12.11,17.3,25.58,30.1,51.73,54.29,67.85,71.75,76.53,80.28,89.03]: put(Bm,t-0.02,0.28)
for t in [4.49,18.58,21.02,24.06,34.82,38.31,41.31,48.32,57.17,94.53]: put(Br,t-0.02,0.08)
for i in range(30): put(K,1.41+i*0.03,0.05)
put(K,9.63,0.25); put(K,71.9,0.25); put(C,49.2,0.4)
put(P,8.0,0.12); put(P,36.1,0.1); put(P,55.7,0.14); put(P,64.0,0.1)
put(S,78.4,0.12); put(Br,95.85,0.12); put(W,95.65,0.2)
out=np.clip(voz+mix[:len(voz)],-1,1)
with wave.open('mix.wav','wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok', len(out)/SR)
