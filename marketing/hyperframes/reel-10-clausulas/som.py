# Trilha e efeitos próprios (só numpy). uso: python3 som.py saida.wav
import numpy as np,wave,sys
SR=48000;BT=60/84;T0=BT*6;D=BT*4;TF=T0+D*10;DUR=TF+BT*8;N=int(DUR*SR)
r=np.random.default_rng(3);mus=np.zeros((N+SR*3,2));fx=np.zeros_like(mus)
def poe(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N: return
    x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.4;b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.4
f=lambda m:440*2**((m-69)/12);tt=lambda d:np.arange(int(d*SR))/SR
def tecla(m,d=1.6):   # tecla macia de madeira/feltro
    t=tt(d);w=f(m)*2*np.pi*t;return (np.sin(w)*np.exp(-t*3.2)+.35*np.sin(2*w)*np.exp(-t*6)+.12*np.sin(3.98*w)*np.exp(-t*16))*np.minimum(1,t/.004)
def pad(ms,d):
    t=tt(d);x=sum(np.sin(2*np.pi*f(m)*(1+k)*t+k)+.4*np.sin(4*np.pi*f(m)*t) for m in ms for k in(-.0015,.0015));return x*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.6)
def filtra(x,a,b):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X*np.exp(-(np.log(np.maximum(q,1)/np.sqrt(a*b))/np.log(b/a)*2)**2),len(x))
def sopro(d,a,b): t=tt(d);x=filtra(r.normal(size=len(t)),a,b);return x/np.abs(x).max()*np.sin(np.pi*t/d)**2.2
def bumbo(): t=tt(.35);return np.sin(2*np.pi*(48*t+5*(1-np.exp(-t*28))))*np.exp(-t*11)
def tique(m=88): t=tt(.18);return np.sin(2*np.pi*f(m)*t)*np.exp(-t*38)+.3*np.sin(2*np.pi*f(m+12)*t)*np.exp(-t*60)
clic=lambda:sopro(.03,1500,6000)
AC=[(57,60,64,67),(53,57,60,64),(48,55,60,64),(55,59,62,67)];cp=0;t=0
desenho=[0,2,1,3,2,1,3,2]
while t<DUR-.1:
    a=AC[cp%4];ult=t>=TF+BT*4
    poe(mus,t,pad(a,BT*2+.5 if not ult else BT*4),.026)
    poe(mus,t,tecla(a[0]-12,2.2),.17)
    if not ult:
        for i in range(8):
            if t<BT*2 and i%2: continue
            poe(mus,t+i*BT/4,tecla(a[desenho[i]]+12),.085+.03*(i%4==0),(-.4,.35)[i%2])
        if t>=BT*2-.01:
            for i in range(2): poe(mus,t+i*BT,bumbo(),.30)
            for i in range(4): poe(mus,t+(i+.5)*BT/2,sopro(.05,5000,12000),.035,.2)
    t+=BT*2;cp+=1
for m,k in((69,0),(72,.09),(76,.18),(81,.27)): poe(mus,TF+BT*4+k,tecla(m,2.8),.12)
# efeitos: cada som nasce de um movimento que aparece na tela
AB=T0-60/105*4   # a abertura nova (8 s) entra antes daqui
for i in range(10): poe(fx,T0-1.62+(28+i*62)/690,tique(76+[0,3,5,7,10][i%5]),.05,-.3+.06*i)
poe(fx,T0-.65,sopro(.75,250,1800),.30)
for k in range(10):
    s=T0+k*D
    if k: poe(fx,s-.02,sopro(.5,*((300,2200) if k%2 else (500,3800))),.20,(-.3,.3)[k%2])
    poe(fx,s+D*.80,tique(84),.10);poe(fx,s+D*.80+.07,tique(91),.09)
for i in range(5): poe(fx,T0+2*D+.25+i*.16,tique(64+i*3),.10)
for i in range(6): poe(fx,T0+3*D+.75+i*.06,sopro(.035,900,7000),.20,r.uniform(-.6,.6))
for i in range(3): poe(fx,T0+3*D+1.15+i*.28,tecla(52-i,.5),.20)
poe(fx,T0+4*D+.85,sopro(.8,300,1500),.14);poe(fx,T0+4*D+1.6,bumbo(),.4)
for i in range(5): poe(fx,T0+5*D+.8+i*.17,clic(),.22,r.uniform(-.5,.5))
for i in range(30): poe(fx,T0+6*D+.55+i*.04,clic(),.06)
for i in range(3): poe(fx,T0+7*D+.9+i*.2,sopro(.3,1500,6000),.12)
poe(fx,T0+8*D+.5,bumbo(),.3);poe(fx,T0+8*D+1.6,bumbo(),.4)
poe(fx,T0+9*D+1.15,sopro(.45,1800,6000),.14);poe(fx,T0+9*D+1.45,sopro(1.0,2200,7000),.08)
poe(fx,TF,sopro(.9,200,1800),.34);poe(fx,TF+2.5,clic(),.6);poe(fx,TF+2.56,tique(88),.14)
# abertura nova: 14 tempos de 105 bpm, cada som preso a um movimento de abertura.js
b5=60/105;OFF=b5*14-AB;kA=int(AB*SR);n0=int(b5*14*SR);M=int((DUR+OFF)*SR)
ram=np.minimum(1,np.arange(len(mus)-kA)/(.1*SR))[:,None]
vm,vf=mus[kA:]*ram*1.2,fx[kA:]*1.2
N=M;mus=np.zeros((M+SR*3,2));fx=np.zeros_like(mus);mus[n0:n0+len(vm)]+=vm[:len(mus)-n0];fx[n0:n0+len(vf)]+=vf[:len(fx)-n0]
def baixo(m,d=.3): t=tt(d);w=2*np.pi*f(m)*t;return (np.sin(w)+.4*np.sin(2*w)+.18*np.sin(3*w))*np.exp(-t*7)*np.minimum(1,t/.004)
def palma(): t=tt(.16);return filtra(r.normal(size=len(t)),900,4200)*np.exp(-t*32)*3
RZ=[33,33,33,29,29,29,36,36,36,36,31,31,31,31]
for i in range(14):
    q=i*b5
    if i not in(5,9): poe(mus,q,bumbo(),.30)
    if i%2 and i<13: poe(mus,q,palma(),.2)
    for j in range(4):
        poe(mus,q+j*b5/4,sopro(.04,6000,14000),.05 if j%2 else .025,.25)
    for j,o in((0,0),(1.5,0),(2.5,12)): poe(mus,q+j*b5/4*1.0,baixo(RZ[i]+o+12),.17)
    if i%2==0: [poe(mus,q+b5/2,tecla(m+12,.6),.085,(-.3,.3)[h%2]) for h,m in enumerate(AC[(0,0,1,2,2,3,3)[i//2]])]
for j in range(4): poe(fx,.02+j*.07,clic(),.35,-.3+.2*j)
poe(fx,.34,sopro(.32,900,5000),.2,.3);poe(fx,.62,tique(86),.2);poe(fx,.62,bumbo(),.4)          # o acento encaixa e o fundo clareia
for j in range(7): poe(fx,.64+j*.035,clic(),.22)
poe(fx,.95,sopro(.6,2500,7000),.08);poe(fx,1.18,tique(79),.2);poe(fx,1.4,tique(74),.12)            # risco e pontinho
t1=b5*3;t2=b5*6;t3=b5*10
for j in range(9): poe(fx,t1+j*.05,clic(),.22,-.4+.1*j)
poe(fx,t1+.42,sopro(.6,2500,7000),.1);poe(fx,t1+.88,tique(69),.25);poe(fx,t1+1.12,sopro(.7,300,2600),.34);poe(fx,t2-.02,bumbo(),.45)
poe(fx,t2,sopro(.5,400,2400),.2)
for j in range(5): poe(fx,t2+.45+j*.17,tique(76+[0,3,5,7,10][j]),.06)
poe(fx,t2+1.18,sopro(.5,1200,5000),.12);poe(fx,t2+1.32,tique(84),.16);poe(fx,t3-.62,sopro(.75,220,2200),.42);poe(fx,t3,bumbo(),.4)
for j in range(4):
    poe(fx,t3+j*b5-.02,sopro(.2,900,5200),.16,(-.3,.3)[j%2]);poe(fx,t3+j*b5+.12,sopro(.4,2800,7500),.07);poe(fx,t3+j*b5+.02,clic(),.3)
poe(fx,b5*14-.35,sopro(.75,240,2000),.34)
x=mus+fx
for d,gn in((.031,.12),(.067,.09),(.113,.07),(.19,.05)): k=int(d*SR);y=np.zeros_like(x);y[k:]=x[:-k,::-1];x=x+y*gn*2
x=x[:N];x[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]**1.5;x=np.tanh(x/np.abs(x).max()*1.5)*.75
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
