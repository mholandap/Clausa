import numpy as np,wave,subprocess as sp
from tl import *
SR=48000;T=N/60;V=np.zeros(int(T*SR))
for k,(n,a,b) in enumerate(P):
    af=['-af',f'atempo={VEL}'] if VEL!=1 else [];pre=.02
    y=np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-ss',f'{a-pre:.3f}','-t',f'{b-a+pre+.03:.3f}','-i',f'IMG_04{n}.wav',*af,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'<i2').astype(float)/32768
    y=y.copy();e=900;y[:e]*=np.linspace(0,1,e);y[-1400:]*=np.linspace(1,0,1400)
    r=np.sqrt(np.mean(y[np.abs(y)>.02]**2));print(n,round(20*np.log10(r),1),end=' ');y*=min(2.2,max(.6,.10/r))
    i=max(0,int(I[k]/60*SR)-int(pre*SR));y=y[:len(V)-i];V[i:i+len(y)]+=y
w=wave.open('voz.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(V,-1,1)*32767).astype('<i2').tobytes());w.close()
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','voz.wav','-af','highpass=f=70,afftdn=nr=10:nf=-40:tn=1,equalizer=f=180:t=q:w=1:g=1.2,equalizer=f=420:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=140:makeup=2,loudnorm=I=-14.6:TP=-2:LRA=7,aresample=48000','vozb.wav'],check=True);print('\n',N/60,I)
