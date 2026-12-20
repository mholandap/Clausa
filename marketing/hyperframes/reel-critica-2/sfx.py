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
voz=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voz.wav','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
N=int(38.19*SR);out=np.zeros(N);out[:len(voz)]=voz[:N]
def add(t,s,g):
    i=int(t*SR);j=min(N,i+len(s));out[i:j]+=s[:j-i]*g

for t in [4.66,22.09,29.52,33.0]: add(t-0.05,whoosh(),0.16)
for t in [1.35,12.6,13.8,15.0,17.0,19.4,19.75,20.1,29.9,31.3]+[26.9+i*.28 for i in range(1,7)]: add(t,pop(),0.10)
add(9.55,brilho(),0.09); add(26.6,brilho(),0.11); add(36.45,brilho(),0.11)
add(25.75,carimbo(),0.22); add(26.55,whoosh(0.5),0.12)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_f32le','audio.wav'],input=out.astype(np.float32).tobytes(),check=True)
