"""Trilha própria do Explica 3D: pizzicato e marimba de comédia, baixo e percussão leve. Sem amostras de terceiros."""
import numpy as np,wave,re,json
R=48000;K=json.loads(re.sub(r'(\w+):',r'"\1":',re.search(r'\{.*\}',open('ancora.js').read()).group()))
D=K['FIM'];N=int(R*(D+2));L=np.zeros(N);Q=np.zeros(N);g=np.random.default_rng(8)
B=60/108
hz=lambda n:440*2**((n-69)/12)
def put(s,t,v,p=0):
    i=int(t*R)
    if i<0 or i>=N:return
    s=s[:N-i]*v;L[i:i+len(s)]+=s*(1-max(0,p));Q[i:i+len(s)]+=s*(1+min(0,p))
def q(d):return np.arange(int(R*d))/R
def pizz(n,d=.5):
    t=q(d);f=hz(n);s=sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(7+3.2*k))/k**1.15 for k in range(1,9) if f*k<16000)
    return s*np.minimum(1,t/.002)*np.minimum(1,(d-t)/.02)
def mar(n,d=.8):
    t=q(d);f=hz(n);return (np.sin(2*np.pi*f*t)*np.exp(-t*6.5)+.32*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22)+.08*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*50))*np.minimum(1,t/.0015)*np.minimum(1,(d-t)/.02)
def bx(n,d=.5):
    t=q(d);f=hz(n);return np.tanh(1.5*(np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*6)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*12)))*np.exp(-t*4.2)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.03)
def ruido(d,a,b,k):
    n=int(R*d);w=np.fft.rfft(g.standard_normal(n));f=np.fft.rfftfreq(n,1/R);w[(f<a)|(f>b)]=0;w=np.fft.irfft(w,n);return w/np.abs(w).max()*np.exp(-q(d)[:n]*k)
def bumbo():t=q(.22);return np.sin(2*np.pi*(55*t+4*(1-np.exp(-t*35))))*np.exp(-t*16)
def estalo():return ruido(.09,1400,5200,48)
def chim():return ruido(.05,6000,13000,75)
# tom: dúvida em dó menor, virada clara em mi bemol/dó maior
DUV=[(36,[60,63,67]),(32,[60,63,68]),(41,[60,65,68]),(31,[59,62,67])]
CLA=[(36,[60,64,67]),(33,[60,64,69]),(41,[60,65,69]),(43,[59,62,67])]
MD=[72,None,75,74,72,None,67,None];MC=[76,None,79,76,74,None,72,67]
MD2=[68,None,72,None,71,72,74,None];MC2=[77,76,74,None,72,74,76,None]
sw=lambda k:k*B/2+(.11*B if k%2 else 0)
fimmus=K['J']+.05;bar=0;t0=.0
while t0<fimmus:
    c=t0+.1
    claro=K['B']<=c<K['E'] and c>K['C2'] or K['H']<=c
    forte=c>=K['H'] or K['C']<=c<K['E']
    bq,ac=(CLA if claro else DUV)[bar%4]
    for b in range(4):
        t=t0+b*B
        if t>=fimmus:break
        put(bx(bq+(0 if b%2==0 else 7)),t,.30)
        for n in ac:put(pizz(n+(0 if b%2 else 0)),t+sw(1),.075,(n%3-1)*.35)
        if bar>0:
            if b in(0,2):put(bumbo(),t,.30)
            if b in(1,3):put(estalo(),t,.10,.1)
            put(chim(),t+sw(1),.045,-.3)
            if forte:put(chim(),t,.03,.3);put(ruido(.06,3500,9000,60),t+sw(1)*.5,.018,.4)
    m=(MC if claro else MD) if bar%2==0 else (MC2 if claro else MD2)
    for k,n in enumerate(m):
        t=t0+sw(k)
        if n and t<fimmus and (bar%4!=3 or k<4):
            put(pizz(n),t,.15,-.15)
            if forte:put(mar(n+12),t,.07,.3)
    t0+=4*B;bar+=1
# depois do batidão do vizinho: fecho curtinho
j=K['J2']+.15
for i,(bq,ac) in enumerate(((36,[60,64,67]),(43,[59,62,67]),(41,[60,65,69]))):
    if j+i*B*2<D-.9:
        put(bx(bq),j+i*B*2,.26)
        for n in ac:put(pizz(n),j+i*B*2+sw(1),.08)
put(bx(36),D-.75,.3)
for i,n in enumerate((72,76,79,84)):put(mar(n),D-.75+i*.05,.1)
# ambiência curta
def sala(x,s):
    h=np.random.default_rng(s).standard_normal(int(R*.5))*np.exp(-q(.5)*11);h/=np.sqrt((h**2).sum());n=1<<int(np.ceil(np.log2(len(x)+len(h))))
    return np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(h,n),n)[:len(x)]
m=(L+Q)/2;L2=L+.11*sala(m,1);Q2=Q+.11*sala(m,2);y=np.stack([L2,Q2],1)[:int(R*D)];y=np.tanh(y*1.2);y*=.8/np.abs(y).max()
w=wave.open('trilha.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
