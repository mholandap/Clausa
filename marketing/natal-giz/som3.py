import ritmo,numpy as np,pickle,subprocess as sp
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;D=34.75;IN=7.33333;N=int(SR*D);L=np.zeros((N+SR*4,2));rg=np.random.default_rng(5);P=pickle.load(open('cam2.pkl','rb'))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
lp=lambda x,a:sosfilt(butter(2,a,'low',fs=SR,output='sos'),x)
def poe(x,t,g=1,pan=0,raw=0):
    i=int((t if raw else float(ritmo.O(t)))*SR);x=x[:len(L)-i];L[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.41;L[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.41
# giz: o volume e o brilho seguem a velocidade real do traço; cada traço começa com um toquinho
for c in P['CAM']:
    J=c['c'].astype('f8');arv=15.7<c['t0']<17.5;J[:,0]=ritmo.O(J[:,0]);c['t0'],c['t1']=float(ritmo.O(c['t0'])),float(ritmo.O(c['t1']));n=int((c['t1']-c['t0'])*SR)+2400;tt=c['t0']+np.arange(n)/SR;d=np.hypot(np.diff(J[:,1]),np.diff(J[:,2]));dt=np.maximum(np.diff(J[:,0]),1e-5);v=np.r_[0,np.where(dt>.012,0,d/dt)];v=np.interp(tt,J[:,0],v,right=0)
    v=np.convolve(v,np.ones(480)/480,'same');v=np.minimum(v/6000,1)**.6;r=rg.normal(0,1,n);q=np.arange(0,n+300,300);gr=np.interp(np.arange(n),q,rg.random(len(q)))
    x=(bp(r,1700,5200)*.8+bp(r,350,900)*.55+bp(r,6000,11000)*.28)*v*(.45+.75*gr);poe(x,c['t0'],.10 if arv else .17,-.1,1)
    gp=np.nonzero((np.diff(J[:,0])>.012))[0]+1
    for k in np.r_[0,gp]:
        m=int(.03*SR);e=np.exp(-np.arange(m)/SR/.005);poe((bp(rg.normal(0,1,m),900,3800)*1.1+np.sin(2*np.pi*rg.uniform(280,380)*np.arange(m)/SR)*.5)*e,J[k,0],(.10 if arv else .20)*rg.uniform(.6,1),-.1,1)
def passa(t,d,g,a=250,b=2600):
    n=int(d*SR);u=np.linspace(0,1,n);x=rg.normal(0,1,n);e=np.sin(np.pi*u)**2;m=e;x=lp(x,a)*2.2*(1-m)+bp(x,300,b)*m;poe(x*e,t,g)
passa(6.95,.85,.18);passa(20.3,1.5,.13);passa(12.75,.7,.09);passa(14.85,1.0,.17);passa(17.2,1.9,.14,200,1800);passa(24.6,.9,.17)
# o giz quebra
n=int(.25*SR);u=np.arange(n)/SR;poe(bp(rg.normal(0,1,n),700,6500)*np.exp(-u/.006)*1.3+np.sin(2*np.pi*190*u)*np.exp(-u/.03)*.5,6.46,1.0)
# X: dois golpes graves
for t in(12.5,12.66):n=int(.5*SR);u=np.arange(n)/SR;poe(np.sin(2*np.pi*(62*u+28*.05*(1-np.exp(-u/.05))))*np.exp(-u/.14)+lp(rg.normal(0,1,n),500)*np.exp(-u/.02),t,.13)
# sininhos: tom próprio, inarmônico
def sino(f,t,g,p):
    n=int(2.6*SR);u=np.arange(n)/SR;poe(sum(a*np.sin(2*np.pi*f*k*u)*np.exp(-u/z) for k,a,z in((1,1,.9),(2.76,.45,.4),(5.4,.22,.16),(8.93,.1,.07)))*np.minimum(1,u/.002),t,g,p)
for i,f in enumerate((1046.5,1318.5,1568,2093)):sino(f,18.6+i*.28,.055,(-.4,.3,-.2,.35)[i])
sino(2637,19.45,.06,0);sino(1318.5,19.45,.04,.2);sino(1568,23.3,.045,-.2);sino(2093,23.45,.04,.2)
for i in range(46):sino(rg.uniform(3800,6800),18+rg.random()*6.3,.0045*rg.uniform(.4,1),rg.uniform(-.8,.8))
# chão grave bem baixinho na cena da árvore
# enxame: cada giz bate no quadro quando chega; no fim, caem
for i in range(300):
    n=int(.04*SR);w=np.arange(n)/SR;f=rg.uniform(700,2100);poe((bp(rg.normal(0,1,n),1500,6500)*.8+np.sin(2*np.pi*f*w)*.6)*np.exp(-w/.006),20.35+.55+.62*rg.random()+.28*rg.random(),.075*rg.uniform(.3,1),rg.uniform(-.6,.6))
passa(24.2,.7,.10)
# plano de perto: giz cai na madeira, quica e rola (tempo já no vídeo final)
def bate(t,g,f):
    n=int(.22*SR);w=np.arange(n)/SR;i=int((IN+t)*SR);x=(np.sin(2*np.pi*f*w)*np.exp(-w/.022)+np.sin(2*np.pi*f*2.7*w)*np.exp(-w/.011)*.6+np.sin(2*np.pi*170*w)*np.exp(-w/.05)*.8+bp(rg.normal(0,1,n),1200,7000)*np.exp(-w/.005)*1.2)*g;L[i:i+n]+=x[:,None]
for t,g,f in((.24,.5,620),(.29,.36,880),(.36,.22,650),(.44,.2,900),(.405,.10,660),(.50,.09,910)):bate(t,g,f)
n=int(.55*SR);w=np.arange(n)/SR;i=int((IN+.34)*SR);L[i:i+n]+=(bp(rg.normal(0,1,n),500,2600)*(.5+.5*np.sin(2*np.pi*17*w))*np.exp(-w/.2)*.09)[:,None]
n=int(1.0*SR);w=np.linspace(0,1,n);i=int((IN+.72)*SR);L[i:i+n]+=(lp(rg.normal(0,1,n),220)*np.sin(np.pi*w)**2*.35)[:,None]
u=np.arange(int(7.6*SR))/SR;e=np.sin(np.pi*np.clip(u/7.6,0,1))**.7
for f,g in((65.4,.05),(98,.034),(130.8,.024),(196,.012),(329.6,.006)):poe(np.sin(2*np.pi*f*u+.6*np.sin(2*np.pi*.21*u))*e,17.3,g*.42)
n=int(.55*SR);ir=rg.normal(0,1,(n,2))*np.exp(-np.arange(n)/SR/.13)[:,None];ir/=np.sqrt((ir**2).sum(0));W=np.stack([fftconvolve(L[:,k],ir[:,k])[:len(L)] for k in(0,1)],1);L=L+W*.16
L=L[:N];r=rg.normal(0,1,N);L+=(lp(r,900)*.0012)[:,None];L*=.7/np.abs(L).max()
# voz: falas nos lugares, e os efeitos abaixam enquanto ela fala
V=np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-i','voz.mp3','-ac','1','-ar','48000','-af','highpass=f=60,acompressor=threshold=-20dB:ratio=2:attack=8:release=140','-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy();vo=np.zeros(N)
for a,b,o in ritmo.FALAS:
    q=V[int(a*SR):int(b*SR)].copy();q*=min(1.9,max(.75,.085/np.sqrt((q[np.abs(q)>.01]**2).mean())))**.6;k=int(.02*SR);q[:k]*=np.linspace(0,1,k);q[-k:]*=np.linspace(1,0,k);j=int(o*SR);vo[j:j+len(q)]+=q[:N-j]
sv=lambda x,d:fftconvolve(x,np.ones(int(d*SR))/int(d*SR),'same');env=np.clip(sv((np.abs(vo)>.012).astype('f4'),.22)*2.2,0,1);env=sv(env,.08);rms=lambda x,m:np.sqrt((x[m]**2).mean());m=env>.6;vo*=.14/rms(vo,np.abs(vo)>.02);L=.42*np.tanh(L*float(__import__('sys').argv[2])/np.abs(L).max()/.42)
print('voz sobre efeitos (dB):',20*np.log10(rms(vo,m)/rms(L.mean(1)*(1-.45*env),m)))
X=vo[:,None]+L*(1-.45*env)[:,None]
import wave
from subprocess import run
def grava(x,g,n):sp.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-af','volume=%.2fdB,alimiter=limit=.80:level=0:attack=3:release=60'%g,'-ar','48000',n],input=x.astype('f4').tobytes(),check=True)
grava(X,float(__import__('sys').argv[1]),'som3.wav')
