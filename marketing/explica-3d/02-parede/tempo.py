import numpy as np,json,re
O=27.95
A=[(0,0),(3.4,3.4),(5.2,4.75),(7.1,6.95),(9.6,9.5),(11.6,11.3),(14.5,14.6),(16.6,16.5),(20.3,20.95),(23.2,23.0),(25.2,25.2),(26,26.5),(27.8,27.9),(28.3,28.95),(31.1,31.35),(33.4,33.85),(35.3,35.45),(38.4,38.65),(41.9,43.7),(42.2,44.0),(43.9,45.1),(45,46.4),(46.4,47.45),(48.6,50.4),(50.6,51.85),(52.2,53.3),(55.5,55.5),(56.2,56.25),(58.3,58.1),(60.2,59.85),(60.6,60.15),(64,63.4)]
P,V=[np.array(z,float) for z in zip(*A)]
def pchip(x,y,q):
    h=np.diff(x);d=np.diff(y)/h;m=np.zeros_like(y);w1=2*h[1:]+h[:-1];w2=h[1:]+2*h[:-1]
    m[1:-1]=(w1+w2)/(w1/d[:-1]+w2/d[1:]);m[0],m[-1]=d[0],d[-1]
    i=np.clip(np.searchsorted(x,q,'right')-1,0,len(h)-1);s=(q-x[i])/h[i]
    return y[i]*(1+2*s)*(1-s)**2+h[i]*m[i]*s*(1-s)**2+y[i+1]*s*s*(3-2*s)+h[i]*m[i+1]*s*s*(s-1)
FIM=V[-1];q=np.arange(0,FIM+1/60,1/60);tab=pchip(V,P,np.minimum(q,FIM));real=lambda t:float(np.interp(t,tab,q))
K='parede vizinho derrubar? calma 5% 200 10 querer paga desvalorizou passou engorda ganhou propósito derruba dobro ouro topógrafo linha escrito manga sua dele? próximo'.split()
def leg():
    W=[]
    for n,o in(('v1',0),('v2',O)):
        for a,b,w in json.load(open(n+'.json')):
            if w in('%','%?'):W[-1][2]+='%'+w[1:];W[-1][1]=b+o;continue
            W.append([a+o,b+o,w])
    R=[];i=0
    while i<len(W):
        a,b,w=W[i];fim=re.search(r'[.,!?]$',w)
        if len(w)<=2 and not w[0].isdigit() and not fim and i+1<len(W) and W[i+1][0]-b<.25:
            a2,b2,w2=W[i+1];W[i+1]=[a,b2,w+' '+w2];i+=1;continue
        t=re.sub(r'[.,!]+$','',w);t=t if t.startswith(('m²',)) else t.lower()
        k=any(x in K for x in t.split()) or t.split()[-1] in K
        if t=='10':t='10 m²'
        if t in('da sua','a sua'):k=False
        R.append([a,b,t,k]);i+=1
    for i,x in enumerate(R):
        n=R[i+1][0] if i+1<len(R) else FIM
        x[1]=round(min(n,x[1]+.45),2);x[0]=round(x[0],2)
    return R
if __name__=='__main__':
    v=np.diff(tab)*60;L=leg();print('velocidade',v[:-2].min().round(2),v.max().round(2));print(' | '.join(('*' if l[3] else '')+l[2] for l in L))
    open('tempo.js','w').write('window.FIM=%f;window.TAB=%s;window.LEG=%s;'%(FIM,json.dumps([round(float(z),4) for z in tab]),json.dumps(L,ensure_ascii=False)))
