import os,sys,glob,subprocess as sp,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from tl import *
AQ=os.path.dirname(os.path.abspath(__file__));os.chdir(AQ);cv2.setNumThreads(1);W,H=1080,1920
R3=os.path.expanduser('~/b3d/carro/');IN='/usr/share/fonts/opentype/inter/InterDisplay-'
FT={'bc':'fonte/bc.ttf','b7':'fonte/bc7.ttf','is':'fonte/is.ttf','dg':'fonte/dg.ttf','lt':IN+'Light.otf','bd':IN+'Bold.otf','md':IN+'Medium.otf','sb':IN+'SemiBold.otf'}
MF=np.array([.965,.94,.89],'f4');DO=np.array([1.,.73,.30],'f4');VM=np.array([1.,.20,.12],'f4');AZ=np.array([.04,.075,.135],'f4')
yy,xx=np.mgrid[0:H,0:W].astype('f4');s_=lambda u:(lambda x:x*x*(3-2*x))(min(1.,max(0.,u)));out=lambda t,k=9:0. if t<=0 else 1-float(np.exp(-k*t))
mola=lambda t,w=13,z=.62:0. if t<=0 else float(1-np.exp(-z*w*t)*(np.cos(w*np.sqrt(1-z*z)*t)+z/np.sqrt(1-z*z)*np.sin(w*np.sqrt(1-z*z)*t)))
def sobre(v,im,al,x,y):
    h,w=al.shape;x,y=int(round(x)),int(round(y));a,b,c,d=max(0,y),min(H,y+h),max(0,x),min(W,x+w)
    if a>=b or c>=d:return
    A=al[a-y:b-y,c-x:d-x,None];v[a:b,c:d]=v[a:b,c:d]*(1-A)+(im if im.ndim==1 else im[a-y:b-y,c-x:d-x])*A
T_={}
def tx(s,fo,tam):        # máscara da palavra, com folga
    k=(s,fo,tam)
    if k not in T_:
        F=ImageFont.truetype(FT[fo],tam);b=F.getbbox(s);w=int(F.getlength(s));pad=tam//3;m=Image.new('L',(w+2*pad,int(tam*1.5)));ImageDraw.Draw(m).text((pad,int(tam*1.12)),s,font=F,fill=255,anchor='ls');T_[k]=(np.asarray(m).astype('f4')/255,w,pad)
    return T_[k]
def cabe(s,fo,larg,mx=400):
    F=ImageFont.truetype(FT[fo],100);return int(min(mx,larg/F.getlength(s)*100))
def raio(m,L):
    return cv2.blur(m,(L*2+1,1)) if L>=1 else m
def linha(v,s,y,t,sai=None,cor=MF,tam=None,larg=900,cx=540,fo='bc',lado=1,mx=400,brilho=0):
    """letra grande e inclinada: entra e sai com borrão de velocidade. y = linha de base"""
    if t<=0 or (sai is not None and sai>.16):return
    tam=tam or cabe(s,fo,larg,mx);m,w,p=tx(s,fo,tam);e=out(t,17);dx=-lado*(1-e)*620;L=abs((1-e)*620*17/60)*.9;o=min(1,t/.05)
    if sai is not None and sai>0:q=(sai/.16)**2;dx+=lado*q*1100;L=max(L,2*sai/.16**2*1100/60*.7);o*=1-q
    z=1+.018*min(t,3);
    if L>1.5:m=np.pad(m,((0,0),(int(L)+4,)*2));dx-=int(L)+4
    m=raio(m,int(L))
    if abs(z-1)>.001:h_,w_=m.shape;m=cv2.warpAffine(m,np.float32([[z,0,w_/2*(1-z)],[0,z,h_/2*(1-z)]]),(w_,h_))
    if brilho:
        g=cv2.GaussianBlur(cv2.resize(np.pad(m,60),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),7);g=cv2.resize(g,None,fx=4,fy=4)*brilho;x0,y0=int(cx-w/2-p+dx-60),int(y-tam*1.12-60);h,w2=g.shape;a,b,c,d=max(0,y0),min(H,y0+h),max(0,x0),min(W,x0+w2)
        if a<b and c<d:v[a:b,c:d]+=(g[a-y0:b-y0,c-x0:d-x0,None]*cor*o)
    sobre(v,cor,np.clip(m,0,1)*o,cx-w/2-p+dx,y-tam*1.12)
def frase(v,W_,t,sai=None,x0=92):
    """sobre o rosto: cada palavra nasce de uma barra branca. W_=[(t,texto,fonte,tam,linha_y,x)]"""
    o=1 if sai is None or sai<=0 else max(0,1-sai/.09)
    if o<=0:return
    for a,s,fo,tam,y,x in W_:
        u=t-a
        if u<=0:continue
        m,w,p=tx(s,fo,tam);h=int(tam*.86);yb=y-int(tam*.76);k1=out(u,34);k2=0 if u<.075 else out(u-.075,26)
        vis=np.clip((k2*(w+20)-(np.arange(m.shape[1])-p+10))/6,0,1).astype('f4');M_=m*vis*o
        sm=cv2.GaussianBlur(np.pad(M_,30),(0,0),11)*.62;sobre(v,np.zeros(3,'f4'),np.clip(sm,0,.7),x-p-30,y-tam*1.12-24);sobre(v,np.ones(3,'f4')*np.array([1,.99,.96],'f4'),M_,x-p,y-tam*1.12)
        a_,b_=int(x+k2*w),int(x+k1*w)
        if b_-a_>3 and k2<.985:sobre(v,np.ones(3,'f4'),np.ones((h,b_-a_),'f4')*o,a_,yb)
# ---------- rosto
VD={}
S0={'a':4.2,'b':1.6,'c':23.7};GR=None
def rosto(k,f):
    n,a,_=P[k];i=int(round((a-S0[n]+(f-I[k])/60)*60))
    if n not in VD:VD.clear();VD[n]=[cv2.VideoCapture(f's{n}.mp4'),-1,None]
    c=VD[n]
    if i<c[1] or i>c[1]+120:c[0].set(1,i);c[1]=i-1
    while c[1]<i:
        ok,im=c[0].read();c[1]+=1
        if ok:c[2]=im
    r=c[2][...,::-1].astype('f4')/255;l=r**2.2;Y=(l@np.array([.21,.72,.07],'f4'))[...,None];sb=np.clip(1-Y*7,0,1)
    l=l*(1+.75*sb)*1.06;l=Y+(l-Y)*1.04 if False else l;v=np.clip(l,0,1.4);v=v/(1+np.maximum(0,v-.72)*.55);v=np.clip(v,0,1)**(1/2.2);v=v*np.array([1.015,1.,.985],'f4')+sb*np.array([-.004,.002,.012],'f4');return v
def cam(v,z,cx=540,cy=640,dx=0,dy=0,borr=0):
    o=cv2.warpAffine(v,np.float32([[z,0,cx*(1-z)+dx],[0,z,cy*(1-z)+dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE) if dy>50 else cv2.warpAffine(v,np.float32([[z,0,cx*(1-z)+dx],[0,z,cy*(1-z)+dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if borr>1.2:
        q=cv2.resize(o,(W//2,H//2),interpolation=cv2.INTER_AREA);ac=q*0;zz=np.linspace(1-borr*.012,1+borr*.012,9)
        for g in zz:ac+=cv2.warpAffine(q,np.float32([[g,0,cx/2*(1-g)],[0,g,cy/2*(1-g)]]),(W//2,H//2),borderMode=cv2.BORDER_REFLECT)
        o=cv2.resize(ac/9,(W,H))
    return o
PE=(1-.58*np.clip((yy-820)/520,0,1)**.9)[...,None];VI=(1-.30*np.clip((np.hypot((xx-540)/760,(yy-820)/1150)-.55)/.6,0,1))[...,None]
def ped(f,k=None,z=1.,esc=1):
    k=max(i for i in range(len(P)) if I[i]<=f) if k is None else k;t=(f-I[k])/60;v=cam(rosto(k,f),z*(1+.016*t));return v*(PE if esc else 1)*VI
# ---------- carro
CC={}
def png(p):
    if p not in CC:
        a=cv2.imread(p)
        if a is None:return None
        if len(CC)>12:CC.pop(next(iter(CC)))
        CC[p]=cv2.resize(a[...,::-1],(W,H),interpolation=cv2.INTER_CUBIC).astype('f4')/255
    return CC[p]
DIS=None
def carro(tk,t,mx):          # 30 q/s renderizados -> 60 com fluxo óptico
    q=min(mx,max(0,t*60));a=int(q//2)*2;w=(q-a)/2;nome=lambda n:f'{R3}{tk}/{n:04d}.png'
    A_=png(nome(a));B_=png(nome(min(mx,a+2))) if w>.02 else None
    if A_ is None:     # ainda renderizando: usa o mais próximo (só na prévia)
        g=sorted(glob.glob(f'{R3}{tk}/*.png'),key=lambda p:abs(int(p[-8:-4])-a));A_=png(g[0]) if g else np.zeros((H,W,3),'f4');B_=None
    if B_ is None:return A_.copy()
    if tk=='A' and q<30:return (A_ if w<.5 else B_).copy()      # faróis piscando: sem fluxo
    k=('fl',tk,a)
    if k not in CC:
        g=[cv2.cvtColor((cv2.resize(x,(W//2,H//2),interpolation=cv2.INTER_AREA)*255).astype('u1'),cv2.COLOR_RGB2GRAY) for x in(A_,B_)];d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);CC[k]=cv2.resize(d.calc(g[0],g[1],None),(W,H))*2
    F=CC[k];a1=cv2.remap(A_,xx-F[...,0]*w,yy-F[...,1]*w,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);b1=cv2.remap(B_,xx+F[...,0]*(1-w),yy+F[...,1]*(1-w),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return a1*(1-w)+b1*w
# ---------- partículas
NU=np.load(R3+'nuvem.npz');CA=np.load(R3+'camA.npy');NP=len(NU['x']);rg=np.random.default_rng(8);RN=rg.random((NP,4)).astype('f4');FO=42/36*1920
def proj(V):
    x=NU['x']@V[:3,:3].T+V[:3,3];n=NU['n']@V[:3,:3].T;z=-x[:,2];vw=-x/np.linalg.norm(x,axis=1)[:,None];fr=np.abs((n*vw).sum(1));return np.stack([540+FO*x[:,0]/z,960-FO*x[:,1]/z],1),z,fr
def orb(az,R,h,al=(0,-.3,1.02),roll=0):
    p=np.array([R*np.sin(az),-R*np.cos(az),h]);d=np.array(al,float)-p;d/=np.linalg.norm(d);r=np.cross(d,[0,0,1]);r/=np.linalg.norm(r);u=np.cross(r,d);M_=np.eye(4);c,s=np.cos(roll),np.sin(roll);r,u=r*c+u*s,-r*s+u*c;M_[0,:3],M_[1,:3],M_[2,:3]=r,u,-d;M_[:3,3]=-M_[:3,:3]@p;return M_
def pinta(v,p,cor,w,glow=.9,vel=None):
    """soma pontos de luz (p: Nx2 px, cor: Nx3, w: N); vel = rastro"""
    pts=[(p,1.)] if vel is None else [(p-vel*k,.42) for k in(0,.33,.66,1.)];ac=np.zeros((H*W,3),'f4')
    for q,g in pts:
        x0=np.floor(q[:,0]).astype(int);y0=np.floor(q[:,1]).astype(int);ok=(x0>=0)&(x0<W-1)&(y0>=0)&(y0<H-1);fx,fy=(q[:,0]-x0)[ok],(q[:,1]-y0)[ok];i=(y0*W+x0)[ok];c=cor[ok]*(w[ok]*g)[:,None]
        for di,u in((0,(1-fx)*(1-fy)),(1,fx*(1-fy)),(W,(1-fx)*fy),(W+1,fx*fy)):
            for ch in range(3):ac[:,ch]+=np.bincount(i+di,c[:,ch]*u,H*W).astype('f4')
    ac=ac.reshape(H,W,3);g=cv2.resize(cv2.GaussianBlur(cv2.resize(ac,(270,480),interpolation=cv2.INTER_AREA),(0,0),3.2),(W,H));v+=1-np.exp(-(ac*1.15+g*glow))
def ruido(p,t,e=1.):
    x,y=p[:,0]/170,p[:,1]/170;return np.stack([np.sin(1.7*y+2.1*t)+.6*np.sin(3.1*y-1.3*x+3*t),np.cos(1.5*x-1.7*t)+.6*np.cos(2.7*x+1.9*y+2*t)],1)*e
CP=np.where((NU['g']==1)[:,None],DO,np.where((NU['g']==2)[:,None],np.array([.55,.62,.75],'f4'),np.array([1.,.74,.42],'f4'))).astype('f4')
def nuvem_carro(V):
    p,z,fr=proj(V);w=np.where(NU['g']==2,.16,.14+.75*(1-fr)**2.2)*(7/z)**2*1.45;return p,w.astype('f4')
def morfa(A,B,u,t,esp=300,desc=1.):       # A->B, com redemoinho no meio; cada ponto sai na sua hora
    d=np.clip((u*1.55-RN[:,0]*.55),0,1);e=d*d*(3-2*d);m=np.sin(np.pi*e);p=A*(1-e)[:,None]+B*e[:,None]+ruido(A+B*.3,t,1)*(m*esp*(.25+.75*RN[:,1]))[:,None];p[:,1]-=m*110*desc;return p,m
def alvo_marcador():
    k=NP;a=np.pi*(1.25)-RN[:,0]*np.pi*1.5;r=np.where(RN[:,1]<.55,395+8*(RN[:,2]-.5),np.where(RN[:,1]<.8,300+95*RN[:,2],430+4*RN[:,2]));t=np.where((RN[:,1]>=.55)&(RN[:,1]<.8),np.round(RN[:,0]*18)/18,RN[:,0]);a=np.pi*1.25-t*np.pi*1.5;r=np.where((RN[:,1]>=.55)&(RN[:,1]<.8),345+45*RN[:,2],r);return np.stack([GX+r*np.cos(a),GY-r*np.sin(a)],1).astype('f4')
GX,GY=540,985;GA=alvo_marcador()
def alvo_texto(m,x,y):
    ys,xs=np.nonzero(m>.5);i=(RN[:,2]*len(xs)).astype(int).clip(0,len(xs)-1);return np.stack([x+xs[i]+RN[:,0],y+ys[i]+RN[:,1]],1).astype('f4')
def preto():
    v=np.zeros((H,W,3),'f4')+np.array([.008,.010,.016],'f4');return v
def piso(v,t,o=1):
    y0=1290
    for i in range(1,12):
        y=int(y0+34*1.33**i-34+((t*20)%1)*0)
        if y<H:cv2.line(v,(0,y),(W,y),tuple((DO*.10*o).tolist()),1,cv2.LINE_AA)
    for i in range(-9,10):cv2.line(v,(540+i*60,y0),(540+i*330,H),tuple((DO*.08*o).tolist()),1,cv2.LINE_AA)
def arco(v,r,a0,a1,cor,esp):cv2.ellipse(v,(GX*8,GY*8),(int(r*8),int(r*8)),0,a0,a1,tuple(float(c) for c in cor),esp,cv2.LINE_AA,3) if a1>a0+.2 else None
def painel(t,val,o=1):          # velocímetro 0-90
    v=np.zeros((H,W,3),'f4');cv2.circle(v,(GX,GY),452,(.030,.034,.045),-1,cv2.LINE_AA);cv2.circle(v,(GX,GY),452,(.20,.17,.12),3,cv2.LINE_AA);cv2.circle(v,(GX,GY),285,(.012,.014,.020),-1,cv2.LINE_AA)
    arco(v,412,135,405,(.13,.12,.10),16);k=val/90;arco(v,412,135,135+270*k,DO,16)
    for i in range(0,91,5):
        a=np.radians(135+270*i/90);g=i%10==0;c=(DO if i<=val+.5 else MF*.45);r0=355 if g else 372;q=lambda r:(int((GX+r*np.cos(a))*8),int((GY+r*np.sin(a))*8));cv2.line(v,q(r0),q(392),tuple(float(x) for x in c),7 if g else 3,cv2.LINE_AA,3)
        if g:
            m,w,p=tx(str(i),'b7',46);sobre(v,(MF if i<=val+.5 else MF*.55),m,GX+318*np.cos(a)-w/2-p,GY+318*np.sin(a)-46*1.12+17)
    a=np.radians(135+270*k);d=np.array([np.cos(a),np.sin(a)]);n=np.array([-d[1],d[0]]);c=np.array([GX,GY]);po=np.array([c+d*378,c+d*205+n*8,c+d*205-n*8]);cv2.fillConvexPoly(v,(po*8).astype(int),tuple(float(x) for x in VM),cv2.LINE_AA,3)
    for s,cr in(('88',MF*.045),(f'{int(round(val)):02d}',DO)):
        m,w,p=tx(s,'dg',230);sobre(v,cr,m,GX-w/2-p-8,GY+112-230*1.12)
    m,w,p=tx('DIAS','b7',62);sobre(v,MF,m,GX-w/2-p,GY+196-62*1.12)
    g=cv2.resize(cv2.GaussianBlur(cv2.resize(np.maximum(v-.35,0),(270,480),interpolation=cv2.INTER_AREA),(0,0),5),(W,H));v=v+g*.9
    th=.20*np.sin(t*1.1-.6);z=.94+.03*t;X=np.float32([[z*np.cos(th),0,GX*(1-z*np.cos(th))],[z*.10*np.sin(th),z,GY*(1-z)-GX*z*.10*np.sin(th)]]);return cv2.warpAffine(v,X,(W,H))
def cartao(w,h,des):
    q=2;im=Image.new('RGBA',(w*q,h*q));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,w*q-1,h*q-1],34*q,fill=(250,247,240,255));des(d,q,im);a=np.asarray(im.resize((w,h),1)).astype('f4')/255;return a
F_=lambda f,t:ImageFont.truetype(FT[f],t)
def c_anuncio(d,q,im):
    g=sorted(glob.glob(R3+'A/*.png'));c=Image.open(min(g,key=lambda p:abs(int(p[-8:-4])-130))).convert('RGB');w,h=c.size;c=c.crop((0,int(h*.42),w,int(h*.42+w*.52))).resize((860*q,447*q),1);m=Image.new('L',c.size);ImageDraw.Draw(m).rounded_rectangle([0,0,c.size[0]-1,c.size[1]-1],22*q,fill=255);im.paste(c,(30*q,30*q),m)
    d.text((40*q,532*q),'Carro usado, único dono',font=F_('bd',56*q),fill=(18,30,54),anchor='lm');d.text((40*q,594*q),'"Era do meu primo. Só usava domingo."',font=F_('md',36*q),fill=(96,92,86),anchor='lm');d.text((880*q,594*q),'anúncio fictício',font=F_('md',22*q),fill=(160,154,144),anchor='rm')
def c_lista(n):
    def g(d,q,im):
        d.text((56*q,86*q),'No contrato, procura:',font=F_('bd',54*q),fill=(18,30,54),anchor='lm')
        for i,s in enumerate(('"no estado em que se encontra"','prazo pra reclamar','transferência')):
            y=(200+118*i)*q;on=i<n;d.rounded_rectangle([56*q,y-30*q,116*q,y+30*q],15*q,fill=(201,150,62) if on else (228,222,210))
            if on:d.line([(70*q,y),(82*q,y+13*q),(103*q,y-14*q)],fill=(255,252,242),width=8*q,joint='curve')
            d.text((146*q,y),s,font=F_('sb',44*q),fill=(18,30,54) if on else (150,146,138),anchor='lm')
    return g
def c_doc(novo):
    def g(d,q,im):
        d.rounded_rectangle([0,0,760*q-1,120*q],34*q,fill=(16,30,58));d.rectangle([0,70*q,760*q,120*q],fill=(16,30,58));d.text((44*q,62*q),'Transferência de propriedade',font=F_('bd',42*q),fill=(247,240,226),anchor='lm');d.text((44*q,158*q),'documento fictício',font=F_('md',24*q),fill=(150,144,132),anchor='lm')
        for y,l,s in((230,'Veículo','carro usado'),(350,'Sai do nome de','primo do vendedor'),(470,'Vai pro nome de',novo)):
            d.text((44*q,(y-28)*q),l,font=F_('md',26*q),fill=(140,134,124),anchor='lm');d.text((44*q,(y+16)*q),s,font=F_('bd',46*q),fill=(18,30,54) if s!='VOCÊ' else (170,112,26),anchor='lm');d.line([44*q,(y+52)*q,716*q,(y+52)*q],fill=(222,214,200),width=2*q)
    return g
KA={}
def car(k,w,h,des):
    if k not in KA:KA[k]=cartao(w,h,des)
    return KA[k]
def poe(v,a,cx,cy,z=1,ang=0,o=1,som=.45):
    h,w=a.shape[:2];L=int(np.hypot(w,h)*z)+90;X=cv2.getRotationMatrix2D((w/2,h/2),ang,z);X[:,2]+=[L/2-w/2,L/2-h/2];p=cv2.warpAffine(a*np.concatenate([a[...,3:]]*3+[np.ones_like(a[...,3:])],2),X,(L,L),flags=cv2.INTER_LINEAR if z>.8 else cv2.INTER_AREA);al=p[...,3]*o
    s=cv2.resize(cv2.GaussianBlur(cv2.resize(al,(L//4,L//4)),(0,0),9),(L,L))*som;sobre(v,np.zeros(3,'f4'),s,cx-L/2,cy-L/2+26);sobre(v,p[...,:3]/np.maximum(p[...,3:],1e-4),al,cx-L/2,cy-L/2)
def nota(v,s,y,t,sai=None,tam=34):
    o=min(1,max(0,t)/.2)*(1 if not sai or sai<=0 else max(0,1-sai/.12))
    if o>0:m,w,p=tx(s,'md',tam);sobre(v,MF*.72,m*o,540-w/2-p,y-tam*1.12)
def luzes(v,n,verde,t):         # semáforo de largada
    if t<=0:return
    e=mola(t,12,.8);y=250-160*(1-e);cv2.rectangle(v,(0,0),(0,0),(0,0,0))
    g=np.zeros((H//4,W//4,3),'f4')
    for i in range(5):
        x=220+160*i;on=i<n;c=DO if verde else VM;cv2.circle(v,(x*8,int(y*8)),66*8,(.05,.05,.06),-1,cv2.LINE_AA,3);cv2.circle(v,(x*8,int(y*8)),66*8,(.17,.16,.15),4,cv2.LINE_AA,3);cv2.circle(v,(x*8,int(y*8)),50*8,tuple(float(k) for k in(c if on or verde else np.array([.10,.03,.03]))),-1,cv2.LINE_AA,3)
        if on or verde:cv2.circle(g,(x//4,int(y/4)),15,tuple(float(k) for k in c),-1);cv2.circle(v,(x*8-90,int(y*8)-110),14*8,(1.,.9,.8),-1,cv2.LINE_AA,3)
    v+=cv2.resize(cv2.GaussianBlur(g,(0,0),11),(W,H))*1.1
# ---------- tempos (s)
FL0,FL1=3.94,4.72;AN=4.90;CA0=6.92;MG=8.28;TA=9.12;S=lambda t0,f:f/60-t0
EST=('"NO ESTADO','EM QUE SE','ENCONTRA"')
TO0,TO1=.40,1.40
TK=[]
def toretto(u):
    if not TK:
        q=cv2.imread('com/corte.png',-1).astype('f4')/255;a=q[...,3];im=q[...,2::-1]**1.18;Y=(im@np.array([.3,.59,.11],'f4'))[...,None];im=np.clip(Y+(im-Y)*.82,0,1)*np.array([1.04,.97,.88],'f4')
        b=cv2.GaussianBlur(a,(0,0),9);gx=np.clip(a-np.roll(b,14,1),0,1)+np.clip(a-np.roll(b,-14,1),0,1);im=im+cv2.GaussianBlur(gx,(0,0),2)[...,None]*DO*.55;TK.extend([im*a[...,None],a])
    im,a=TK;h,w=a.shape;e=out(u,9);z=.80-.10*e+.03*u;dx=(1-e)*160
    M=np.float32([[z,0,545-w*.538*z+dx],[0,z,1345-h*z]]);I_=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA);A=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA)
    v=preto();g=np.exp(-(((xx-540)/430)**2+((yy-760)/520)**2))[...,None];v+=DO*g*(.20+.05*np.sin(u*9));ruido_=cv2.resize(NV[int(u*60)%4],(W,H),interpolation=cv2.INTER_CUBIC)[...,None];v*=.75+.5*ruido_
    fd=np.clip((1335-yy)/330,0,1)[...,None]**.9;v=v*(1-A[...,None]*np.clip(fd*3,0,1))+I_*fd
    linha(v,'TORETTO',1360,u+.05,cor=DO,larg=930,mx=330,brilho=.3)
    return v*(1+.8*np.exp(-u*24))
_r=np.random.default_rng(5);NV=[cv2.GaussianBlur(_r.random((40,24)).astype('f4'),(0,0),4) for _ in range(1)]*4;NV=[(n-n.min())/(n.max()-n.min()) for n in NV]
def cena(f):
    t=f/60;s=lambda a:t-a
    if FL0<=t<FL1:                      # amostra do mundo preto
        u=s(FL0);v=carro('A',1.5+u*1.25,242);v=cam(v,1.20-.10*out(u,6),540,1080);linha(v,'CARRO',540,u+.05,cor=MF,larg=820);linha(v,'USADO',860,s(4.12)+.06,cor=DO,larg=820,lado=-1,brilho=.25);return v*(1+2.2*np.exp(-u*26))
    if TO0<=t<TO1:return toretto(t-TO0)
    if t<I[2]/60:
        if t<I[1]/60:
            e=out(t,7);v=ped(f,z=1.34-.30*e if t<.7 else 1.04);v=v if t>.35 else cam(v,1,borr=9*np.exp(-9*t))
            frase(v,[(.0,'o Dominic','lt',74,1210,92)],t,s(TO0));frase(v,[(1.42,'dizia que','lt',74,1200,92),(1.80,'família','is',190,1345,88),(2.0,'é tudo.','bd',112,1462,92)],t);return v
        if t<AN:
            v=ped(f,z=1.10);frase(v,[(2.62,'deve ser','lt',74,1210,92),(2.92,'exatamente','is',128,1318,90),(3.35,'por isso','bd',112,1430,92)],t,s(3.74));frase(v,[(3.74,'que','lt',74,1210,92)],t);return v
        e=mola(s(AN),11,.85);v=ped(f,z=1.0,esc=0);v=cam(v,1,dy=410*e);poe(v,car('an',920,660,c_anuncio),540,455-900*(1-e),.96,-1.5+1.2*np.sin(t),1)
        v*=1-.42*np.clip((yy-1040)/330,0,1)[...,None];linha(v,'É SEMPRE DO',1330,s(4.92),cor=MF,larg=520,mx=130);linha(v,'PRIMO',1530,s(5.10),cor=DO,larg=640,mx=240,lado=-1,brilho=.2);linha(v,'DO VENDEDOR',1655,s(5.44),cor=MF,larg=520,mx=130);return v
    if t<MG:
        if t<CA0:
            v=ped(f,z=1.05+.05*out(s(I[2]/60),8));v=cam(v,1,borr=7*np.exp(-10*s(I[2]/60)));frase(v,[(5.98,'vai','lt',84,1220,92),(6.12,'comprar','is',170,1350,88),(6.42,'um?','bd',150,1482,92)],t);return v
        u=s(CA0);e=mola(u,11,.85);v=cam(ped(f,3,1.0,esc=0),1,dy=390*e);n=sum(t>=x for x in(7.44,7.72,8.0));w=s(8.02);q=s_(w/.40)**1.4;a=car(('li',n),920,520,c_lista(n));frase(v,[(7.08,'procura','lt',78,1440,92),(7.40,'3 coisas','bd',150,1580,88)],t)
        poe(v,a,540,(400-900*(1-e))*(1-q)+960*q,1+3.4*q,-1.2*(1-q),1);k=s_((w-.10)/.20);return v*(1-k)+preto()*k
    if t<TA+.42:                         # partículas viram o carro
        u=s(MG);v=preto();piso(v,t,s_(u/.5));fA=min(299,max(0,int((t-TA)*60)));B,w=nuvem_carro(CA[fA]);a=RN[:,0]*6.283;r=700+900*RN[:,1];A_=np.stack([540+r*np.cos(a),900+r*np.sin(a)],1);d=u/.85;p,m=morfa(A_,B,d,t,240);p2,_=morfa(A_,B,(u-1/60)/.85,t-1/60,240);k=s_((t-TA-.12)/.30);pinta(v,p,CP,w*s_(u/.06)*(1+1.8*np.exp(-u*6))*(1-k),.9,vel=p-p2)
        if t>=TA:v=v*(1-.9*k)+carro('A',t-TA,242)*(s_((t-TA)/.2))
        linha(v,'PRIMEIRA',420,s(8.72),s(9.30),cor=DO,larg=900,brilho=.25)
        for i,(x,a_) in enumerate(((EST[0],9.38),(EST[1],9.80),(EST[2],10.02))):linha(v,x,330+190*i,s(a_),tam=205,lado=1 if i%2==0 else -1)
        return v
    if t<I[8]/60:
        v=carro('A',t-TA,242);QB=11.95
        if t<10.45:
            for i,(x,a_) in enumerate(((EST[0],9.38),(EST[1],9.80),(EST[2],10.02))):linha(v,x,330+190*i,s(a_),s(10.45-.14),tam=205,lado=1 if i%2==0 else -1)
        elif t<I[7]/60:linha(v,'COMPROU',400,s(10.47),s(11.16),cor=MF,larg=820);linha(v,'EM LOJA?',650,s(10.76),s(11.16),cor=DO,larg=820,lado=-1,brilho=.25)
        else:
            if t<QB:
                for i,x in enumerate(EST):linha(v,x,260+110*i,s(11.30+.05*i),tam=118)
                y=int(262);b=out(s(11.80),20)
                if b>0:
                    for i in range(3):cv2.line(v,(250,225+110*i),(int(250+580*b),225+110*i),tuple(float(c) for c in VM),10,cv2.LINE_AA)
            else:                     # a frase se desfaz
                if 'fr' not in KA:
                    q=np.zeros((H,W,3),'f4')
                    for i,x in enumerate(EST):linha(q,x,260+110*i,.5,tam=118)
                    KA['fr']=alvo_texto(q[...,0],0,0)
                u=s(QB);g=KA['fr'];pos=lambda u:g+np.stack([(260+900*RN[:,1])*u**1.3*1.5,-(420*RN[:,3]-120)*u*1.3],1)+ruido(g,t,1)*(120*u)
                if u<.8:pinta(v,pos(u)[:70000],np.repeat(MF[None],70000,0),(np.full(70000,.42)*(1-s_(u/.8))).astype('f4'),.5,vel=(pos(u)-pos(max(0,u-1/60)))[:70000])
                linha(v,'NÃO VAI APAGAR',330,s(QB+.02),cor=MF,larg=880);linha(v,'SUA GARANTIA',560,s(12.46),cor=DO,larg=900,lado=-1,brilho=.30)
        k=s(12.62)
        if 0<=k<.07:g=np.clip(v,0,1).max(2)[...,None];v=np.array([.965,.94,.89],'f4')*(1-g)+np.array([.05,.08,.14],'f4')*g
        nota(v,'compra em loja  ·  CDC, arts. 24, 25 e 51',1600,s(11.4));return v
    if t<I[10]/60:                       # prazo
        T0=I[8]/60;u=s(T0);v=preto();fa=min(243,(T0-TA)*60)
        if u<.75:
            A_,wa=nuvem_carro(CA[int(fa)]);q=lambda uu:morfa(A_,GA,uu/.72,t,260);p,m=q(u);p2,_=q(max(0,u-1/60));k=s_((u-.42)/.3);pinta(v,p,CP,(wa*(1-u/.75)+.16*u/.75)*(1-k)*s_(u/.06+.4),.8,vel=p-p2)
            if u<.16:v+=carro('A',fa/60,242)*(1-u/.16)
        if u>.40:
            val=90*s_((t-14.42)/1.25) if t<16.0 else 90;val=val+(4*np.exp(-9*(t-15.67))*np.sin(30*(t-15.67)) if t>15.67 else 0);v+=painel(t-T0,min(90,val))*s_((u-.40)/.3)
        linha(v,'SEGUNDA',330,s(13.18),s(13.86),cor=DO,larg=900,brilho=.25);linha(v,'O PRAZO',330,s(13.98),s(14.42),larg=860)
        linha(v,'EM LOJA:',255,s(14.50),larg=540,mx=170);linha(v,'90 DIAS',490,s(15.50),cor=DO,larg=800,mx=270,lado=-1,brilho=.3);linha(v,'PRA RECLAMAR',1552,s(16.0),larg=700,mx=150)
        nota(v,'CDC, art. 26.  De pessoa pra pessoa, o prazo é outro.',1618,s(14.7));
        return v
    if t<I[12]/60:                       # defeito escondido: raio X
        T0=I[10]/60;u=s(T0);v=preto();piso(v,t,s_(u/.5));az=lambda x:np.radians(-58+30*x);V=orb(az(u),8.3-.5*u,1.7,(0,-.5,.95));B,w=nuvem_carro(V);ap=18.86
        if u<.70:
            p,m=morfa(GA,B,u/.62,t,280);p2,_=morfa(GA,B,(u-1/60)/.62,t-1/60,280);k=s_((u-.45)/.25);pinta(v,p,CP,(w*(u/.7)+.16*(1-u/.7)).astype('f4'),.8,vel=p-p2)
            if u<.12:v+=painel(3.9,90)*(1-u/.12)
        else:pinta(v,B,CP,w.astype('f4'),.8)
        x=V[:3,:3]@np.array([0,-1.75,.55])+V[:3,3];ex,ey=540+FO*x[0]/-x[2],960-FO*x[1]/-x[2];pu=.5+.5*np.sin(t*9);k=s_((u-.5)/.3)*(1+1.6*(t>=ap)*np.exp(-5*max(0,t-ap))+.6*(t>=ap));dd=np.hypot(xx-ex,yy-ey);v+=(np.exp(-(dd/(62+16*pu))**2)*.95+np.exp(-dd/150)*.42)[...,None]*VM*k
        for j in range(3 if t>=ap else 0):
            rr=(t-ap-.13*j)*620
            if rr>0:v+=(np.exp(-((dd-rr)/5)**2)*np.exp(-rr/330))[...,None]*DO*.9
        linha(v,'DEFEITO',330,s(17.18),s(18.02),larg=800);linha(v,'ESCONDIDO?',560,s(17.44),s(18.02),cor=VM,larg=880,lado=-1)
        linha(v,'CONTA DE QUANDO',310,s(18.12),larg=900);linha(v,'ELE APARECE',540,s(18.76),cor=DO,larg=900,lado=-1,brilho=.3)
        if t>=ap:
            e=mola(s(ap),13,.7);d=1+int(min(1,(t-ap)/.6)*0);m,w_,p_=tx('01','dg',150);sobre(v,DO,m*min(1,e),390-w_/2-p_,1580-150*1.12+50*(1-e));m,w_,p_=tx('DE 90 DIAS','bc',120);sobre(v,MF,m*min(1,e),530-p_,1580-120*1.12+50*(1-e))
        return v*(1+.8*np.exp(-max(0,t-ap)*16)*(t>=ap))
    TB=21.36
    if t<TB:                             # transferência
        T0=I[12]/60;u=s(T0);v=preto();piso(v,t);A_,w=nuvem_carro(orb(np.radians(-58+30*1.4*1.8),7.5,1.7,(0,-.5,.95)))
        if u<.6:
            cx=np.stack([170+740*RN[:,2],880+520*RN[:,3]],1);q=lambda x:morfa(A_,cx,x/.55,t,240);p,m=q(u);p2,_=q(max(0,u-1/60));pinta(v,p,CP,(w*(1-u/.6)+.10*u)*(1-s_((u-.35)/.25)),.8,vel=p-p2)
        dn=t>=21.12;e=mola(u-.30,11,.8)
        if e>0:poe(v,car('dc%d'%dn,760,560,c_doc('VOCÊ' if dn else '')),540,1140+60*(1-e),(.6+.4*e)*(1.08+.02*u),-3+2*np.sin(u*1.4),min(1,(u-.30)/.12))
        linha(v,'TERCEIRA',420,s(19.66),s(20.26),cor=DO,larg=900,brilho=.25);linha(v,'TRANSFERÊNCIA',420 if t<20.9 else 420,s(20.34),s(21.0),larg=930)
        v=v*(1+.5*np.exp(-max(0,t-21.12)*18)*dn);luzes(v,1+(t>21.14)+(t>21.25),0,s(21.0));linha(v,'VOCÊ TEM',560,s(21.02),larg=560,mx=190)
        return v
    if t<I[14]/60:
        u=s(TB);LG=22.10;v=carro('B',.42-(LG-t) if t>LG-.42 else 0,70);v=v if t<LG else cam(v,1,540,1060,dx=7*np.sin(t*90)*np.exp(-4*(t-LG)),borr=5*np.exp(-3*(t-LG)));luzes(v,3+(t>21.55)+(t>21.8),t>=LG,1)
        n=30-29*s_((t-21.5)/.95);linha(v,'30 DIAS',590,s(21.44),s(22.02),cor=DO,larg=820,mx=300,brilho=.3)
        linha(v,'PRO TEU',520,s(22.04),larg=700,mx=230);linha(v,'NOME',800,s(22.40),cor=DO,larg=740,mx=330,lado=-1,brilho=.3);nota(v,'Código de Trânsito, art. 123',1600,s(21.5));return v*(1+1.5*np.exp(-u*24))
    C0=I[15]/60;u=s(I[14]/60)
    if t<C0:
        v=ped(f,z=1.05);v=cam(v,1,borr=9*np.exp(-10*u));frase(v,[(22.92,'até porque','lt',74,1190,92),(23.28,'quando teu','lt',74,1275,92),(23.60,'motor','bd',170,1410,86),(23.84,'bater','is',190,1550,90)],t);return v
    u=s(C0);v=ped(min(f,N-1),15,z=1.05+.30*out(u,9)+.03*u);v=cam(v,1,borr=8*np.exp(-9*u));frase(v,[(24.40,'cadê a','lt',100,1290,92),(24.74,'família?','is',250,1460,84)],t);return v
rgn=np.random.default_rng(1);GRA=[cv2.GaussianBlur(rgn.normal(0,1,(H+64,W+64,1)).astype('f4'),(0,0),.7)[...,None]*1.6 for _ in range(3)]
def quadro(f):
    v=np.array(cena(f),'f4');v=np.clip(v,0,None);v=np.where(v>.85,.85+.15*np.tanh((v-.85)/.15),v);i,j=(f*37)%64,(f*53)%64;v=v+GRA[f%3][i:i+H,j:j+W]*(1.8/255);return (np.clip(v,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    a=sys.argv
    if len(a)>4:
        SO=[int(round(float(x)*60)) for x in a[4].split(',')];o=Image.new('RGB',(300*min(8,len(SO)),533*-(-len(SO)//8)))
        for i,f in enumerate(SO):o.paste(Image.fromarray(quadro(f)).resize((300,533),1),(300*(i%8),533*(i//8)))
        o.save(a[3],quality=90);sys.exit()
    F0,F1=int(a[1]),int(a[2]);w=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',a[3]],stdin=sp.PIPE)
    for f in range(F0,F1):w.stdin.write(quadro(f).tobytes())
    w.stdin.close();print('pronto',F0,F1,w.wait())
