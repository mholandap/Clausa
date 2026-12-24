import numpy as np,wave,subprocess as sp,os
src=open('../bruto-academia/som3.py').read().split('\n');src='\n'.join(l for l in src[1:] if not l.startswith('SR=48000'))
from tl import *
SR=48000;R=np.random.default_rng(5);T=N/60;M=np.zeros((int(T*SR)+SR*5,2));t_=lambda d:np.arange(int(d*SR))/SR
exec(src[:src.index('F_=lambda')].replace('from tl2 import *',''))
import monta4 as Q
qs=Q.qs
F_=lambda *a:[poe(x/60,pop(f),db,p) for x,f,db,p in a]
def fx(n,ini=0,dur=None,sai=.15,hp=0):
    x=np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-ss',str(ini),'-i','fx/c/'+n,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,'<i2').astype(float)/32768
    if dur:x=x[:int(dur*SR)]
    if hp:x=filt(x,hp,20000)
    x=n_(x);k=min(len(x),int(sai*SR));x[-k:]*=np.linspace(1,0,k)**2;return x
def inicio(x,l=.25):return np.argmax(np.abs(x)>l)/SR
def bate(f,n,db,pan=0,**k):x=fx(n,**k);poe(max(0,f/60-inicio(x)),x,db,pan)
I0=I
# TV ligando
poe(Q.CAPA/60-.07,corte(),-24);poe(Q.CAPA/60,baque(52,.45,.1),-18);poe(Q.CAPA/60+.02,neon(.32),-29)
F_((qs(1.25),430,-21,-.4),(qs(1.45),390,-21,.4));poe(qs(1.0)/60,baque(60,.4,.2),-16)
poe(Q.VILA/60-.07,corte(),-26);F_((Q.VILA+2,300,-19,0),(Q.VILA+16,420,-21,-.4),(Q.VILA+28,360,-21,.4))
# SURPRESA: subida com a aproximação e batida quando chega no rosto
HIT=I[1]+85;r=t_(1.30);sub=n_(filt(no(1.30),180,2600)*(r/1.30)**2.6+.35*np.sin(2*np.pi*(90*r+75*r*r))*(r/1.30)**2);sub[-900:]*=np.linspace(1,0,900);poe(HIT/60-1.30,sub,-23)
b=fx('surprise boom.mp3',0,2.6,1.2);o=inicio(b,.2);poe(HIT/60-o,b,-7.5);bate(HIT,'Suspense 3.mp3',-11,dur=1.3,sai=.35)
# maleta e cobranças
poe(I[2]/60,baque(58,.5,.3),-14);poe(I[2]/60,ferro(170,.9,.6),-19);c=qs(6.72)
for i in range(3):poe((c+7*i)/60,passa(.16,1800,7000),-25,.3*(i-1))
bate(qs(6.84),'Cash Register.mp3',-17,dur=.9)
poe(I[3]/60,pop(260,.16),-18);F_((qs(7.8),420,-22,-.4),);poe(I[4]/60,ferro(900,.35,1.4),-22);F_((qs(9.0),420,-22,.4),)
poe(I[5]/60-.07,corte(),-25);poe(I[5]/60+.02,baque(70,.35,.5),-14);bate(I[5]+3,'Brick Hit.mp3',-17,dur=.6);F_((qs(10.4),380,-21,.3),)
F_((I[5]+115,300,-19,-.4),(I[5]+154,450,-20,.4));c=qs(13.10);F_((qs(12.1),430,-22,-.4),(c+24,340,-19,-.4),(c+33,400,-19,.4),(c+42,470,-19,.4));poe(c/60,baque(50,.45,.1),-17)
# multa: três montes, cada um mais fino e mais baixo
poe(I[7]/60-.07,corte(),-25);poe(I[7]/60,baque(52,.45,.1),-17);c=qs(15.05)
for i in range(3):poe((I[7]+8 if i==0 else c+15*i)/60,ferro(1150+420*i,.4,1.3),-19-3*i,.35*(i-1))
# vistoria
poe(I[8]/60-.07,corte(),-26);F_((I[8]+2,320,-20,0),)
for i in range(4):poe(qs(17.55)/60+.13*i,passa(.09,2500,8000),-31,.2)
bate(qs(18.62),'Camera Shutter.mp3',-13,dur=.7);F_((qs(19.25),430,-20,0),)
# caução
poe(I[10]/60-.07,corte(),-26)
for i in range(3):poe((I[10]+10+9*i)/60,ferro(1300,.4,1.3),-20,.35*(i-1))
poe(qs(21.62)/60,baque(55,.4,.2),-16);F_((I[12]+6,300,-20,-.4),(qs(23.3),460,-21,.4))
poe(I[13]/60,passa(.7,250,2200),-24);c=qs(25.12)
for i in range(4):poe((c+7*i)/60,ferro(1300+230*i,.45,1.2),-20,.4*(-1)**i)
# a TV volta e o final
poe(Q.TVF[0]/60-.07,corte(),-24);poe(Q.TVF[0]/60,baque(52,.45,.1),-17);poe(Q.TVF[0]/60+.02,neon(.3),-30);bate(Q.TVF[0]+20,'Cash Register.mp3',-19,dur=.8)
poe(Q.TVF[1]/60,baque(48,.6,.15),-12);bate(Q.TVF[1]+1,'Suspense 3.mp3',-19,dur=.9,sai=.4)
M=M[:int(T*SR)];k=int(.10*SR);M[-k:]*=np.linspace(1,0,k)[:,None];w=wave.open('sfx.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(M,-1,1)*32767).astype('<i2').tobytes());w.close()
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','vozb.wav','-i','sfx.wav','-filter_complex','[0]pan=stereo|c0=c0|c1=c0,asplit[v][k];[1][k]sidechaincompress=threshold=0.06:ratio=2:attack=5:release=160[s];[v][s]amix=inputs=2:normalize=0,volume=-1.6dB,alimiter=limit=0.82:level=0[o]','-map','[o]','mix.wav'],check=True)
print([l.strip() for l in sp.run(['ffmpeg','-nostdin','-i','mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1].splitlines() if 'I:' in l or 'Peak:' in l])
x=np.frombuffer(open('sfx.wav','rb').read()[44:],'<i2').reshape(-1,2).mean(1)/32768;v=np.frombuffer(open('vozb.wav','rb').read()[44:],'<i2')/32768.
db=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-6)
print('hit',HIT/60,I[1]/60,I[2]/60);print(' '.join(f'{t:.1f}s fx{db(x[int(t*SR):int((t+.2)*SR)]):.0f}/voz{db(v[int(t*SR):int((t+.2)*SR)]):.0f}' for t in np.arange(3.6,6.6,.2)))
