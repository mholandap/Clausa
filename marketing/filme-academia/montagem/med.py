import numpy as np,subprocess as sp
SR=48000
def le(f,ss=0,t=99):return np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-t',str(t),'-i',f,'-f','s16le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<i2').astype(float)/32768
def env(x,lo,hi,h=240):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X[(f<lo)|(f>hi)]=0;y=np.fft.irfft(X,len(x))**2;n=len(y)//h;return 10*np.log10(y[:n*h].reshape(n,h).mean(1)+1e-12)
def quedas(x,lo,hi):   # inclinações de queda após fim de sílaba (dB/s) -> RT60
    e=np.convolve(env(x,lo,hi),np.ones(3)/3,'same');r=[];p=np.percentile(e,97)
    for i in range(4,len(e)-22):
        if e[i]>p-14 and e[i]>=e[i-3:i+4].max():
            s=e[i+2:i+22];k=np.polyfit(np.arange(20)*.005,s,1);
            if k[0]<-60 and np.abs(s-np.polyval(k,np.arange(20)*.005)).max()<5:r.append(-60/k[0])
    return (round(float(np.median(r)),3),round(float(np.percentile(r,80)),3),len(r)) if r else None
def rel(x):
    e=env(x,80,20000);return 'piso p5 %.0f p50 %.0f p95 %.0f'%tuple(np.percentile(e,[5,50,95]))
if __name__=='__main__':
    R=[le(n+'.wav',a,b) for n,a,b in(('0432',7.5,9.2),('0432',14.1,2.6),('0431',8.3,4.3),('0430',12.8,4.2))];r=np.concatenate(R);y=le('../audio/a.wav',.9,1.2)
    for nome,x in(('video',r),('zap',y)):
        print(nome,rel(x));print({b:quedas(x,*b) for b in((200,800),(800,2500),(2500,7000))})
        S=np.abs(np.fft.rfft(x))**2;f=np.fft.rfftfreq(len(x),1/SR);t=10*np.log10(S[(f>300)&(f<1000)].mean());print({c:round(10*np.log10(S[(f>=c/1.2)&(f<c*1.2)].mean()+1e-9)-t) for c in(100,160,250,400,700,1200,2000,3200,5000,7000,10000,14000)})
