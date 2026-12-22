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

j,m,z=[next(p[1] for p in PL if p[0]==n)/60 for n in('jan','mar','dez')]
def ambiente(d,g=1):
    x=filt(no(d),30,260);t=np.linspace(0,1,len(x));return n_(x)*np.minimum(1,np.minimum(t,1-t)*12)
# batida grave discreta em cada virada: dá peso e ritmo sem virar música
def vira(t,db=-15):poe(t,baque(46,.7,.12),db)
poe(j+.0,neon(.25),-29);poe(j+.36,baque(80),-19);poe(j+.62,ferro(520,.35),-26)
for k in range(3):poe(j+.94+.13*k,ferro(400-28*k),-20,(-.45,.45,0)[k])
poe(j+.90,baque(110,.25,.1),-24,-.5);poe(j+1.17,baque(52,.4,.4),-15,-.4);poe(j+1.35,baque(62,.35,.4),-18,-.3);poe(j+1.20,ferro(640,.3),-27,.5);poe(j+1.37,ferro(590,.3),-28,.5)
q_=1/1.12;vira(m,-16);poe(m+.10*q_,arrasta(),-21,.3);poe(m+.48*q_,baque(58,.35,.2),-17);poe(m+.60*q_,pano(),-24,-.4);poe(m+.78*q_,pano(),-25,.4);poe(m+1.32*q_,baque(150,.2,.6),-24,-.4);poe(m+1.39*q_,lata(),-29,.4)
q_=1/1.05;vira(z,-17);poe(z+.06,passa(.55,200,1500),-27,.3)
esc=[1319,1568,1760,2093,2349,2637,3136]
for i in range(26):poe(z+(.55+.034*i)*q_+R.random()*.012,sino(esc[(i*3)%7],.5),-34+2*np.sin(i/8),.7*np.sin(i*2.1))
for a,p,f in((1.21,-.5,82),(1.27,.5,74),(1.42,-.3,96),(1.41,.4,110),(1.67,.4,104)):poe(z+a*q_,baque(f,.25,.35),-23,p)
poe(z+1.32*q_,sino(1760,1.2),-27,.3)
for n,a,b,_ in PL:
    if n=='papel':
        poe(a/60,pano(.28),-22)
        for i in range(8):poe(a/60+.12+.13*i,passa(.16,1800,7000),-33)
    if n in('fidelidade','multa','renovacao'):vira(a/60,-15);poe(a/60+.10,passa(.26,500,3800),-28)
    if n=='volta':poe(a/60,desliga(),-15);poe(a/60+.45,passa(.5,120,800),-26)
M=M[:int(T*SR)];w=wave.open('sfx2.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(M,-1,1)*32767).astype('<i2').tobytes())
import os
V=np.zeros(int(T*SR))
for k,(n,a,b,_,_) in enumerate(P):
    ss,tt=a-.02,b-a+.05
    y=np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-ss',f'{ss:.3f}','-t',f'{tt:.3f}','-i',n+'.wav','-af',f'atempo={VEL}','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'<i2').astype(float)/32768
    y=y[:int(D[k]/60*SR)+1400].copy();e=700;y[:e]*=np.linspace(0,1,e);y[-e:]*=np.linspace(1,0,e);i=max(0,int(I[k]/60*SR)-int(.02/VEL*SR));y=y[:len(V)-i];V[i:i+len(y)]+=y
w=wave.open('voz_2.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(V,-1,1)*32767).astype('<i2').tobytes())
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','voz_2.wav','-af','highpass=f=70,afftdn=nr=8:nf=-42:tn=1,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=420:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=140:makeup=2,loudnorm=I=-14.6:TP=-2:LRA=7,aresample=48000','voz_2b.wav'],check=True)
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','voz_2b.wav','-i','sfx2.wav','-filter_complex','[0]pan=stereo|c0=c0|c1=c0,asplit[v][k];[1][k]sidechaincompress=threshold=0.06:ratio=2:attack=5:release=160[s];[v][s]amix=inputs=2:normalize=0,volume=-1.8dB,alimiter=limit=0.82:level=0[o]','-map','[o]','mix2.wav'],check=True)
print([l.strip() for l in sp.run(['ffmpeg','-nostdin','-i','mix2.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1].splitlines() if 'I:' in l or 'Peak:' in l])
