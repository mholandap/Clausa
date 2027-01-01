import sys,ritmo,subprocess as sp,numpy as np,cv2,pickle,math
from PIL import Image,ImageDraw,ImageFont
from quadro2 import K,X0,Y0,FIM
cv2.setNumThreads(1);SW,SH,FO=1080,1920,1900.;Z=np.load('quadro2.npz');P=pickle.load(open('cam2.pkl','rb'));rg=np.random.default_rng(8)
A0,T0,C0,F0=[Z[k] for k in 'ATCF'];COR=np.array([[.97,.95,.90],[1.,.72,.26],[.84,.20,.17]],'f4')
def meia(a,i=cv2.INTER_AREA):return cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=i)
MIP=[(A0,T0,C0,F0,K)];MIP.append((meia(A0),meia(T0,0),meia(C0,0),meia(F0),K/2))
s_=lambda u:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1.,max(0.,u)))
lin=lambda t,a,b:min(1.,max(0.,(t-a)/(b-a)))
# câmera: t, x, y, zoom, yaw, pitch, roll (graus)
CH=[(0,0,-270,.92,-13,7,-2.5),(1.1,20,-225,.88,-7,4,-1.4),(2.0,0,30,.88,8,3,1.2),(3.0,0,130,.86,5,-3,.8),(4.0,0,430,.88,-9,-3,-1.6),(5.05,10,560,.86,-5,-5,-.8),(5.6,20,720,.86,6,-7,1.2),(6.5,25,770,.90,9,-7,1.6),(7.05,0,760,.92,3,-3,.5),
    (7.75,1500,-420,1.02,-9,6,-1.6),(9.0,1510,-400,.98,5,4,1.),(9.55,1530,150,.92,9,-2,1.4),(11.2,1550,340,.92,-6,-4,-1.),(12.45,1560,500,.94,-3,-5,-.6),(12.9,1560,450,.90,0,-2,0),(13.5,1540,375,.73,2,0,.3),(14.95,1535,370,.70,3,1,.6),
    (15.75,3700,-990,.98,-7,12,-1.5),(17.35,3700,-380,.80,5,-6,.6),(18.6,3700,-460,.82,0,0,0),(20.2,3700,-480,.84,0,0,0),(21.3,3700,-20,.64,3,-3,-1),(22.2,3700,10,.61,-2,2,.6),(23.4,3700,5,.595,0,0,0),(24.75,3700,15,.58,0,0,0),(25.5,-20,-330,.90,-10,7,-2),(26,0,-270,.92,-13,7,-2.5)]
CT=np.array([c[0] for c in CH]);CV=np.array([c[1:] for c in CH],'f8');CV[:,2]=np.log(CV[:,2])
def cam(t):
    t=min(max(t,0),FIM);i=min(len(CT)-2,max(0,int(np.searchsorted(CT,t,'right')-1)));u=(t-CT[i])/(CT[i+1]-CT[i]);u=u*u*(3-2*u) if CT[i+1]-CT[i]>.0 else u
    v=CV[i]+(CV[i+1]-CV[i])*u;w=2*np.pi/FIM;v[3:5]=v[3:5]*(1.45 if t<17 or t>25 else 1);v=v+np.array([5*np.sin(5*w*t),4*np.sin(7*w*t),0,.25*np.sin(6*w*t),.2*np.sin(9*w*t),.10*np.sin(8*w*t)])
    if 12.52<t<13.1:v[:2]+=np.array([np.sin(t*95),np.cos(t*83)])*16*np.exp(-9*(t-12.52))
    if 6.46<t<6.9:v[:2]+=np.array([np.sin(t*95),np.cos(t*83)])*9*np.exp(-10*(t-6.46))
    v[2]=np.exp(v[2]);return v
def homo(v,h=0):                                   # mundo -> tela
    x,y,z,a,b,c=v;a,b,c=np.radians([a,b,c]);R=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]])@np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])@np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
    G=np.column_stack([R[:,0],R[:,1],-R[:,0]*x-R[:,1]*y+np.array([0,0,FO/z])-R[:,2]*h]);return np.array([[FO,0,SW/2],[0,FO,SH/2],[0,0,1]])@G
def proj(M,p):p=np.asarray(p,'f8');q=np.c_[p,np.ones(len(p))]@M.T;return q[:,:2]/q[:,2:],q[:,2]
yy,xx=np.mgrid[0:SH,0:SW].astype('f4');VI=1-.62*np.clip((np.hypot((xx-540)/760,(yy-900)/1200)-.45)/.75,0,1)**1.4
gy,gx=np.mgrid[0:SH:16,0:SW:16].astype('f4');GR=np.stack([gx.ravel()+8,gy.ravel()+8,np.ones(gx.size)],0)
def janela(M,t,esc):                           # luz da janela presa na parede, com as travessas
    q=np.linalg.inv(M)@GR;x=(q[0]/q[2]);y=(q[1]/q[2]);d=34*math.sin(2*math.pi*t/FIM);u=(x*.93+y*.36+d);v=(y*.95-x*.22+d*.5)
    f=lambda a,per,l:1/(1+np.exp(-(np.abs(((a/per)%1)-.5)*per-l)/11.));m=f(u,640,58)*f(v,820,44)*(1/(1+np.exp(-(np.abs(((u/1920)%1)-.5)*1920-150)/40)))
    m=cv2.GaussianBlur(m.reshape(gx.shape).astype('f4'),(0,0),1.1);m=cv2.resize(m,(SW,SH),interpolation=cv2.INTER_CUBIC)[...,None];m=m*(1-esc)
    return np.array([.50,.60,.80],'f4')*(1-.45*esc)+m*np.array([2.05,1.62,1.08],'f4')
def placa(t,M,v,claro=1):
    B=MIP[1] if v[2]/K<.56 else MIP[0];Aa,Tt,Cc,Ff,k=B
    q,_=proj(np.linalg.inv(M),[(-6,-6),(SW+6,-6),(-6,SH+6),(SW+6,SH+6)]);a,b=((q.min(0)-[X0,Y0])*k).astype(int);c,d=((q.max(0)-[X0,Y0])*k).astype(int)+2;a,b=max(0,a),max(0,b);c,d=min(Aa.shape[1],c),min(Aa.shape[0],d)
    tt=Tt[b:d,a:c];tt=np.where(tt>25.2,tt-FIM,tt) if t<10 else np.where(tt<7.2,99,tt) if t>20 else tt;on=np.clip((t-tt)*40,0,1);ink=Aa[b:d,a:c].astype('f4')/255*on
    if 17.3<t<30:                            # as letras da árvore saem do quadro
        ink=np.where((tt>15.7)&(tt<17.8),ink*(1-.93*s_(lin(t,17.45,18.1))),ink)
    N=M@np.array([[1/k,0,X0+a/k],[0,1/k,Y0+b/k],[0,0,1]]);col=COR[Cc[b:d,a:c]]*ink[...,None]
    w=lambda im,bd:cv2.warpPerspective(im,N,(SW,SH),flags=cv2.INTER_LINEAR,borderMode=bd)
    f=w(Ff[b:d,a:c],cv2.BORDER_REPLICATE).astype('f4')/255;return f,w(col,cv2.BORDER_CONSTANT),w(ink,cv2.BORDER_CONSTANT)[...,None]
# ---------- giz 3D: 120 vistas do mesmo giz; gira e inclina livremente
GZ={}
for c in 'bo':
    for e in(5,20,35,50,65):
        for z in range(0,360,15):
            g=cv2.imread(f'at/b_{e}_{z}.png',-1).astype('f4')/255;g=g[...,[2,1,0,3]];g[...,:3]*=(1,1,1) if c=='b' else (1.06,.70,.17);g[...,:3]*=g[...,3:];GZ[c,e,z,0]=g;g=cv2.resize(g,(180,180),interpolation=cv2.INTER_AREA);GZ[c,e,z,1]=g;GZ[c,e,z,2]=cv2.resize(g,(90,90),interpolation=cv2.INTER_AREA)
DS=np.array([.93,.60])
def eixo(az,el):a,b=math.radians(az),math.radians(el);return np.array([math.cos(a)*math.cos(b),-math.sin(a)*math.cos(b)]),math.sin(b)
def cola(v,c,X,Y,u,az,el):                     # u = pixels por unidade (giz tem 1,5 de comprimento)
    el=(el+180)%360-180
    if abs(el)>90:el=(180-abs(el))*(1 if el>0 else -1);az+=180
    if el<0:el=-el;az+=180
    az%=360;z=int(round(az/15))*15;d=math.radians(az-z);e=min((5,20,35,50,65),key=lambda q:abs(q-el));es=u*2.6/360;k=0 if es>.5 else 1 if es>.25 else 2;g=GZ[c,e,z%360,k];n=g.shape[0];es*=2**k
    R=int(u*.95)+3;x0,y0=int(X)-R,int(Y)-R;a0,b0,a1,b1=max(0,x0),max(0,y0),min(SW,x0+2*R),min(SH,y0+2*R)
    if a1<=a0 or b1<=b0:return
    co,si=math.cos(d)*es,math.sin(d)*es;m=n/2;M=np.float32([[co,si,X-x0-co*m-si*m],[-si,co,Y-y0+si*m-co*m]]);o=cv2.warpAffine(g,M,(2*R,2*R),flags=cv2.INTER_LINEAR)[b0-y0:b1-y0,a0-x0:a1-x0]
    v[b0:b1,a0:a1]*=1-o[...,3:];v[b0:b1,a0:a1]+=o[...,:3]
def sombras(v,L,bl,forca=.66):                 # cada sombra é a projeção do cilindro na parede
    m=np.zeros((SH//2,SW//2),'u1')
    for a,b,w in L:cv2.line(m,tuple(int(q*8) for q in a),tuple(int(q*8) for q in b),255,max(1,int(w/2)),cv2.LINE_AA,4)
    if m.any():v*=1-forca*cv2.resize(cv2.GaussianBlur(m,(0,0),bl),(SW,SH))[...,None].astype('f4')/255
def baston(v,c,tip,u,az,el,alt):
    d,s=eixo(az,el);C=np.array(tip)-DS*alt*u*.35+d*.75*u;P0=np.array(tip)+DS*alt*u;P1=np.array(tip)+d*1.5*u+DS*(alt+s*1.5)*u;sombras(v,[(P0,P1,.23*u)],2.+4*alt);cola(v,c,C[0],C[1],u,az,el)
def ponta(t):                                  # onde está o giz: x, y, altura, cor, giro extra
    L=P['CAM']
    if 15.7<t<17.6:
        R=[]
        for c in L:
            if 15.7<c['t0']<17.6 and c['t0']<=t<=c['t1']:J=c['c'];R.append((np.interp(t,J[:,0],J[:,1]),np.interp(t,J[:,0],J[:,2]),0,c['cor'],0))
        return R
    at=[c for c in L if c['t0']-1e-6<=t<=c['t1']]
    if at:
        J=at[0]['c'];i=int(np.searchsorted(J[:,0],t));i=min(max(i,1),len(J)-1);g=J[i,0]-J[i-1,0];alt=0
        if g>.012:alt=math.sin(math.pi*lin(t,J[i-1,0],J[i,0]))*min(1,np.hypot(*(J[i,1:3]-J[i-1,1:3]))/160)*.5
        return [(np.interp(t,J[:,0],J[:,1]),np.interp(t,J[:,0],J[:,2]),alt,at[0]['cor'],0)]
    a=max([c for c in L if c['t1']<=t],key=lambda c:c['t1'],default=None);b=min([c for c in L if c['t0']>t],key=lambda c:c['t0'],default=None)
    if a is None or b is None:return []
    if 17.3<t<21.4 or 23.9<t<24.95 or 12.7<t<15.75:   # sai de cena girando
        u=t-a['t1']
        if u>.8:return []
        q=a['c'][-1];return [(q[1]+u*u*2300,q[2]-u*u*1300,min(2.4,u*4),a['cor'],-560*u)]
    if t>24.9:u=s_(lin(t,24.95,b['t0']));p=np.array([900,-900.]);q=b['c'][0,1:3]
    elif 21.4<=t<21.86:p=np.array([4600,200.]);q=b['c'][0,1:3];u=s_(lin(t,21.4,b['t0']))
    else:p=a['c'][-1,1:3];q=b['c'][0,1:3];D_=min(b['t0']-a['t1'],.62);u=s_(lin(t,b['t0']-D_,b['t0']))
    r=p+(q-p)*u;G=b['t0']-a['t1'];return [(r[0],r[1],math.sin(math.pi*u)*(1.7 if G>.22 else .5),b['cor'] if u>.5 else a['cor'],-360*u if G>.22 else 0)]
QT=6.47
def giz(v,t,M,lu):
    for x,y,alt,cor,gira in ponta(t):
        if cor==1 and QT<t<7.3:continue
        q,w=proj(M,[(x,y)]);X,Y=q[0];u=FO/w[0]*.66*640/2.6
        if -600<X<1700 and -600<Y<2500:baston(v,'o' if cor==1 else 'b',(X,Y),u,-40+20*math.sin(t*1.9)+9*math.sin(x*.012+y*.009)+gira,30+13*math.sin(t*1.3+1)+min(1,alt)*28+1.2*math.sin(t*60)*(alt==0),alt)
    if QT<=t<6.96:                              # quebrou: dois pedaços caem girando
        u=t-QT;q,_=proj(M,[(330,890)]);e=cam(t)[2]*.66*640/2.6
        for sx,ay,w,k,o in((230,-300,-420,.66,0),(-170,-470,610,.42,.5)):
            d,_s=eixo(-40+w*u,30+w*.6*u);X=q[0,0]+(sx*u)*cam(t)[2]+d[0]*e*(.35+o);Y=q[0,1]+(ay*u+1900*u*u)*cam(t)[2]+d[1]*e*(.35+o);sombras(v,[((X+60*u*4,Y+40*u*4),(X+60*u*4+d[0]*e*k,Y+40*u*4+d[1]*e*k),.2*e*.8)],3+9*u,.5);cola(v,'o',X,Y,e*k*1.15,-40+w*u,30+w*.6*u)
# ---------- enxame: 300 gizes chegam girando e formam 2027
cx,cy=3700.,-500.
_f=ImageFont.truetype('fn/kalam-700.ttf',400);_m=Image.new('L',(1100,560));ImageDraw.Draw(_m).text((550,300),'2027',font=_f,fill=255,anchor='mm');_m=np.asarray(cv2.erode(np.asarray(_m),np.ones((9,9))));_b=np.nonzero(_m.max(0))[0];_c=np.nonzero(_m.max(1))[0]
_pt=[];_ys,_xs=np.nonzero(_m>128);_o=rg.permutation(len(_xs))
for i in _o:
    p=(_xs[i],_ys[i])
    if all((p[0]-a)**2+((p[1]-b)*.62)**2>13.5**2 for a,b in _pt):_pt.append(p)
    if len(_pt)>=420:break
_pt=np.array(_pt,'f8');_cx,_cy=(_b[0]+_b[-1])/2,(_c[0]+_c[-1])/2;_m2=_pt[:,0]>_cx
EX=_pt-[_cx,_cy];EX=EX*1.06+[cx,cy+885];NX=len(EX);ER=rg.normal(0,1,(NX,6));EU=rg.random((NX,3));ET=20.35+.62*(EX[:,0]-EX[:,0].min())/np.ptp(EX[:,0])+.28*EU[:,0];EO=np.argsort(EX[:,1]+ER[:,0]*20)
def enxame(v,t,M):
    if not 20.3<t<25.1:return
    S1=[];S2=[];G=[];d0=78/1.5
    for i in EO:
        u=(t-ET[i])/.85
        if u<=0:continue
        u=min(u,1);k=1-(1-u)**3;f=1-k;x=EX[i,0]+f*(-1500+260*ER[i,1])+f*k*500*ER[i,2]*.5;y=EX[i,1]+f*(500+330*ER[i,3])-math.sin(math.pi*k)*260*(.6+EU[i,1]);alt=.25+f*7*(.4+EU[i,2]);az=64+9*ER[i,4]+f*(720+260*ER[i,5]);el=7+f*200*ER[i,2]
        q=t-24.25-.22*EU[i,1]
        if q>0:y+=-330*q*(.5+EU[i,2])+2600*q*q;x+=170*ER[i,1]*q;az+=520*ER[i,4]*q;el+=300*q*ER[i,3];alt+=3*q
        G.append((x,y,alt,az,el,'o' if _m2[i] else 'b'))
    if not G:return
    g=np.array([a[:2] for a in G]);p,w=proj(M,g)
    for (x,y),w_,a in zip(p,w,G):
        u=FO/w_*d0*(1+.10*a[2])
        if not(-200<x<1280 and -200<y<2120):continue
        d,s=eixo(a[3],a[4]);c=np.array([x,y])+DS*(a[2]*.6+.1)*u;(S1 if a[2]<1.2 else S2).append((c-d*.75*u,c+d*.75*u,.23*u))
    sombras(v,S1,1.3,.72);sombras(v,S2,6,.45)
    for (x,y),w_,a in zip(p,w,G):
        if -200<x<1280 and -200<y<2120:cola(v,a[5],x,y,FO/w_*d0*(1+.10*a[2]),a[3],a[4])
# ---------- canaleta de madeira embaixo do quadro (à frente dele: tem profundidade)
_fx=cv2.imread('mac/faixa.png',-1).astype('f4')/255;_fx=_fx[...,[2,1,0,3]];_fx[...,:3]*=_fx[...,3:];_fx=np.concatenate([_fx,_fx[:,::-1]],1);_fx=np.concatenate([_fx,np.repeat(_fx[-3:-2],1500,0)],0);FX=[_fx,cv2.resize(_fx,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)];FE=.875;FY=1120
def canaleta(v3,t,vi,lu,E):
    M=homo(vi,70);q,_=proj(np.linalg.inv(M),[(0,SH),(SW,SH)])
    if q[:,1].max()<FY or E>.985:return
    k=1 if vi[2]*FE<.62 else 0;e=FE*2**k;w=cv2.warpPerspective(FX[k],M@np.array([[e,0,-1400],[0,e,FY],[0,0,1.]]),(SW,SH),flags=cv2.INTER_LINEAR);a=w[...,3:]
    o=cv2.GaussianBlur(cv2.resize(a[...,0],(SW//4,SH//4)),(0,0),9);v3*=1-.45*cv2.resize(np.roll(o,(3,3),(0,1)),(SW,SH))[...,None]*(1-a);v3*=1-a*(1-E);v3+=w[...,:3]*np.minimum(lu,1.9)*.60*(1-E)
# ---------- pó de giz: cada grão nasce na ponta e cai
D=[]
for c in P['CAM']:
    J=c['c'];n=int((c['t1']-c['t0'])*150);i=rg.integers(0,len(J),n);D.append(np.c_[J[i],np.full(n,c['cor']),rg.normal(0,1,(n,3)),rg.random(n)])
D=np.concatenate(D)
def pontos(v,xy,cor,o,r):
    for (x,y),c,a,q in zip(xy,cor,o,r):
        if -20<x<1100 and -20<y<1940:
            R=int(q*2.2+2);x0,y0=int(x)-R,int(y)-R;a0,b0,a1,b1=max(0,x0),max(0,y0),min(SW,x0+2*R+1),min(SH,y0+2*R+1)
            if a1>a0 and b1>b0:v[b0:b1,a0:a1]+=(a*np.exp(-((xx[b0:b1,a0:a1]-x)**2+(yy[b0:b1,a0:a1]-y)**2)/(q*q)))[...,None]*c
def po(v,t,M):
    u=t-D[:,0];k=(u>0)&(u<1.5);d,u=D[k],u[k];
    if not len(d):return
    x=d[:,1]+d[:,5]*26*u;y=d[:,2]+d[:,6]*18*u+(250+120*d[:,8])*u*u;q,w=proj(M,np.c_[x,y]);e=FO/w;pontos(v,q,COR[d[:,4].astype(int)],.75*(1-u/1.5)**1.3*(.4+.6*d[:,8]),(1.0+1.5*d[:,8])*e)
# neve (pó que vira neve)
NE=np.c_[rg.random((520,3)),rg.normal(0,1,520)]
def neve(v,t):
    o=s_(lin(t,17.2,19.0))*(1-s_(lin(t,24.2,24.9)))
    if o<=0:return
    z=.35+1.5*NE[:,2]**2.5;x=(NE[:,0]*1200+30*np.sin(t*1.3+NE[:,3]*3)*z+t*14*z)%1200-60;y=(NE[:,1]*2040+t*(120+70*NE[:,2])*z)%2040-60
    pontos(v,np.c_[x,y],np.tile(np.array([[1,.97,.92]],'f4'),(520,1)),o*np.where(z>1.2,.16,.62),np.where(z>1.2,z*6.5,1.2+z*2))
# ---------- árvore em 3D
cx,cy=3700.,-500.;m=(T0>15.7)&(T0<17.8)&(A0>70);ys,xs=np.nonzero(m);w=A0[ys,xs]/255.;X=xs/K+X0-cx;Y=ys/K+Y0-cy;LI=np.array([(a-cy-14,b) for a,b,_ in P['LIN']]);li=np.abs(Y[:,None]-LI[None,:,0]).argmin(1)
RA=np.maximum(26,LI[:,1]*1.16/np.pi/1.0*.98)[li]*1.18;TH=X/RA;VE=(1-2*(li%2))*(.42+.40*((li*.618)%1));del ys,xs,m
XR=TH*1.0
def anel(t):
    s=s_(lin(t,17.45,18.9));g=(t-17.45);al=TH*(1+(np.pi/ (LI[:,1]/2/RA_l)-1)[li]*.96*s) if 0 else TH
    r=RA;a=al+VE*s*max(0,g-.25);x3=r*np.sin(a);z3=r*np.cos(a)-r*(1-s)*1.;x=X*(1-s)+x3*s;z=z3*s;return x,Y,z,s
RA_l=np.maximum(26,LI[:,1]*1.16/np.pi)
ROT=[('multa',-265,0.2,58),('renovação',-20,2.4,56),('fidelidade',250,4.4,56),('foro',480,.9,60)];RS={}
def rotulo(s,tam):
    if s not in RS:
        F=ImageFont.truetype('fn/kalam-700.ttf',tam*2);l=int(F.getlength(s));im=Image.new('L',(l+60,tam*4));ImageDraw.Draw(im).text((30,tam*2.6),s,font=F,fill=255,anchor='ls');a=np.asarray(im).astype('f4')/255;q=rg.random(a.shape).astype('f4');q=cv2.GaussianBlur(q,(0,0),1.1);q=(q-q.mean())/q.std();RS[s]=np.clip(a*(.86+.22*q),0,1)
    return RS[s]
def esfera(xc,yc,zc,r,n=1500,seed=1):
    q=np.random.default_rng(seed).normal(0,1,(n,3));q/=np.linalg.norm(q,axis=1)[:,None];return q*r+[xc,yc,zc],np.clip(.25+.9*(-q[:,0]*.5-q[:,1]*.6+q[:,2]*.6),.08,1.3)
# estrela-balança no topo
def seg(P_,n=900):
    P_=np.array(P_,'f4');d=np.r_[0,np.hypot(*np.diff(P_,axis=0).T).cumsum()];u=np.random.default_rng(4).random(n)*d[-1];return np.stack([np.interp(u,d,P_[:,0]),np.interp(u,d,P_[:,1])],1)
a5=np.radians(np.arange(11)*36-90);rr=np.where(np.arange(11)%2,38,88);EST=np.r_[seg(np.c_[rr*np.cos(a5),rr*np.sin(a5)],5200)+rg.normal(0,1.8,(5200,2)),seg(np.c_[rr*np.cos(a5),rr*np.sin(a5)]*.6,1800)+rg.normal(0,1.5,(1800,2))]
def arvore(t,v):
    if t<17.45 or t>25.1:return None
    x,y,z,s=anel(t);some=1-s_(lin(t,24.55,24.95));B=np.zeros((SH*SW,3),'f4');e0=v[2];rolo=math.sin((t-17.4)*.5)*.12*s
    def spl(x,y,z,o,c):
        y=y+z*(.20*s);f=FO/(FO-z*e0*1.);sx=(x+cx-v[0])*e0*f+SW/2;sy=(y+cy-v[1])*e0*f+SH/2;ix,iy=sx.astype('i4'),sy.astype('i4');k=(ix>0)&(ix<SW-1)&(iy>0)&(iy<SH-1);fx,fy=(sx-ix)[k],(sy-iy)[k];ix,iy,o=ix[k],iy[k],o[k]
        for a,b,w_ in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
            h=np.bincount((iy+b)*SW+ix+a,o*w_,SH*SW).astype('f4')
            for j in range(3):
                B[:,j]+=h*c[j]
    dep=z/np.maximum(RA,1);br=np.where(s>.02,.30+.70*np.clip((dep+1)/2,0,1)**2.0*1.0,1);br=1*(1-s)+br*s*1.05;fl=1+.35*np.exp(-((y+620-(t-18.2)*900)/120)**2)*3
    fr=lambda z:1*(1-s)+s*(.10+1.0*np.clip((z/np.maximum(RA,1)+.25)/1.0,0,1)**1.3)
    q=w*fl*some*.80*(e0/.8)**2;cr=np.array([1,.95,.86]);spl(x,y,z,q*fr(z),cr)
    if s>.05:spl(-x*1.,y,-z,q*fr(-z)*s_((s-.05)/.8),cr) if s>.98 else spl(X*(1-s)-RA*np.sin(TH+VE*s*max(0,t-17.7))*s,y,-RA*np.cos(TH+VE*s*max(0,t-17.7))*s,q*fr(-RA*np.cos(TH+VE*s*max(0,t-17.7)))*s_((s-.35)/.6),cr)
    b=s_(lin(t,18.7,19.3))*some
    if b>0:
        for j,(n,yb,a0,tm) in enumerate(ROT):
            bb=s_(lin(t,18.5+j*.28,18.9+j*.28))*some;r=np.interp(yb,LI[:,0],RA_l)*1.18+46;a=a0+(t-18.5)*.62;q,l=esfera(r*math.sin(a),yb,r*math.cos(a),25*bb+.1,2600,j+3);spl(q[:,0],q[:,1],q[:,2],l*bb*.62*(.35+.65*(math.cos(a)+1)/2),np.array([1.25,.80,.24]))
    es=s_(lin(t,18.9,19.4))*some
    if es>0:
        th=(t-19)*.9;spl(EST[:,0]*math.cos(th)*es,EST[:,1]*es-700,EST[:,0]*math.sin(th)*es,np.full(len(EST),.40*es),np.array([1.3,.86,.30]))
    return np.minimum(B.reshape(SH,SW,3),1.5)
def rotulos(v3,t,v):
    some=1-s_(lin(t,24.5,24.9))
    for j,(n,yb,a0,tm) in enumerate(ROT):
        bb=s_(lin(t,18.7+j*.28,19.1+j*.28))*some
        if bb<=0:continue
        r=np.interp(yb,LI[:,0],RA_l)*1.18+46;a=a0+(t-18.5)*.62;z=r*math.cos(a);f=FO/(FO-z*v[2]);o=bb*np.clip((math.cos(a)+.15)/.5,0,1)
        if o<=0:continue
        m=rotulo(n,tm);e=v[2]*f*.5*1.22;x=(r*math.sin(a)+cx-v[0])*v[2]*f+SW/2;y=(yb+.2*z+58+cy-v[1])*v[2]*f+SH/2;h,w_=m.shape;M=np.float32([[e,0,x-e*w_/2],[0,e,y-e*h*.42]]);k=cv2.warpAffine(m,M,(SW,SH),flags=cv2.INTER_AREA);som=cv2.GaussianBlur(k[::2,::2],(0,0),9);v3*=1-np.clip(cv2.resize(som,(SW,SH))*1.7,0,.82)[...,None]*o;v3*=1-k[...,None]*o;v3+=k[...,None]*o*np.array([1.12,.80,.30],'f4')
# ---------- letra de cima (serifa)
LG={}
def leg(v3,s,y,t,a,b,tam=92,cor=(1,.97,.91),x=540):
    if not a<t<b:return
    if s not in LG:
        F=ImageFont.truetype('fn/is.ttf',tam);l=int(F.getlength(s));im=Image.new('L',(l+80,tam*2));ImageDraw.Draw(im).text((40,tam*1.35),s,font=F,fill=255,anchor='ls');LG[s]=np.asarray(im).astype('f4')/255
    m=LG[s];h,w_=m.shape;u=(t-a)/.5;vis=np.clip(u*(w_+240)-np.arange(w_),0,240)/240 if u<1.6 else np.ones(w_);o=1-s_(lin(t,b-.22,b));m2=(m*vis)*o;x0=int(x-w_/2);y0=int(y-tam*1.35+10*(1-s_(u)));sh=cv2.GaussianBlur(np.pad(m2,40),(0,0),14)*.95
    for im,ox,oy,c in((np.clip(sh,0,.75),40,40,(0,0,0)),(m2,0,0,cor)):
        H_,W_=im.shape;a0,b0=max(0,x0-ox),max(0,y0-oy);a1,b1=min(SW,x0-ox+W_),min(SH,y0-oy+H_);q=im[b0-y0+oy:b1-y0+oy,a0-x0+ox:a1-x0+ox][...,None];v3[b0:b1,a0:a1]=v3[b0:b1,a0:a1]*(1-q)+q*np.array(c,'f4')
GRA=[cv2.GaussianBlur(rg.normal(0,1,(SH+64,SW+64)).astype('f4'),(0,0),.7)[...,None]*1.6 for _ in range(3)]
esc=lambda t:s_(lin(t,17.0,18.3))*(1-s_(lin(t,24.7,25.4)))
def quadro(f):
    t=ritmo.M(f/60);v=cam(t);a,b=cam(t-.006),cam(t+.006);q=np.hypot(*((b[:2]-a[:2])*v[2]));n=1 if q<5 else min(16,int(q/3.2)+2);AC=[0,0,0]
    for i in range(n):
        tt=t+((i+.5)/n-.5)*.012*1.4 if n>1 else t;vi=cam(tt);Mi=homo(vi);r=placa(t,Mi,vi);AC=[x+y/n for x,y in zip(AC,r)]
    M=homo(v);F_,cl,ink=AC;E=esc(t);lu=janela(M,t,E);v3=F_*(1-ink)*lu*.80+cl*(np.minimum(lu*.62+.22,1.25)*(1-E)+1.12*E)
    if E>.02:
        g=np.exp(-(((xx-540)/430)**2+((yy-(cy-v[1])*v[2]-960)/620)**2))[...,None];v3+=g*E*np.array([.115,.070,.022],'f4')
    # foco: longe do centro fica macio
    ab=abs(v[3])+abs(v[4])
    if ab>3 or n>1:
        d=cv2.GaussianBlur(v3,(0,0),3.2);k=np.clip((np.hypot((xx-540)/540,(yy-900)/960)-.62)/.7,0,1)[...,None]*min(1,ab/12);v3=v3*(1-k)+d*k
    B=arvore(t,v)
    if B is not None:v3+=B;gl=cv2.resize(B,(SW//4,SH//4),interpolation=cv2.INTER_AREA);v3+=cv2.resize(cv2.GaussianBlur(gl,(0,0),5)*.42+cv2.GaussianBlur(gl,(0,0),22)*.40,(SW,SH));rotulos(v3,t,v)
    canaleta(v3,t,v,lu,E);enxame(v3,t,M);po(v3,t,M);giz(v3,t,M,lu);neve(v3,t);v3*=VI[...,None]
    leg(v3,'Ele confere a lista',1290,t,13.0,15.35,104);leg(v3,'duas vezes.',1410,t,13.35,15.35,118,(1,.76,.34));leg(v3,'Você, nem uma.',1525,t,14.1,15.35,88)
    v3=np.clip(v3,0,None);v3=np.where(v3>.82,.82+.18*np.tanh((v3-.82)/.18),v3);i,j=(f*37)%64,(f*53)%64;v3=v3+GRA[f%3][i:i+SH,j:j+SW]*(2.0/255);return (np.clip(v3,0,1)**(1/1.10)*255+.5).astype('u1')
if __name__=='__main__':
    a=sys.argv
    if len(a)>4:
        SO=[int(round(float(x)*60)) for x in a[4].split(',')];o=Image.new('RGB',(360*min(7,len(SO)),640*-(-len(SO)//7)))
        for i,f in enumerate(SO):o.paste(Image.fromarray(quadro(f)).resize((360,640),1),(360*(i%7),640*(i//7)))
        o.save(a[3],quality=92);sys.exit()
    f0,f1=int(a[1]),int(a[2]);sai=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',a[3]],stdin=sp.PIPE)
    for f in range(f0,f1):sai.stdin.write(quadro(f).tobytes())
    sai.stdin.close();print('pronto',f0,f1,sai.wait())
