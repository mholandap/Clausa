import numpy as np,wave,subprocess as sp
from tl2 import *
SR=48000;R=np.random.default_rng(5);T=N/60;M=np.zeros((int(T*SR)+SR*3,2));t_=lambda d:np.arange(int(d*SR))/SR
def filt(x,a,b):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);g=1/(1+(f/b)**4)*(1-1/(1+(f/max(a,1))**4));return np.fft.irfft(X*g,len(x))
def poe(t,x,db=0,pan=0):
    i=int(t*SR);g=10**(db/20)
    for c,k in((0,np.sqrt((1-pan)/2)),(1,np.sqrt((1+pan)/2))):M[i:i+len(x),c]+=x*g*k*1.41
no=lambda d:R.normal(0,1,int(d*SR))
n_=lambda x:x/np.abs(x).max()
def ferro(f=420,d=.5,q=1):
    t=t_(d);x=sum(a*np.sin(2*np.pi*f*r*t+R.random()*6)*np.exp(-t*(7+4*i)*q) for i,(r,a) in enumerate(((1,1),(1.52,.8),(2.31,.7),(2.94,.5),(4.17,.4),(5.43,.3))));return n_(x+filt(no(d),900,7000)*.9*np.exp(-t*90)+1.2*np.sin(2*np.pi*95*t)*np.exp(-t*26))
def baque(f=70,d=.35,br=.3):t=t_(d);return n_(np.sin(2*np.pi*(f*t+f*.5*(1-np.exp(-t*30))/30*3))*np.exp(-t*15)+br*filt(no(d),150,1800)*np.exp(-t*45))
def pano(d=.32):t=t_(d);return n_(filt(no(d),350,4200)*np.sin(np.pi*np.minimum(1,t/d))**2*(1+.5*np.sin(60*t)))
def passa(d=.4,a=250,b=2600):t=t_(d);return n_(filt(no(d),a,b)*np.sin(np.pi*(t/d)**.7)**2)
def arrasta(d=.42):t=t_(d);return n_(filt(no(d),90,900)*(1+.5*np.sign(np.sin(2*np.pi*43*t)))*np.sin(np.pi*t/d)**.7)
def neon(d=.32):
    t=t_(d);x=np.sign(np.sin(2*np.pi*120*t))*.4+np.sin(2*np.pi*240*t)*.5+filt(no(d),2000,8000)*.6;g=np.zeros(len(t))
    for a,b,k in((0.02,.05,1),(.08,.12,.8),(.15,d,.55)):g[int(a*SR):int(b*SR)]=k
    return n_(filt(x*np.convolve(g,np.ones(96)/96,'same')*np.exp(-t*3),180,5200))
def lata():return ferro(1350,.22,2.6)
def sino(f,d=.7):t=t_(d);return n_(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*(6+3*i)) for i,(r,a) in enumerate(((1,1),(2.76,.45),(5.4,.2)))))
def desliga():t=t_(.45);return n_(np.sin(2*np.pi*(150*t-110*t*t))*np.exp(-t*7)+.4*filt(no(.45),1500,6000)*np.exp(-t*120))


def pop(f=420,d=.13):t=t_(d);return n_(np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-t*40))/40))*np.exp(-t*34)*np.minimum(1,t*900)+.10*filt(no(d),1500,7000)*np.exp(-t*120))
def corte(d=.30):return passa(d,320,3600)
F_=lambda *a:[poe(x/60,pop(f),db,p) for x,f,db,p in a]
c=I[1]+16;F_((2,380,-20,.4),(c,330,-18,-.4),(c+16,300,-19,.4))
for x in(I[3],I[6],I[7],I[8],I[12],I[14],I[17],FALA):poe(x/60-.07,corte(),-25);
for x in(I[3],I[6],I[14],FALA):poe(x/60,baque(52,.45,.1),-17)
for d,g in((0,-15),(.19,-14)):t=t_(1.3);poe(I[2]/60+d,n_(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*(2.6+1.1*i)) for i,(f,a) in enumerate(((830,1),(1246,.6),(1990,.55),(2760,.35),(3900,.2))))+.5*filt(no(1.3),1500,8000)*np.exp(-t*110)),g-5)
poe(I[2]/60,baque(50,.5,.15),-15)
c=I[4]+6;F_((I[3],360,-19,0),(c+14,330,-21,.4));poe(c/60,baque(70,.35,.25),-15);poe((I[5]+12)/60,passa(.45,200,1600),-25,.4);poe((I[5]+41)/60,ferro(420,.4),-21,.4)
a=I[6];c=q(6,2.86);F_((a+12,420,-21,-.4),(a+20,360,-21,.4),(a+26,470,-23,-.4))
for i in range(12):poe(a/60+.05+.05*i,sino([1319,1568,1760,2093,2349,2637,3136][(i*3)%7],.5),-32,.6*np.sin(i*2))
for i in range(10):poe(c/60+.105*i,pop(620+34*i,.09),-19)
poe(c/60+1.05,ferro(1250,.35,1.5),-25)
for i in range(8):poe(I[7]/60+.12+.13*i,passa(.16,1800,7000),-32)
F_((I[8]+10,430,-20,-.4),(q(8,9.42),300,-17,.4),(I[9]+10,380,-20,-.4));poe(q(9,11.80)/60,baque(48,.5,.1),-15)
c=q(11,6.05);poe((c-16)/60,baque(50,.45,.1),-17);F_((c,340,-18,-.4),(c+9,400,-18,.4),(c+18,470,-18,-.4))
poe(I[12]/60+.02,ferro(700,.35,1.4),-22);poe((I[13]+30)/60,corte(),-25);F_((I[13]+32,350,-20,0),)
for i in range(3):poe(I[14]/60+.05+.07*i,ferro(1500+210*i,.4,1.3),-23,.3*(i-1))
c=I[15]+20;F_((c+3,340,-20,0),(c+10,420,-22,-.4),(c+18,480,-22,.4))
poe(I[17]/60,passa(.7,250,2200),-24);F_((I[17]+4,380,-21,-.4),(I[17]+11,430,-21,.4),(I[18]+6,380,-20,.4),(I[18]+22,440,-21,.4))
poe(FALA/60,passa(1.2,200,1900),-27);poe(FALA/60+.5,pop(300),-15);F_(*((FALA+60*x,f,-20,p) for x,f,p in((.75,360,-.4),(.9,410,.4),(1.0,330,.4),(1.1,470,-.4))))
M=M[:int(T*SR)];w=wave.open('sfx3.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(M,-1,1)*32767).astype('<i2').tobytes())
import os
V=np.zeros(int(T*SR))
for k,(n,a,b,_,_) in enumerate(P):
    ss,tt=a-.02,b-a+.05
    y=np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-ss',f'{ss:.3f}','-t',f'{tt:.3f}','-i',n+'.wav','-af',f'atempo={VEL}','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'<i2').astype(float)/32768
    y=y[:int(D[k]/60*SR)+1400].copy();e=700;y[:e]*=np.linspace(0,1,e);y[-e:]*=np.linspace(1,0,e);i=max(0,int(I[k]/60*SR)-int(.02/VEL*SR));y=y[:len(V)-i];V[i:i+len(y)]+=y
# fala final (áudio do WhatsApp do Pedro): timbre e volume iguais aos do resto
y=np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-ss','0.93','-t','1.12','-i','../audio/a.wav','-af',f'afftdn=nr=10:nf=-45,atempo={VEL}','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'<i2').astype(float)/32768
ref=V[int(I[12]/60*SR):int(FALA/60*SR)]
def esp(x):
    q=4096;fr=np.array([np.abs(np.fft.rfft(x[i:i+q]*np.hanning(q)))**2 for i in range(0,len(x)-q,q//2)]);e=fr.sum(1);return fr[e>np.quantile(e,.45)].mean(0)
fq=np.fft.rfftfreq(4096,1/SR);bd=np.geomspace(90,7500,16);lv=lambda S:np.array([10*np.log10(S[(fq>=b/1.25)&(fq<=b*1.25)].mean()+1e-12) for b in bd])
g=lv(esp(ref))-lv(esp(y));med=g.mean();g=np.clip(np.convolve(np.pad(g-med,1,'edge'),[.25,.5,.25],'valid'),-7,7);print('EQ',g.round(1),'ganho',round(med,1))
Y=np.fft.rfft(y);f=np.fft.rfftfreq(len(y),1/SR);y=np.fft.irfft(Y*10**(np.interp(np.log(np.maximum(f,1)),np.log(bd),g)/20),len(y))
vz=lambda x:np.sqrt(np.mean(np.sort(x**2)[int(len(x)*.5):]));y*=vz(ref)/vz(y);e=900;y[:e]*=np.linspace(0,1,e);y[-e:]*=np.linspace(1,0,e);i=int((FALA/60+.16)*SR);V[i:i+len(y)]+=y
w=wave.open('voz_2.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(V,-1,1)*32767).astype('<i2').tobytes())
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','voz_2.wav','-af','highpass=f=70,afftdn=nr=8:nf=-42:tn=1,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=420:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=140:makeup=2,loudnorm=I=-14.6:TP=-2:LRA=7,aresample=48000','voz_2b.wav'],check=True)
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','voz_2b.wav','-i','sfx3.wav','-filter_complex','[0]pan=stereo|c0=c0|c1=c0,asplit[v][k];[1][k]sidechaincompress=threshold=0.06:ratio=2:attack=5:release=160[s];[v][s]amix=inputs=2:normalize=0,volume=-1.8dB,alimiter=limit=0.82:level=0[o]','-map','[o]','mix3.wav'],check=True)
print([l.strip() for l in sp.run(['ffmpeg','-nostdin','-i','mix3.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1].splitlines() if 'I:' in l or 'Peak:' in l])
