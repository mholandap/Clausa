import numpy as np,wave
SR=48000;B=.6;DUR=38.4;N=int(DUR*SR);r=np.random.default_rng(5);mus=np.zeros((N+SR*4,2))
f=lambda m:440*2**((m-69)/12);tt=lambda d:np.arange(int(d*SR))/SR
def poe(t,x,g,pan=0):
    i=int(max(0,t)*SR);x=x[:len(mus)-i];mus[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.4;mus[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.4
def filt(x,a,b):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(q/b)**4)*(1-1/(1+(q/max(a,1))**4)),len(x))
def serra(m,d,bri,at=.08,rel=.3,k=(-.004,.0,.004)):   # cordas/metais: soma de harmônicos
    t=tt(d);x=0
    for q in k:
        w=2*np.pi*f(m)*(1+q)*t+r.uniform(0,6)
        for h in range(1,int(min(18,9000/f(m)))+1): x=x+np.sin(h*w+h*h)/h*np.exp(-h/bri)
    return x*np.minimum(1,t/at)*np.clip((d-t)/rel,0,1)
def taiko(g=1): t=tt(.9);return np.sin(2*np.pi*(58*t+7*(1-np.exp(-t*22))))*np.exp(-t*6)+.5*np.sin(2*np.pi*(121*t+4*(1-np.exp(-t*30))))*np.exp(-t*11)+filt(r.normal(size=len(t)),200,1800)*np.exp(-t*28)*1.6
def piano(m,d=2.4): t=tt(d);w=2*np.pi*f(m)*t;return sum(np.sin(h*w*(1+.0004*h*h))*a*np.exp(-t*(1.3+.9*h)) for h,a in((1,1),(2,.55),(3,.3),(4,.18),(5,.09)))*np.minimum(1,t/.003)
def chimbal(): t=tt(.07);return filt(r.normal(size=len(t)),6000,14000)*np.exp(-t*60)
AC=[(38,57,62,65),(34,53,58,62),(41,57,60,65),(36,55,60,64)]
for c in range(16):
    s=c*4*B;a=AC[c%4] if c<13 else [(34,58,62,65),(36,55,60,64),(38,57,62,66)][c-13]
    fz=0 if c<3 else (c-2)/10 if c<13 else 1.25 if c==13 else .7 if c==14 else .5
    for m in a[1:]: poe(s,serra(m,4*B+.35,2+3.5*min(1,fz),.35 if c!=13 else .03,.5),.026+.026*fz,(-.3,.0,.3)[a[1:].index(m)])
    poe(s,serra(a[0],4*B+.2,3+2*fz,.12,.3),.075+.045*fz)
    if c<3 or c>=14:
        for i,k in enumerate((1,2,3,2)): poe(s+i*B,piano(a[k]+12),.10,(-.3,.3)[i%2])
        poe(s,piano(a[0]+12,3),.12)
    else:
        for i in range(16):                           # ostinato de cordas curtas
            if c==12 and i>=13: break
            m=a[(1,2,3,2,1,3,2,3)[i%8]]+12;poe(s+i*B/4,serra(m,.17,4+4*fz,.008,.09,(-.003,.003)),(.05+.045*fz)*(1.35 if i%4==0 else 1),(-.35,.35)[i%2])
        for i,g in ((0,1),(3,.5),(6,.7),(8,.85),(11,.5),(14,.7)):
            if c==12 and i>12: continue
            poe(s+i*B/4,taiko(),g*(.15+.16*min(1,fz)))
        if c>=6:
            for i in range(8): poe(s+(i+.5)*B/2,chimbal(),.05+.04*fz,.3)
        if c>=8:                                      # melodia sobe na segunda metade
            for i,m in enumerate([(77,76,74,72),(74,77,81,79),(81,79,77,76),(74,76,77,81),(81,84,82,81),(86,84,82,81)][c-8]): poe(s+i*B,serra(m,B+.1,5,.05,.15),.030+.02*fz,.1)
x=mus
for d,g in((.029,.2),(.047,.17),(.083,.15),(.131,.12),(.211,.1),(.337,.07),(.53,.05)): k=int(d*SR);y=np.zeros_like(x);y[k:]=x[:-k,::-1];x=x+y*g
x=x[:N];t=np.arange(N)/SR
x*=np.interp(t,[0,.05,30.6,31.1,31.19,31.2,DUR-1.2,DUR],[.6,1,1,.22,.12,1,1,0])[:,None]
x=np.tanh(x/np.percentile(np.abs(x),99.9)*.95)*.8
w=wave.open('saida/trilha.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
