import numpy as np,wave,subprocess,sys
SR=48000;rng=np.random.default_rng(5)
def ler(f):
    a=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(a,np.int16).astype(float)/32768
voz=ler('hf3/reel.mp4')
import json
MAPA=json.load(open('mapa-inteiro.json'))
def RM(t):
    m=MAPA[0]
    for x in MAPA:
        if t>=x[0]: m=x
    return m[1]+max(0,t-m[0])*1.087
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
mix=np.zeros(len(voz)+SR*2)
def put(s,t,g,raw=False):
    t=t if raw else RM(t)
    i=int(t*SR)
    if i<0: s=s[-i:];i=0
    mix[i:i+len(s)]+=s[:len(mix)-i]*g
W,Bm,Br,C,K,P,R=whoosh(),boom(),brilho(),carimbo(),clique(),papel(),subida()
for t in [0.2,1.62,2.82,4.5,6.45,11.05,13.3,15.6,17.7,24.05,27.55,30.15,34.3,36.15,37.4,45.4,55.0,57.72,68.9,73.62,73.95,74.28,74.62]:
    put(W,t-0.15,0.22)
for t in [0.45,1.68,8.64,11.7,15.64,19.76,39.4,42.04,56.86,59.92,66.55,73.66]: put(Bm,t-0.02,0.30)
for t in [3.96,12.5,14.66,23.36,25.6,27.62,36.2,46.28,76.3]: put(Br,t-0.02,0.09)
put(C,34.95,0.35);put(C,37.58,0.4)
for i in range(30): put(K,1.66+i*0.03,0.05)
put(K,7.6,0.3);put(K,60.15,0.3)
put(P,6.45,0.12);put(P,45.4,0.14);put(P,30.15,0.08);put(P,24.05,0.08)
put(R,65.85,0.12)
put(Br,101.45,0.12,True);put(W,101.25,0.2,True)
out=np.clip(voz+mix[:len(voz)],-1,1)
with wave.open('mix-doc3.wav','wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok')
