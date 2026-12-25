# monta o quadro inteiro: tinta (A), tempo de cada pixel (T), cor (C), fundo e os caminhos do giz
import numpy as np,cv2,pickle
from PIL import Image,ImageDraw,ImageFont
K=1.5;X0,Y0,X1,Y1=-1000,-1700,2760,4400;W,H=int((X1-X0)*K),int((Y1-Y0)*K)
A=np.zeros((H,W),'u1');T=np.full((H,W),99,'f4');C=np.zeros((H,W),'u1');CAM=[];rg=np.random.default_rng(3)
def ruido(h,w,s,o=1):
    r=np.zeros((h,w),'f4')
    for k in range(o):
        q=max(2,int(s/2**k));r+=cv2.resize(rg.random((h//q+3,w//q+3)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)/2**k
    r-=r.min();return r/r.max()
grao=rg.random((H,W)).astype('f4');grao=cv2.GaussianBlur(grao,(0,0),.9);grao=(grao-grao.mean())/grao.std()
def esq(m):
    m=(m>110).astype('u1');m=np.pad(m,2)
    while 1:                                   # Zhang-Suen
        mud=0
        for f in(0,1):
            P=[np.roll(m,s,(0,1)) for s in((1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1),(0,1),(1,1))]
            B=sum(p.astype('i4') for p in P);Z=sum(((P[i]==0)&(P[(i+1)%8]==1)).astype('i4') for i in range(8));a,b,c,d=P[0],P[2],P[4],P[6]
            k=(m==1)&(B>=2)&(B<=6)&(Z==1)&(((a*b*c==0)&(b*c*d==0)) if f==0 else ((a*b*d==0)&(a*c*d==0)));m[k]=0;mud+=k.sum()
        if not mud:break
    ys,xs=np.nonzero(m);return xs-2,ys-2
def anda(xs,ys):                              # ordem de escrita: segue reto, pula para a ponta mais perto
    S={(int(x),int(y)) for x,y in zip(xs,ys)};V8=[(a,b) for a in(-1,0,1) for b in(-1,0,1) if a or b];viz=lambda p:[(p[0]+a,p[1]+b) for a,b in V8 if (p[0]+a,p[1]+b) in S]
    pon=[p for p in S if len(viz(p))<=1] or list(S);cur=min(pon,key=lambda p:p[0]+.35*p[1]);R=[]
    while S:
        S.discard(cur);tr=[cur];d=None
        while 1:
            v=viz(tr[-1])
            if not v:break
            if len(tr)>1:q=tr[max(0,len(tr)-7)];d=(tr[-1][0]-q[0],tr[-1][1]-q[1])
            n=min(v,key=lambda p:abs(p[0]-tr[-1][0])+abs(p[1]-tr[-1][1])) if d is None else max(v,key=lambda p:((p[0]-tr[-1][0])*d[0]+(p[1]-tr[-1][1])*d[1])/np.hypot(p[0]-tr[-1][0],p[1]-tr[-1][1]))
            for p in v:
                if p!=n and abs(p[0]-n[0])+abs(p[1]-n[1])==1:S.discard(p)
            S.discard(n);tr.append(n)
        if len(tr)>3 or not R or min(np.hypot(*(q-np.array(tr[0])).T).min() for q in R)>9:R.append(np.array(tr+[tr[-1]]*2,'f4'))
        if not S:break
        e=R[-1][-1];pon=[p for p in S if len(viz(p))<=1] or list(S);cur=min(pon,key=lambda p:np.hypot(p[0]-e[0],p[1]-e[1]))
    return R
GL={}
def letras(s,fo,tam,x,y):                     # caminhos (mundo) de uma linha de texto; y = linha de base
    F=ImageFont.truetype(fo,int(tam*K));R=[]
    for i,c in enumerate(s):
        if c==' ':continue
        k=(c,fo,tam)
        if k not in GL:
            m=Image.new('L',(int(tam*K*2),int(tam*K*2.4)));ImageDraw.Draw(m).text((tam*K*.5,tam*K*1.5),c,font=F,fill=255,anchor='ls');GL[k]=anda(*esq(np.asarray(m)))
        ox=x+F.getlength(s[:i])/K-tam*.5
        R+=[q/K+np.array([ox,y-tam*1.5]) for q in GL[k]]
    return R
def larg(s,fo,tam):return ImageFont.truetype(fo,int(tam*K)).getlength(s)/K
def liso(p,n=3):
    if len(p)<7:return p
    q=np.pad(p,((n,n),(0,0)),'edge');k=np.ones(2*n+1)/(2*n+1);return np.stack([np.convolve(q[:,j],k,'valid') for j in(0,1)],1)
def escreve(Ps,t0,t1,w=9,cor=0,giz=True,forca=1.,junto=None):
    """risca os caminhos entre t0 e t1; devolve o caminho do giz [t,x,y,encostado]"""
    Q=[]
    for p in Ps:
        p=liso(np.asarray(p,'f4'));d=np.r_[0,np.hypot(*np.diff(p,axis=0).T).cumsum()];n=max(2,int(d[-1]*K));u=np.linspace(0,d[-1],n);Q.append(np.stack([np.interp(u,d,p[:,0]),np.interp(u,d,p[:,1])],1))
    cus=[];ant=None
    for q in Q:
        cus.append((0 if ant is None else .55*np.hypot(*(q[0]-ant))+14,np.hypot(*np.diff(q,axis=0).T).sum()+4));ant=q[-1]
    tot=sum(a+b for a,b in cus);t=t0;v=(t1-t0)/tot;TT=[];L=[]
    for q,(a,b) in zip(Q,cus):
        t+=a*v;tt=t+np.linspace(0,1,len(q))*b*v;t+=b*v;TT.append(tt);L.append(np.c_[tt,q,np.ones(len(q))][::2])
    P=np.concatenate(Q);TT=np.concatenate(TT).astype('f4');m=int(w*K*2+8);px=(P-[X0,Y0])*K;a,b=np.floor(px.min(0)).astype(int)-m;c,d=np.ceil(px.max(0)).astype(int)+m;a,b=max(a,0),max(b,0);c,d=min(c,W),min(d,H)
    z=np.full((d-b,c-a),255,'u1');i=np.round(px-[a,b]).astype(int);z[i[:,1],i[:,0]]=0;D,Lb=cv2.distanceTransformWithLabels(z,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    M=np.zeros(Lb.max()+1,'f4');M[Lb[i[:,1],i[:,0]]]=TT;tm=M[Lb]
    g=grao[b:d,a:c];e=cv2.GaussianBlur(g,(0,0),2.2)*2.6;r=w*K/2;press=.88+.12*np.sin(tm*23+a)
    al=np.clip((r*(1+.16*e)-D)/1.6+.5,0,1)*np.clip(.80*press*forca+.34*g+.16,0,1);po=np.exp(-(D/(r*2.4))**2)*np.clip(g*.10+.05,0,.3);al=np.maximum(al,po)
    k=al*255>A[b:d,a:c]*.6+2;S=A[b:d,a:c];S[k]=np.maximum(S,(al*255).astype('u1'))[k];kk=k&(al>.03);T[b:d,a:c][kk]=tm[kk];C[b:d,a:c][kk]=cor
    J=np.concatenate(L)
    if giz:CAM.append(dict(c=J,cor=cor,t0=t0,t1=t1))
    return J
FN='fn/nothing-you-could-do-400.ttf';FK='fn/kalam-400.ttf'
def txt(s,cx,y,tam,t0,t1,w=9,cor=0,esq_=None,**k):
    x=cx-larg(s,FN,tam)/2 if esq_ is None else esq_;return escreve(letras(s,FN,tam,x,y),t0,t1,w,cor,**k)
arco=lambda cx,cy,rx,ry,a,b,n=60:np.stack([cx+rx*np.cos(np.radians(np.linspace(a,b,n))),cy+ry*np.sin(np.radians(np.linspace(a,b,n)))],1)
def curva(P,n=24):                            # Catmull-Rom
    P=np.array(P,'f4');Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        u=np.linspace(0,1,n)[:,None];a,b,c,d=Q[i-1:i+3];o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.concatenate(o)
FIM=26.
if __name__=='__main__':
    # A: a cartinha (centro 0,0)
    q=txt('Querido',-60,-420,190,25.35,25.98,11);T_q=(T>25)&(T<27)
    txt('Papai Noel,',10,-215,190,.02,1.05,11)
    txt('esse ano eu fui',0,20,150,1.25,2.05,9);txt('bonzinho.',0,190,190,2.12,2.85,11)
    txt('só assinei',-60,420,170,3.2,3.95,10);txt('uns contratos',20,600,170,4.0,4.95,10)
    txt('sem ler.',0,840,260,5.5,6.42,16,1);escreve([curva([(-330,925),(-100,905),(140,915),(330,890)])],6.44,6.62,13,1)
    # B: a lista (centro 1500,0)
    n=1500;hat=curva([(n-190,-520),(n-150,-690),(n-40,-820),(n+110,-850),(n+215,-770),(n+262,-640)]);hb=curva([(n+262,-640),(n+190,-720),(n+150,-640),(n+178,-520)])
    S=[hat,hb,arco(n+268,-600,42,42,-90,275),curva([(n-225,-520),(n-240,-470),(n-215,-430),(n,-418),(n+205,-430),(n+232,-470),(n+215,-520),(n,-532),(n-225,-520)]),
       arco(n-78,-335,54,54,180,545),arco(n+78,-335,54,54,180,545),curva([(n-24,-338),(n,-352),(n+24,-338)]),arco(n-78,-332,8,8,0,360,14),arco(n+78,-332,8,8,0,360,14),
       arco(n,-262,30,24,150,400),curva([(n,-222),(n-60,-250),(n-130,-225),(n-165,-240)]),curva([(n,-222),(n+60,-250),(n+130,-225),(n+165,-240)]),arco(n,-190,34,20,10,170),
       curva([(n-212,-425),(n-250,-300),(n-235,-180),(n-190,-90),(n-120,-60),(n-90,-10),(n-20,20),(n+30,0),(n+90,-20),(n+130,-70),(n+200,-100),(n+238,-190),(n+250,-300),(n+212,-425)])]
    escreve(S,7.55,9.2,9)
    hac=[];poly=np.concatenate([hat,hb]).astype('f4').reshape(-1,1,2)
    for u in range(-60,60):
        p=np.array([[n+30+u*16+k*.75,-690-k] for k in np.arange(-330,330,5)]);d=np.array([cv2.pointPolygonTest(poly,(float(a),float(b)),True)>9 for a,b in p])
        if d.sum()>5:g=p[d];hac.append(g if u%2 else g[::-1])
    escreve(hac,8.6,9.3,8,2,forca=.85)
    for i,(s,a) in enumerate((('foi bonzinho',9.35),('comeu uva passa',10.25),('leu o contrato',11.2))):
        y=230+i*190;x=n-430;bx=[curva([(x,y-88),(x+88,y-84)],14),curva([(x+88,y-84),(x+86,y+4)],14),curva([(x+86,y+4),(x-3,y)],14),curva([(x-3,y),(x,y-88)],14)]
        escreve(bx,a,a+.16,8);txt(s,0,y,118,a+.18,a+.62,8,esq_=x+135)
        if i<2:escreve([curva([(x+14,y-44),(x+38,y-8),(x+72,y-70),(x+118,y-128)])],a+.66,a+.80,13)
    escreve([curva([(x-28,y-118),(x+45,y-40),(x+122,y+34)]),curva([(x+124,y-124),(x+40,y-40),(x-34,y+40)])],12.5,12.78,20,1)
    # C: a árvore (centro 1500,2500): o texto do contrato
    L='contrato multa de 50% renovação automática por igual período sem aviso prévio foro da comarca do contratante fidelidade de 24 meses reajuste anual a critério da contratada juros e correção vencimento antecipado das parcelas rescisão unilateral sem direito a reembolso cessão a terceiros sem consentimento garantia excluída limitação de responsabilidade '.split()*4
    cx,cy=1500,2500;NL=17;LIN=[];j=0
    for i in range(NL):
        lw=90+i*47;y=cy-600+i*74;s=''
        while 1:
            c=(s+' '+L[j]).strip()
            if s and abs(larg(c,FK,54)-lw)>abs(larg(s,FK,54)-lw):break
            s=c;j+=1
        tam=max(26,min(74,54*lw/larg(s,FK,54)));t0=15.75+i*.095
        escreve(letras(s,FK,tam,cx-larg(s,FK,tam)/2,y),t0,t0+.34,4.2,0,giz=i%4==1,forca=1.1);LIN.append((y,lw,t0))
    # D: o recado
    txt('Em 2027,',cx,cy+905,165,21.35,21.95,10);txt('leia antes',cx,cy+1085,190,22.0,22.6,12,1);txt('de assinar.',cx,cy+1265,190,22.62,23.25,12,1)
    txt('Feliz Natal,  @clausa.app',cx,cy+1420,84,23.4,24.1,6)
    # fundo do quadro
    h,w=H//2,W//2;b=.5*ruido(h,w,700,3)+.5*ruido(h,w,120,3)
    r=rg.random((h,w)).astype('f4');esf=0
    for a,s in((18,60),(-35,45),(75,50)):
        k=np.zeros((2*s+1,)*2,'f4');cv2.line(k,(int(s-s*np.cos(np.radians(a))),int(s-s*np.sin(np.radians(a)))),(int(s+s*np.cos(np.radians(a))),int(s+s*np.sin(np.radians(a)))),1.,1);q=cv2.filter2D(r,-1,k/k.sum());q=(q-q.mean())/q.std();esf=esf+np.maximum(0,q)*ruido(h,w,420)**2
    esf=esf/esf.max()
    ft=Image.new('L',(w,h));d=ImageDraw.Draw(ft)
    for i in range(46):d.text((rg.integers(0,w),rg.integers(0,h)),str(rg.choice(['cláusula 7ª','§ 2º','multa','art. 413','30 dias','vigência','foro','2026','R$','assinatura'])),font=ImageFont.truetype(FN,int(rg.integers(60,150))),fill=int(rg.integers(60,150)))
    gh=cv2.GaussianBlur(np.asarray(ft).astype('f4')/255,(0,0),2.2)*ruido(h,w,60)
    lum=.115+.055*b+.085*esf+.10*gh;lum=cv2.resize(lum,(W,H),interpolation=cv2.INTER_LINEAR)+grao*.0065
    F=np.clip(lum[...,None]*np.array([.92,1.0,1.10],'f4')*255,0,255).astype('u1')
    np.savez('quadro.npz',A=A,T=T.astype('f4'),C=C,F=F);pickle.dump(dict(CAM=CAM,LIN=LIN),open('cam.pkl','wb'));print(W,H,len(CAM))
    v=F.astype('f4')/255;a=(A/255.)[...,None];cc=np.array([[.95,.93,.88],[1,.74,.30],[.86,.24,.20]])[C];v=v*(1-a)+cc*a;Image.fromarray((v*255).astype('u1')).resize((W//3,H//3),1).save('o.jpg',quality=90)
