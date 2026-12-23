# Põe uma fala gravada perto do microfone dentro da mesma sala do vídeo (eco, timbre e ruído de fundo medidos no vídeo)
import numpy as np
from med import le,env,SR
BD=np.geomspace(110,9000,14)
def ri(seco=1.0,molhado=1.0,seed=3):
    R=np.random.default_rng(seed);n=int(.75*SR);t=np.arange(n)/SR;h=np.zeros(n)
    f=np.fft.rfftfreq(n,1/SR)
    for lo,hi,rt,g in((90,350,.50,.9),(350,1200,.50,1),(1200,3500,.45,.8),(3500,9000,.36,.5)):
        w=np.fft.irfft(np.fft.rfft(R.normal(0,1,n))*np.exp(-(np.maximum(0,np.log(np.maximum(f,1)/hi))*6)**2-(np.maximum(0,np.log(lo/np.maximum(f,1)))*6)**2),n);h+=g*w/np.sqrt((w**2).mean())*10**(-3*t/rt)*(1-np.exp(-t/.006))
    h/=np.sqrt((h**2).sum());h*=molhado*.8
    for ms,g in((4.1,.42),(7.3,-.30),(11.9,.30),(17.2,.24),(23.8,-.20),(31.5,.16)):h[int(ms*SR/1000)]+=g*molhado
    h[0]+=seco;return h
def ltas(x):
    q=4096;fr=np.array([np.abs(np.fft.rfft(x[i:i+q]*np.hanning(q)))**2 for i in range(0,len(x)-q,q//2)]);e=fr.sum(1);S=fr[e>np.quantile(e,.4)].mean(0);f=np.fft.rfftfreq(q,1/SR);return np.array([10*np.log10(S[(f>=b/1.3)&(f<=b*1.3)].mean()+1e-12) for b in BD])
def ambiente(y,ref,molhado=1.,lim=4):
    y=np.concatenate([y,np.zeros(int(.7*SR))]);h=ri(1,molhado);n=len(y)+len(h);y=np.fft.irfft(np.fft.rfft(y,n)*np.fft.rfft(h,n),n)[:len(y)]
    g=ltas(ref)-ltas(y);med=np.median(g);g=np.clip(np.convolve(np.pad(g-med,1,'edge'),[.25,.5,.25],'valid')*.7,-lim,lim)
    f=np.fft.rfftfreq(len(y),1/SR);y=np.fft.irfft(np.fft.rfft(y)*10**(np.interp(np.log(np.maximum(f,1)),np.log(BD),g)/20),len(y))
    v=lambda x:np.sqrt(np.mean(np.sort(x**2)[-int(.6*SR):]));k=int(.9*SR);return y*np.sqrt(np.mean(np.sort(ref**2)[-int(len(ref)*.45):]))/v(y),g
def ruido(ref,n,seed=9):   # mesmo chiado do quarto
    q=2048;fr=np.array([np.abs(np.fft.rfft(ref[i:i+q]*np.hanning(q)))**2 for i in range(0,len(ref)-q,q//2)]);e=fr.sum(1);S=np.sqrt(fr[e<=np.quantile(e,.05)].mean(0));x=np.random.default_rng(seed).normal(0,1,n);f=np.fft.rfftfreq(n,1/SR);x=np.fft.irfft(np.fft.rfft(x)*np.interp(f,np.fft.rfftfreq(q,1/SR),S),n);return x*np.sqrt((ref**2).reshape(-1)[:len(ref)//480*480].reshape(-1,480).mean(1)[np.argsort((ref**2)[:len(ref)//480*480].reshape(-1,480).mean(1))[:max(1,len(ref)//9600)]].mean())/x.std()
if __name__=='__main__':
    ref=np.concatenate([le('0432.wav',a,b) for a,b in((7.56,2.66),(10.74,3.08),(14.22,2.44))]);y=le('../audio/a.wav',.93,1.12)
    def queda(x):   # quanto cai 60, 120, 200 ms depois do fim da última sílaba forte
        e=env(x,150,6000);e=np.convolve(e,np.ones(3)/3,'same');p=e.max();i=max(j for j in range(len(e)-45) if e[j]>p-9);return [round(e[i]-e[i+k]) for k in(12,24,40)]
    for a,b in((8.38,2.3),(12.4,1.9),(14.22,1.3),(15.2,1.9)):print('video',queda(le('0432.wav',a,b)))
    for m in(0,.5,.8,1.1,1.5):
        z,g=ambiente(y,ref,m);z=z+ruido(ref,len(z));q=lambda x:np.round(np.percentile(env(x,80,20000)[:200],[10,50,95]))
        print(m,queda(z),q(z),g.round(1))
    print('ref',[np.round(np.percentile(env(le('0432.wav',a,1),80,20000),[10,50,95])) for a in(8.4,12.6,14.3,15.3)])
