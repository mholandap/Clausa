import numpy as np,wave,subprocess
SR=48000;rng=np.random.default_rng(5)
def lpf(x,c):X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=1/(1+(f/c)**4);return np.fft.irfft(X,len(x))
def hpf(x,c):X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=1/(1+(c/np.maximum(f,1))**4);return np.fft.irfft(X,len(x))
def nrm(x):return x/(np.max(np.abs(x))+1e-9)
def whoosh(d=0.35):
    n=int(SR*d);t=np.arange(n)/SR;x=rng.standard_normal(n);env=np.sin(np.pi*t/d)**3
    return nrm((lpf(x,900)*(1-t/d)+hpf(lpf(x,5000),1500)*(t/d))*env)
def boom(d=0.9):
    n=int(SR*d);t=np.arange(n)/SR
    return nrm(np.sin(2*np.pi*(48+80*np.exp(-t*18))*t)*np.exp(-t*4.5)+0.35*lpf(rng.standard_normal(n),300)*np.exp(-t*9))
def brilho(d=0.8):
    n=int(SR*d);t=np.arange(n)/SR
    return nrm(sum(np.sin(2*np.pi*f*t)*np.exp(-t*(5+k)) for k,f in enumerate([1760,2637,3520]))*np.minimum(1,t/0.01))
def carimbo(d=0.4):
    n=int(SR*d);t=np.arange(n)/SR
    return nrm(np.sin(2*np.pi*(90+60*np.exp(-t*40))*t)*np.exp(-t*14)+0.6*lpf(rng.standard_normal(n),1800)*np.exp(-t*40))
def pop(d=0.12):
    n=int(SR*d);t=np.arange(n)/SR;return nrm(np.sin(2*np.pi*(700-2500*t)*t)*np.exp(-t*40))
voz=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','base.mkv','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.int16).astype(float)/32768
N=int(25.5*SR);out=np.zeros(N);out[:len(voz)]=voz[:N]
def add(t,s,g):
    i=int(t*SR);j=min(N,i+len(s));out[i:j]+=s[:j-i]*g
for t in [1.2,7.25,9.3,13.05,14.85,19.95,22.1]: add(t-0.05,whoosh(),0.16)
for t in [3.74,5.52,6.58,12.22,16.68,18.82]: add(t,pop(),0.10)   # palavras-chave
add(7.52,boom(),0.30); add(14.22,boom(),0.30); add(9.96,carimbo(),0.22); add(22.9,carimbo(),0.18)
add(14.4,brilho(),0.10); add(23.48,brilho(),0.10); add(23.9,whoosh(0.5),0.14); add(24.05,brilho(),0.12)
out=np.clip(out,-1,1)
with wave.open('audio.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes())
