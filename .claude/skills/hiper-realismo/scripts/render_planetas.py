# Exemplo completo (Reel dos planetas, 22/12/2026). Uso: PASTA=... TEXTURAS=... python3 render_planetas.py prep 1 5 9  (segundos de teste)
# Sem números = vídeo inteiro. Precisa do rastreia.py antes e das texturas 8k do Solar System Scope (CC BY 4.0, dar crédito).
import sys,os,math,cv2,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
D=os.environ['PASTA'].rstrip('/')+'/';TX=os.environ['TEXTURAS'].rstrip('/')+'/'
W,Hh,FPS=1080,1920,30;DUR=15.2;AT=2.5;S0=4.5;VEL=.75;N=int(DUR*FPS);cv2.setNumThreads(1)
def suave(x): x=min(1,max(0,x));return x*x*(3-2*x)
JX,JY=540.,790.
RP=480;CS=2*RP+20
def preparo():
    rd=lambda n:cv2.resize(cv2.imread(TX+n),(3072,1536),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    dia,nuv,noi=rd('8k_earth_daymap.jpg'),rd('8k_earth_clouds.jpg'),rd('8k_earth_nightmap.jpg')
    yy,xx=np.mgrid[0:CS,0:CS].astype(np.float32);x=(xx-CS/2)/RP;y=(yy-CS/2)/RP;r2=x*x+y*y
    z=np.sqrt(np.clip(1-r2,0,1));ti=.02;py=-y*math.cos(ti)+z*math.sin(ti);pz=y*math.sin(ti)+z*math.cos(ti)
    lon=np.arctan2(x,pz)+.52;lat=np.arcsin(np.clip(py,-1,1))
    mu=((lon/(2*math.pi)+.5)%1*3071).astype(np.float32);mv=((.5-lat/math.pi)*1535).astype(np.float32)
    s=lambda t:cv2.remap(t,mu,mv,cv2.INTER_LINEAR)
    c,cl,nl=s(dia),s(nuv)[...,:1],s(noi)
    L=np.array([-.72,.46,.52]);L/=np.linalg.norm(L)
    d=np.clip(x*L[0]-y*L[1]+z*L[2],0,1)[...,None]
    terra=np.clip((c[...,2:3]-c[...,:1]+.10)/.10,0,1);pad=np.clip(.40*(1-terra)+.12*terra+.10*np.clip(c.mean(2,keepdims=True),0,1)+cl*.95,0,1)
    pal=np.array([1.,.86,.70],np.float32)
    rim=((1-z)**2.2)[...,None]
    cor=pal*(.07+.80*pad)*(.02+1.05*d)+pal*rim*(1.05*d**1.3)
    cor+=np.clip(nl-.22,0,1)*(1-d)**1.5*np.array([.85,.95,1.])*.9
    q_=np.clip((y+.15)/.80,0,1);fade=1-q_*q_*(3-2*q_)                     # metade de baixo some na névoa
    q_=np.clip((x+.10)/.90,0,1);lado=1-q_*q_*(3-2*q_)                          # lado de fora também
    a=np.clip((1-np.sqrt(r2))*RP/1.6,0,1)
    np.save(D+'pl.npy',(cor*(fade*lado*a)[...,None]).astype(np.float32))
    # veias: valor e distância até a origem
    r=np.random.default_rng(21);S=1200;v=np.zeros((S,S),np.float32);T=np.full((S,S),9999,np.float32);seg=[]
    def galho(x,y,an,comp,dist,esp,cur,niv):
        tot=comp
        while comp>0:
            an+=cur+r.normal(0,.13);p=r.uniform(5,10);nx,ny=x+math.cos(an)*p,y+math.sin(an)*p
            seg.append((x,y,nx,ny,dist,esp*(.05+.95*comp/tot)));x,y=nx,ny;dist+=p;comp-=p
            if niv<3 and dist>45 and r.random()<.085:
                sg=r.choice([-1,1]);galho(x,y,an+sg*r.uniform(.35,.8),comp*r.uniform(.35,.7),dist,esp*(.05+.95*max(0,comp)/tot)*.8,-sg*.01,niv+1)
    for lado_ in(-1,1):
        for g,c_,q in((-50,.010,360),(-30,.003,300),(-10,-.004,330),(8,-.006,360),(24,-.004,330),(48,-.006,270),(74,.0,220)):
            g=math.radians(g+r.uniform(-6,6));an=g if lado_>0 else math.pi-g
            galho(0,0,an,q*r.uniform(.85,1.15),0,1.0,c_*lado_,0)
    for x0,y0,x1,y1,ds,e in sorted(seg,key=lambda s:-s[4]):
        p0=(int((x0+S/2)*16),int((y0+S/2)*16));p1=(int((x1+S/2)*16),int((y1+S/2)*16));th=2 if e>.6 else 1
        t=np.zeros((1,));cv2.line(v,p0,p1,float(min(1,.06+1.0*e)),th,cv2.LINE_AA,4);cv2.line(T,p0,p1,float(ds),th+8,cv2.LINE_8,4)
    np.save(D+'veia.npy',np.stack([v,T]))
    # nuvens finas (ruído esticado na horizontal)
    def fb(sd,gx,gy,o=7,g_=.55):
        r=np.random.default_rng(sd);n=np.zeros((1200,2000),np.float32);am=1;tt=0
        for k in range(o): n+=am*cv2.resize(r.random((gy*2**k+3,gx*2**k+3)).astype(np.float32),(2000,1200),interpolation=cv2.INTER_CUBIC);tt+=am;am*=g_
        n/=tt;return (n-n.mean())/n.std()
    y2,x2=np.mgrid[0:1200,0:2000].astype(np.float32)
    w1,w2=fb(5,3,3,4),fb(6,3,3,4);a_,b_=fb(3,3,4,8,.50),fb(8,2,6,8,.54)
    w_=lambda n,k:cv2.remap(n,x2+w1*k,y2+w2*k*.45+x2*.10,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    np.save(D+'nuv.npy',np.stack([w_(a_,34),w_(b_,26)]).astype(np.float32))
def texto():
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',60);im=Image.new('RGBA',(W,240));d=ImageDraw.Draw(im)
    d.multiline_text((W/2,120),os.environ.get('TXT','POV: você tentou\ncancelar a academia'),font=f,fill='white',anchor='mm',align='center',spacing=8,stroke_width=5,stroke_fill='black')
    return np.array(im).astype(np.float32)[...,[2,1,0,3]]
G={}
def ini():
    for k,n in dict(PL='pl',VE='veia',NU='nuv',H='H6',SH='sh6').items(): G[k]=np.load(D+n+'.npy')
    G['T']=texto();G['c']={};G['pts']=np.loadtxt(D+'pts.txt')
    H=G['H'];o=np.array([360,530,1.]);c=(H@o)[:,:2];an=np.arctan2(H[:,1,0],H[:,0,0]);es=np.log(np.hypot(H[:,0,0],H[:,1,0]))
    f_=lambda v:np.convolve(np.pad(v,40,mode='edge'),KG,'valid')
    KG=np.exp(-(np.arange(-40,41)/11.)**2/2);KG/=KG.sum()
    G['P']=np.stack([f_(c[:,0]),f_(c[:,1]),f_(an),f_(es)],1)   # caminho da câmera sem o tremor, com o movimento de verdade
    v,T=G['VE'];G['yx']=np.mgrid[0:Hh,0:W].astype(np.float32)
TW=[0,1.68,1.95,2.6,3.5,6,8,9,9.5,10.0,10.5,11.5,13.5];WW=[0,0,8,20,28,28,38,46,50,64,70,76,80]   # largura do clarão medida na referência
def quadro(f):
    tr=f/FPS;t=tr-AT;t=t if t<3.5 else min(t+(t-3.5)*.4,t+1.07);sy,sx_=G['yx']
    # quadro original correspondente (velocidade real) + movimento suavizado
    s=float(np.interp(tr*VEL+S0,G['pts'],np.arange(550)));k0=int(s);a=s-k0;cx_,cy_,th_,ls=G['P'][k0]*(1-a)+G['P'][k0+1]*a
    e_=math.exp(ls);C,S_=e_*math.cos(th_),e_*math.sin(th_)
    Hs=np.array([[C,-S_,cx_-C*360+S_*530],[S_,C,cy_-S_*360-C*530],[0,0,1]])
    Z=1.5*1.06;S=np.array([[1/Z,0,360-540/Z],[0,1/Z,640-960/Z],[0,0,1]]);inv=np.linalg.inv(Hs)@S
    k=np.arange(max(0,round(s)-3),round(s)+4);sh=G['SH'][k];w=np.exp(-((k-s)/1.25)**2/2)*(sh/sh.max())**1.5;w/=w.sum()
    bg=np.zeros((Hh,W,3),np.float32)
    for a_,b_ in zip(k,w):
        if b_<.015: continue
        if a_ not in G['c']:
            if len(G['c'])>9: G['c'].pop(min(G['c'],key=lambda q:-abs(q-s)))
            G['c'][a_]=cv2.imread(D+'s/%04d.png'%a_)
        bg+=cv2.warpAffine(G['c'][a_],np.float32((G['H'][a_]@inv)[:2]),(W,Hh),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*b_
    # máscara das árvores deste quadro (verde), preenchida para baixo
    g=cv2.GaussianBlur(bg,(0,0),1.6);m=((g[...,1]-g[...,0]>7)&(g[...,1]>19)).astype(np.uint8);m[:900]=0;m[1600:]=1
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((21,21),np.uint8));n_,l,st,_=cv2.connectedComponentsWithStats(m);m=(l==l[1800,540]).astype(np.uint8)
    m[np.arange(Hh)[:,None]>np.argmax(m>0,0)[None]+60]=1
    dn=cv2.GaussianBlur(m.astype(np.float32),(0,0),9)                 # miolo sólido; na borda vale o brilho de cada folha
    miolo=np.clip((dn-.86)/.13,0,1);gg=cv2.GaussianBlur(bg,(0,0),.9)
    folha=np.clip((np.maximum(gg[...,1],gg[...,2])-17)/20,0,1)*np.clip((gg[...,1]-gg[...,0]-1)/6,0,1)*np.clip(dn/.12,0,1)
    ar=np.maximum(miolo,folha)[...,None]
    ceu=cv2.GaussianBlur(cv2.bilateralFilter(bg,7,14,5),(0,0),1.)/255*1.0+np.array([.026,.014,.007],np.float32)
    bl=cv2.GaussianBlur(bg,(0,0),1.6);cena=np.clip((bg+(bg-bl)*.35)/255*1.02,0,1);cena=cena*.88+cena.mean(2,keepdims=True)*.12
    # coordenadas do MUNDO para cada pixel: planetas, nuvem e luz ficam presos no céu
    B=np.array([[1.6,0,JX-405*1.6],[0,1.6,JY-534*1.6],[0,0,1]]);Q=(B@inv).astype(np.float32);Qi=np.linalg.inv(B@inv)
    xx=Q[0,0]*sx_+Q[0,1]*sy+Q[0,2];yy=Q[1,0]*sx_+Q[1,1]*sy+Q[1,2]
    mm=lambda M:np.float32((Qi@np.vstack([M,[0,0,1]]))[:2])
    # planetas (o da direita é o espelho do da esquerda)
    R=150.;op=.47
    ap=min(1,tr/(1.7+AT));sep=R*(1.0+.24*(1-suave(ap)*.35-ap*.65))        # chegam, encostam na borda e param: um não entra no outro
    e=R/RP;pls=[]
    for sx in(-1,1):
        P=G['PL'] if sx>0 else G['PL'][:,::-1]
        M=np.float32([[e,0,JX+sx*sep-CS/2*e],[0,e,JY-CS/2*e]]);pls.append(cv2.warpAffine(P,mm(M),(W,Hh),flags=cv2.INTER_LINEAR))
    pl=cv2.GaussianBlur(np.maximum(*pls),(0,0),1.15)*op*suave((tr+.35)/.8);pl=pl+cv2.GaussianBlur(pl,(0,0),26)*.16
    # névoa fina passando na frente
    na,nb=G['NU'];M=np.float32((np.array([[1,0,460+tr*9],[0,1,-560],[0,0,1]])@Q)[:2])
    wn=lambda n:cv2.warpAffine(n,M,(W,Hh),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
    na,nb=wn(na),wn(nb)
    topo=JY+78+.13*np.clip(xx-540,-900,900)                                   # borda de cima inclinada, como na referência
    dens=np.clip((yy-topo+na*46)/330,0,1);dens=dens*dens*(3-2*dens)
    dens*=1-np.clip((yy-1230-nb*45)/230,0,1)**1.2*.92;dens=np.clip(dens*(.62+.30*nb+.12*na),0,1)*.34
    tom=np.clip(.95+.10*nb+.08*na-.45*np.clip((yy-topo-190)/380,0,1),.15,1.3)
    lz=ceu+pl
    larg=np.interp(t,TW,WW)*.78;dx,dy=xx-JX,yy-JY;luz=np.zeros((Hh,W,3),np.float32)
    amb=larg/110
    nuvem=tom[...,None]*np.array([.330,.285,.250],np.float32)
    if larg>.5:
        pis=1+.035*math.sin(t*19)+.025*math.sin(t*31+1)
        d=np.sqrt(dx*dx+(dy*1.32)**2);dc=np.sqrt(dx*dx+(dy*1.32)**2)
        for c,(esc,fo) in enumerate(((.80,.74),(.91,.90),(1.,1.))):
            u=d/(larg*.8*esc);luz[...,c]=10*pis*(1+u*u)**-1.6+fo*(.10+.30*amb)*np.exp(-d/(larg*3.2+30))
        # veias
        Lg=75*suave((t-1.7)/1.2)+30*suave((t-3)/4)+330*suave((t-7.0)/3.0)   # o raio começa no toque
        if Lg>2:
            v,T=G['VE'];m=v*np.clip((Lg-T)/50,0,1);z=R/205;M=np.float32([[z,0,JX-600*z],[0,z,JY-600*z]])
            m=cv2.warpAffine(m,mm(M),(W,Hh),flags=cv2.INTER_LINEAR);b=cv2.GaussianBlur(m,(0,0),.8)
            fx=b*.75+cv2.GaussianBlur(m,(0,0),3.5)*.7+cv2.GaussianBlur(m,(0,0),14)*.9
            dd_=np.minimum(np.hypot(xx-JX-sep,dy),np.hypot(xx-JX+sep,dy));vm=np.clip((R-dd_)/8,0,1);vm=np.where(dy>0,1,vm)[...,None]
            fx*=(1+.12*math.sin(t*14))*(1-.25*suave((t-11)/2))
            luz+=fx[...,None]*np.array([.55,.78,1.],np.float32)*(.55+.32*suave((t-7)/2))*vm
        nuvem=nuvem+tom[...,None]*np.array([.60,.80,1.],np.float32)*(.80*amb**.8*np.exp(-d/(larg*4.5+130)))[...,None]
    lz=lz*(1-dens[...,None])+nuvem*dens[...,None]
    ceu_f=1-(1-np.clip(lz,0,1))*np.exp(-luz*(1-.25*dens[...,None]))
    # árvores iluminadas pela luz
    dist=np.sqrt(dx*dx+dy*dy);il=(amb**1.4)*np.exp(-np.clip(dist-450,0,None)/420)[...,None]
    cena=1-np.exp(-cena*(1+3.2*il*np.array([.75,.9,1.],np.float32)))*(1-.0) if False else np.clip(cena*(1+1.5*il*np.array([.75,.9,1.],np.float32)),0,1)
    out=ceu_f*(1-ar)+cena*ar+ar*(1-np.exp(-cv2.GaussianBlur(luz,(0,0),9)*.10))*.7
    out*=1-.10*amb*(1-np.clip(out.max(2,keepdims=True)-.6,0,.4)/.4)
    if t>13.2: out*=1-suave((t-13.2)/.4)
    out=out*255;h=240;y0=1095+20-h//2;al=G['T'][...,3:]/255*(1-suave((t-13.2)/.4))
    out[y0:y0+h]=out[y0:y0+h]*(1-al)+G['T'][...,:3]*al
    r=np.random.default_rng(f);gr=cv2.GaussianBlur(r.normal(0,1,(Hh,W)).astype(np.float32),(0,0),.8);out+=gr[...,None]*2.6*(1-.6*np.clip(out/255,0,1))+(r.random((Hh,W,1),np.float32)-.5)
    cv2.imwrite(D+'out/%04d.png'%f,np.clip(out+.5,0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1])
if __name__=='__main__':
    os.makedirs(D+'out',exist_ok=True)
    if 'prep' in sys.argv: preparo();sys.argv.remove('prep')
    fs=[int(float(a)*FPS) for a in sys.argv[1:]] or range(N)
    with Pool(4,ini) as p: p.map(quadro,fs,chunksize=4 if len(fs)>20 else 1)
