import numpy as np,wave,subprocess as sp
from tl import *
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
j,m,z=JAN/60,MAR/60,DEZ/60
poe(j+.0,neon(),-21);poe(j+.10,passa(.38),-23);poe(j+.42,baque(80),-15);poe(j+.40,passa(.25,500,4000),-25,-.4);poe(j+.62,ferro(520,.35),-20)
for k in range(3):poe(j+.94+.13*k,ferro(400-28*k),-14.5,(-.45,.45,0)[k])
poe(j+.90,baque(110,.25,.1),-19,-.5);poe(j+1.17,baque(52,.4,.5),-11,-.4);poe(j+1.35,baque(62,.35,.5),-14,-.3);poe(j+1.20,ferro(640,.3),-21,.5);poe(j+1.37,ferro(590,.3),-22,.5)
poe(m,desliga(),-15);poe(m+.05,neon(),-22);poe(m+.10,arrasta(),-15,.3);poe(m+.48,baque(58,.35,.2),-13)
poe(m+.60,pano(),-19,-.4);poe(m+.78,pano(),-20,.4);poe(m+1.10,baque(130,.2,.5),-22,-.3);poe(m+1.32,baque(150,.2,.9),-19,-.4);poe(m+1.39,lata(),-22,.4);poe(m+1.50,lata(),-25,.5)
poe(z,desliga(),-19);poe(z+.04,neon(),-22);poe(z+.06,passa(.55,200,1800),-22,.3);poe(z+.2,passa(.5,250,2000),-24,-.3)
esc=[1319,1568,1760,2093,2349,2637,3136]
for i in range(26):poe(z+.55+.034*i+R.random()*.012,sino(esc[(i*3)%7]*(1 if i<14 else 1.0),.5),-29+2*np.sin(i/8),.7*np.sin(i*2.1))
for a,p,f in((1.21,-.5,82),(1.27,.5,74),(1.42,-.3,96),(1.41,.4,110),(1.67,.4,104)):poe(z+a,baque(f,.25,.5),-18,p)
poe(z+1.32,sino(1760,1.2),-20,.3)
for q_ in(ESC,TRES,FID,MUL,REN):poe(q_/60,neon(),-22)
for q_ in(FID+14,MUL+12,REN+10):poe(q_/60,passa(.26,600,5000),-23);poe(q_/60+.12,baque(140,.15,.2),-23)
poe(FIM/60,desliga(),-12);poe(FIM/60+.08,neon(.4),-22);poe(FIM/60+.45,passa(.45,120,900),-22)
M=M[:int(T*SR)];w=wave.open('sfx.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(M,-1,1)*32767).astype('<i2').tobytes())
# voz: mesmos cortes da imagem, emendas de 10 ms
V=np.zeros(int(T*SR))
for k,(n,a,b) in enumerate(S):
    x=np.frombuffer((lambda w:w.readframes(w.getnframes()))(wave.open(n+'.wav')),'<i2').astype(float)/32768;L_=round(D[k]/60*SR);y=x[int(a*SR):int(a*SR)+L_].copy();e=480
    if k==len(D)-1:y=y[:int((FIM-I[k])/60*SR)+2400]
    y[:e]*=np.linspace(0,1,e);y[-e:]*=np.linspace(1,0,e);i=int(I[k]/60*SR);V[i:i+len(y)]+=y
w=wave.open('voz.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(V,-1,1)*32767).astype('<i2').tobytes())
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','voz.wav','-af','highpass=f=75,afftdn=nr=12:nf=-42:tn=1,equalizer=f=260:t=q:w=1.1:g=-2,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=3,loudnorm=I=-15:TP=-2:LRA=8,aresample=48000','voz2.wav'],check=True)
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','voz2.wav','-i','sfx.wav','-filter_complex','[0]pan=stereo|c0=c0|c1=c0,asplit[v][k];[1]volume=-4dB[q];[q][k]sidechaincompress=threshold=0.05:ratio=2.5:attack=5:release=160[s];[v][s]amix=inputs=2:normalize=0,volume=-1.2dB,alimiter=limit=0.80:level=0[o]','-map','[o]','mix.wav'],check=True)
for f in('voz2.wav','mix.wav'):print(f,[l.strip() for l in sp.run(['ffmpeg','-nostdin','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1].splitlines() if 'I:' in l or 'Peak:' in l])
