import sys,os,json,glob,subprocess as sp,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from tl2 import *
import monta2 as M2
cv2.setNumThreads(1);W,H=1080,1920;B='/root/b3d/obj/';PS=int(os.environ.get('PULA','1'));IN='/usr/share/fonts/opentype/inter/InterDisplay-'
FN=lambda t,p='Bold':ImageFont.truetype(IN+p+'.otf',t);s_=M2.s_;yy,xx=M2.yy,M2.xx
mola=lambda t,w=13,z=.62:0 if t<=0 else 1-np.exp(-z*w*t)*(np.cos(w*np.sqrt(1-z*z)*t)+z/np.sqrt(1-z*z)*np.sin(w*np.sqrt(1-z*z)*t))
def sobre(v,im,al,x,y):   # im float rgb, al 2D, canto x,y
    h,w=al.shape;x,y=int(round(x)),int(round(y));a,b,c,d=max(0,y),min(H,y+h),max(0,x),min(W,x+w)
    if a>=b or c>=d:return
    A=al[a-y:b-y,c-x:d-x,None];v[a:b,c:d]=v[a:b,c:d]*(1-A)+im[a-y:b-y,c-x:d-x]*A
# ---- objetos 3D
O_={}
def osp(n,i):
    k=(n,i)
    if k not in O_:
        p=B+f'{n}-{i:02d}.png'
        if not os.path.exists(p):p=(sorted(glob.glob(B+f'{n}-*.png')) or [B+f't_{n}.png'])[-1]
        a=cv2.imread(p,-1)
        if a is None:a=cv2.imread(B+('t_mar.png' if n=='dez' else f't_{n}.png'),-1)
        a=a.astype('f4')/255;al=a[...,3:];O_[k]=np.concatenate([a[...,2::-1]*al,al],2)   # premultiplicado
        if len(O_)>150:O_.pop(next(iter(O_)))
    return O_[k]
def objeto(v,n,cx,cy,tam,t,f,fase=0,som=.34,gira=0,sai=None,vidro=0,cai=0):
    """t: segundos desde a entrada; flutua, balança em 3D e tem sombra"""
    if t<=0:return
    e=.45+.55*mola(t);o=min(1,t/.09)
    if sai is not None and sai>0:o*=max(0,1-sai/.12);e*=1-.25*min(1,sai/.12)
    if o<=0:return
    u=12+12*np.sin(2*np.pi*f/60/3.4+fase);i=int(u);w=u-i;a=osp(n,i);a=a if w<.05 or i>=24 else a*(1-w)+osp(n,i+1)*w
    cy=cy+9*np.sin(2*np.pi*f/60/2.6+fase*1.7)+60*(1-min(1.05,e))+cai*t*t;ang=gira+2.2*np.sin(2*np.pi*f/60/3+fase)
    if vidro:
        q=int(vidro*(.7+.3*e));x0,y0=int(cx-q/2),int(cy-q/2);a0,b0,c0,d0=max(0,y0),min(H,y0+q),max(0,x0),min(W,x0+q);r=Image.new('L',(q,q));ImageDraw.Draw(r).rounded_rectangle([0,0,q-1,q-1],int(q*.2),fill=255);m=np.asarray(r).astype('f4')/255;b=np.clip(m-cv2.erode(m,np.ones((5,5))),0,1)*(.75-.4*np.mgrid[0:q,0:q][0]/q)
        R=v[a0:b0,c0:d0];g=cv2.GaussianBlur(R,(0,0),14)*.82+.10;mm=(m*o*.9)[a0-y0:b0-y0,c0-x0:d0-x0,None];bb=(b*o*.7)[a0-y0:b0-y0,c0-x0:d0-x0,None];v[a0:b0,c0:d0]=(R*(1-mm)+g*mm)*(1-bb)+bb*np.array([1,.95,.85],'f4')
    z=tam*e/a.shape[0];h=a.shape[0];L=int(tam*1.35)+4;Mx=cv2.getRotationMatrix2D((h/2,h/2),ang,z);Mx[:,2]+=L/2-h/2
    p=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),max(.01,.32/max(z,.05))) if z<.7 else a,Mx,(L,L),flags=cv2.INTER_LINEAR);al=p[...,3]*o
    if som:
        s4=cv2.resize(al,(L//4,L//4),interpolation=cv2.INTER_AREA);s4=cv2.copyMakeBorder(s4,20,20,20,20,cv2.BORDER_CONSTANT);s4=cv2.resize(cv2.GaussianBlur(s4,(0,0),tam/58),None,fx=4,fy=4);S=s4*som;sobre(v,np.zeros(S.shape+(3,),'f4')+np.array([.05,.06,.10],'f4'),S,cx-S.shape[1]/2+tam*.02,cy-S.shape[0]/2+tam*.09)
    sobre(v,p[...,:3]/np.maximum(p[...,3:],1e-4),al,cx-L/2,cy-L/2)
# ---- Pedro
A_={}
def alfa(k,t):
    n,a,b,_,_=P[k];g=next(i for i,(m,x,y) in enumerate(M2.SG) if m==n and x<=a+.001 and y>=b-.021)
    if g not in A_:A_.clear();A_[g]=np.load(f'seg/{g:02d}.npz')['a']
    z=A_[g];j=min(len(z)-1,int(((a-M2.SG[g][1])*60+t*VEL)/2+.5));q=z[j].astype('f4');q=q/255 if q.max()>1.5 else q
    return cv2.resize(q.squeeze(),(W,H),interpolation=cv2.INTER_CUBIC)
LAT=(1-.30*s_((yy-1350)/500))[...,None];ZO={9:1.10,11:1.08,2:1.05,18:1.07}
def pessoa(f,desce=96):
    k=max(i for i in range(len(P)) if I[i]<=f);t=f-I[k]
    if k not in M2.EU:M2.EU.clear();M2.EU[k]=M2.Eu(k)
    r=M2.EU[k].q(t).astype('f4')/255;a=np.clip(alfa(k,t),0,1);return luz(r,a,ZO.get(k,1.0)*(1+.00025*t),desce)
def luz(r,a,z,desce):
    # luz de estúdio: o fundo escurece por uma máscara MUITO macia (sem contorno)
    m=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(270,480),interpolation=cv2.INTER_AREA),(0,0),11),(W,H));a2=np.clip((cv2.GaussianBlur(a,(0,0),1.6)-.38)/.56,0,1)[...,None]
    l=r**2.2;Y=(l@np.array([.21,.72,.07],'f4'))[...,None];p=np.maximum(0,Y+(l-Y)*.93)*np.array([1.03,.96,.86],'f4')*.86;q4=lambda z:cv2.resize(z,(270,480),interpolation=cv2.INTER_AREA);nn=q4(np.clip((cv2.erode(a,np.ones((11,11)))-.97)/.03,0,1))[...,None];nu=cv2.GaussianBlur(q4(p)*nn,(0,0),3);de=cv2.GaussianBlur(nn,(0,0),3).reshape(480,270,1);dn=cv2.resize(nu/np.maximum(de,1e-3),(W,H));bo=(1-np.clip((cv2.GaussianBlur(cv2.erode(a,np.ones((9,9))),(0,0),2)-.3)/.6,0,1))[...,None]*cv2.resize(np.clip(de[...,0]*8,0,1),(W,H))[...,None];p=p*(1-bo)+np.minimum(p,dn*1.05)*bo;lz=np.exp(-(((xx-540)/620)**2+((yy-520)/640)**2))[...,None];Yb=cv2.resize(cv2.GaussianBlur(cv2.resize(Y[...,0]*(1-a),(270,480),interpolation=cv2.INTER_AREA),(0,0),7)/np.maximum(cv2.GaussianBlur(cv2.resize(1-a,(270,480),interpolation=cv2.INTER_AREA),(0,0),7),.02),(W,H))[...,None];pr=np.clip(m*3,0,1)[...,None];Y=Y*(1-pr)+np.minimum(Y,Yb)*pr;bg=Y**.95*np.array([.62,.40,.235],'f4')*(.12+.42*lz)
    l=(bg*(1-a2)+p*a2)*LAT;v=np.clip(l,0,1)**(1/2.2);v=np.clip(v+(v-.45)*.10*(1-np.abs(2*v-1)),0,1).astype('f4')
    if desce is None:return v,a
    Mx=np.array([[z,0,540*(1-z)],[0,z,desce+700*(1-z)]],'f4');return cv2.warpAffine(v,Mx,(W,H),borderMode=cv2.BORDER_REFLECT),cv2.warpAffine(a,Mx,(W,H),borderMode=cv2.BORDER_CONSTANT)
# ---- fala final, gravada depois (outra sala): mesma cortina atrás e mesma cor do resto
FI={};VIRA=72
def fala_final(t):
    if not FI:
        k=len(P)-1;M2.EU.clear();r0=M2.Eu(k).q(4).astype('f4')/255;a0=np.clip(alfa(k,4),0,1);m=(cv2.dilate(a0,np.ones((41,41)))<.02).astype('f4')[...,None];pl=r0*m;w=m.copy()
        for sx,sy in((3,60),(8,240),(60,500)):
            q=lambda x:cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA).reshape(480,270,-1);b=lambda x:cv2.GaussianBlur(x,(0,0),sigmaX=sx/4,sigmaY=sy/4).reshape(480,270,-1);d=b(q(m));g=cv2.resize(b(q(r0*m))/np.maximum(d,1e-5),(W,H));kk=np.clip(cv2.resize(d,(W,H))*30,0,1)[...,None];pl+=g*kk*(1-w);w=w+(1-w)*kk
        FI['pl']=pl.astype('f4');c=cv2.VideoCapture('seg/40.mp4');FI['v']=[]
        while True:
            ok,im=c.read()
            if not ok:break
            FI['v'].append(im[...,::-1].copy())
        FI['a']=np.load('seg/40.npz')['a'];ps=[]
        for a in FI['a'][:38]:
            l=np.where((a>128).sum(1)>60)[0][0];li=a[l+60:l+200]>128;ps.append((np.mean(np.where(li)[1])*1.5,l*1.5))
        ps=np.array(ps);u=np.arange(len(ps));FI['p']=[np.polyfit(u,ps[:,i],4) for i in(0,1)]
        lab=lambda x:cv2.cvtColor(x.astype('f4'),cv2.COLOR_RGB2LAB)
        def est(x,al,y0,y1):z=lab(x)[y0:y1][al[y0:y1]>.98];z=z[z[:,1]<34];return z.mean(0),z.std(0)
        A=cv2.resize(FI['a'][5].astype('f4')/255,(W,H));FI['c']=(est(FI['v'][10].astype('f4')/255,A,345,1010),est(r0,a0,520,1330))
    i=min(len(FI['v'])-1,int(t*VEL+2.5));v=FI['v'][i].astype('f4')/255;j=min(i/2,37);j0=int(j);w=j-j0;a=FI['a'][j0]*(1-w)+FI['a'][min(j0+1,43)]*w;a=cv2.resize(a.astype('f4')/255,(W,H),interpolation=cv2.INTER_CUBIC)
    a=np.clip((a-.22)/.70,0,1);(m1,s1),(m2,s2)=FI['c'];L=cv2.cvtColor(v,cv2.COLOR_RGB2LAB)
    q=cv2.GaussianBlur(L[685:910,690:775],(0,0),1.2);d=((q[...,0]<27)&(q[...,2]>7.5));d=cv2.morphologyEx(d.astype('u1'),cv2.MORPH_OPEN,np.ones((9,3),'u1'));d=(np.cumsum(d,1)>0).astype('f4')   # moldura da porta atrás da orelha
    m=np.zeros((H,W),'f4');m[685:910,690:775]=d;m[685:910,775:]=1;a=a*(1-np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((3,5))),(0,0),1.3),0,1));L[...,0]-=9*np.exp(-(L[...,0]/17)**2)*np.clip(L[...,0]/9,0,1);L=(L-m1)*np.clip(s2/s1,.8,1.25)+m2;v=np.clip(cv2.cvtColor(L.astype('f4'),cv2.COLOR_LAB2RGB),0,1)
    z=1.13;px,py=np.polyval(FI['p'][0],j),np.polyval(FI['p'][1],j);X=np.float32([[z,0,545-px*z],[0,z,520-py*z]]);v=cv2.warpAffine(v,X,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);a=np.clip(cv2.warpAffine(a,X,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),0,1)
    k=a[...,None];return luz((FI['pl']*(1-k)+np.clip(v,0,1)*k).astype('f4'),a,1.0+.00025*t,None)
# ---- título grande com degradê, atrás da cabeça
T_={}
def titulo(peq,gr,sub,tam=250):
    k=(peq,gr,sub)
    if k in T_:return T_[k]
    m=Image.new('L',(W,560));d=ImageDraw.Draw(m)
    while d.textlength(gr,font=FN(tam))>930:tam-=4
    F=FN(tam);w=d.textlength(gr,font=F);x=(W-w)/2;d.text((x-4,300),gr,font=F,fill=255,anchor='ls');a=np.asarray(m).astype('f4')/255;g=(1-.45*s_((np.mgrid[0:560,0:W][0]-(300-tam*.72))/(tam*.78)));a=a*g
    n=Image.new('L',m.size);e=ImageDraw.Draw(n)
    if peq:e.text((x+8,300-tam*.80),peq,font=FN(56),fill=255,anchor='ls')
    if sub:e.text((x+w-8,300+66),sub,font=FN(58),fill=255,anchor='rs')
    b=np.asarray(n).astype('f4')/255;al=np.maximum(a,b);T_[k]=(np.ones((560,W,3),'f4')*np.array([1,.975,.93],'f4'),al);return T_[k]
def poe_titulo(v,a,tx,t,y=215,sub=True):
    im,al=titulo(*tx);e=1-np.exp(-11*max(0,t));o=min(1,t/.12+.25);lay=v.copy();yy0=y+26*(1-e);sh=cv2.GaussianBlur(al,(0,0),16)*.45*o;sobre(lay,np.zeros_like(im),sh,0,yy0+6);sobre(lay,im,al*o,0,yy0)
    k=np.clip((a-.05)/.9,0,1)[...,None];return lay*(1-k)+v*k
# ---- páginas
def pagina(f,esc=False):
    x,y=540+300*np.sin(f/75),620+260*np.cos(f/62);g=np.exp(-(((xx-x)/430)**2+((yy-y)/430)**2))[...,None]
    if esc:return (np.array([.043,.078,.137],'f4')*(1-.25*yy/H)[...,None]+g*np.array([.055,.065,.085],'f4')).astype('f4')
    return (np.array([.965,.95,.92],'f4')*(1-.05*(yy/H))[...,None]*(1-g*.55)+np.array([.965,.875,.70],'f4')*g*.55).astype('f4')
def cartaz(v,f,topo=900,r=None):   # Pedro num cartão arredondado embaixo
    if r is None:r,_=pessoa(f,None)
    w=940;z=w/W;y0=430;c=cv2.resize(r[y0:y0+int((H-topo)/z)+2],(w,int(((H-topo)/z+2)*z)),interpolation=cv2.INTER_AREA);h=c.shape[0]
    if 'mc' not in T_:
        m=Image.new('L',(w*2,h*2));ImageDraw.Draw(m).rounded_rectangle([0,0,w*2,h*2+200],110,fill=255);T_['mc']=np.asarray(m.resize((w,h),1)).astype('f4')/255
        s=np.zeros((H//4,W//4),'f4');s[(topo+10)//4:,70//4:1010//4]=1;T_['ms']=cv2.resize(cv2.GaussianBlur(s,(0,0),9),(W,H))*.35
    v*=(1-T_['ms'][...,None]);sobre(v,c,T_['mc'][:h],70,topo)
# ---- celular com as cobranças (exemplo)
MS=['MAR','ABR','MAI','JUN','JUL','AGO','SET','OUT','NOV','DEZ']
def fone(t):
    q=2;w,h=430*q,880*q;im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,w-1,h-1],70*q,fill=(18,19,23,255));d.rounded_rectangle([3*q,3*q,w-1-3*q,h-1-3*q],67*q,outline=(120,122,130,255),width=2*q)
    g=np.mgrid[0:h,0:w][0]/h;bg=(np.stack([18+20*g,34+30*g,68+44*g],2)).astype('u1');m=Image.new('L',(w,h));ImageDraw.Draw(m).rounded_rectangle([13*q,13*q,w-13*q,h-13*q],58*q,fill=255);im.paste(Image.fromarray(bg),(0,0),m);d=ImageDraw.Draw(im);d.rounded_rectangle([w/2-58*q,28*q,w/2+58*q,58*q],15*q,fill=(6,6,8,255))
    d.text((w/2,142*q),'Fatura do cartão · exemplo fictício',font=FN(20*q,'SemiBold'),fill=(214,205,185),anchor='mm');n=max(1,min(10,int(t/.105)+1));d.text((w/2,196*q),f'{n} cobranças',font=FN(50*q),fill=(255,250,240),anchor='mm')
    for i in range(n):
        idade=t-i*.105;e=min(1.03,mola(idade,20,.7)) if i else 1;y=(240+(n-1-i)*86-(1-(min(1,mola((t-(n-1)*.105),20,.8)) if n>1 else 1))*86*(1 if i<n-1 else 0))*q
        if y>775*q:continue
        c=Image.new('RGBA',(int(376*q),76*q));cd=ImageDraw.Draw(c);cd.rounded_rectangle([0,0,376*q-1,76*q-1],20*q,fill=(248,244,235,245));cd.rounded_rectangle([12*q,14*q,60*q,62*q],13*q,fill=(124,31,42,255) if i==n-1 else (22,41,77,255));cd.text((36*q,38*q),MS[i],font=FN(17*q),fill=(255,250,240),anchor='mm');cd.text((74*q,28*q),'Academia',font=FN(20*q),fill=(16,26,46),anchor='lm');cd.text((74*q,52*q),'Plano anual',font=FN(16*q,'Medium'),fill=(110,106,98),anchor='lm');cd.text((362*q,38*q),'R$ 99,90',font=FN(21*q),fill=(124,31,42),anchor='rm')
        im.alpha_composite(c,(27*q,int(y)))
    a=np.asarray(im).astype('f4')/255;return a
def poe_fone(v,cx,cy,alt,t,f,tc):
    a=fone(tc);h,w=a.shape[:2];e=mola(t,11,.7);o=min(1,t/.08);L=int(alt*1.2);k=.045*np.sin(f/48);z=alt/h*(.8+.2*e);ww,hh=w*z/2,h*z/2;cy=cy+90*(1-e)+8*np.sin(f/28)
    q=np.float32([[L/2-ww*(1-abs(k)*.3),L/2-hh*(1+k)],[L/2+ww*(1-abs(k)*.3),L/2-hh*(1-k)],[L/2+ww*(1-abs(k)*.3),L/2+hh*(1-k)],[L/2-ww*(1-abs(k)*.3),L/2+hh*(1+k)]]);X=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q);a=a.copy();a[...,:3]*=a[...,3:];p=cv2.warpPerspective(cv2.GaussianBlur(a,(0,0),.55),X,(L,L),flags=cv2.INTER_LINEAR);al=p[...,3]*o
    s=cv2.resize(cv2.GaussianBlur(cv2.resize(al,(L//4,L//4)),(0,0),12),(L,L))*.42;sobre(v,np.zeros((L,L,3),'f4')+.05,s,cx-L/2,cy-L/2+44);sobre(v,p[...,:3]/np.maximum(p[...,3:],1e-4),al,cx-L/2,cy-L/2)
def app(v,n,y,t,w=900):
    if t<=0:return
    im,ma=M2.cartao(n);h=round(ma.shape[0]*w/ma.shape[1]);im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);ma=cv2.resize(ma,(w,h),interpolation=cv2.INTER_AREA);e=mola(t,12,.7);o=min(1,t/.1);Y=y+150*(1-e);s=np.zeros((h//4+40,w//4+40),'f4');s[20:-20,20:-20]=1;s=cv2.resize(cv2.GaussianBlur(s,(0,0),9),None,fx=4,fy=4)*.38*o;x=(W-w)/2;sobre(v,np.zeros(s.shape+(3,),'f4')+.05,s,x-80,Y-80+26);sobre(v,im,ma*o,x,Y)
def rotulo(v,t_,y,t,tam=150,cor=(16,28,52)):   # palavra grande na página
    if t<=0:return
    k=('r',t_,tam)
    if k not in T_:
        m=Image.new('L',(W,tam*2));ImageDraw.Draw(m).text((W/2,tam),t_,font=FN(tam),fill=255,anchor='mm');T_[k]=np.asarray(m).astype('f4')/255
    e=mola(t,14,.8);sobre(v,np.zeros((tam*2,W,3),'f4')+np.array(cor,'f4')/255,T_[k]*min(1,t/.08),0,y-tam+40*(1-e))
# ---- Rocky: foto livre da estátua, em camadas (fundo e figura andam em ritmos diferentes)
RK={}
def rocky(f,f0,f1):
    if not RK:
        z=np.load('../rocky/r.npz');gr=lambda x:np.clip((x.astype('f4')/255),0,1);RK.update(s=gr(z['s']),a=z['a'].astype('f4'),b=gr(z['b']))
    t=(f-f0)/60;u=t/((f1-f0)/60);e=1-np.exp(-5.5*t);k=.70+.10*e+.05*u;zb=.80+.05*u;tr=6*np.exp(-9*t)*np.sin(75*t)
    M=np.float32([[zb,0,540-960*zb+22*(1-u)],[0,zb,-60-70*u+tr*.5]]);b=cv2.warpAffine(RK['b'],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    S=np.float32([[k,0,540-1066*k-16*(1-u)],[0,k,560-430*k+330*(1-e)-40*u+tr]]);g=cv2.warpAffine(RK['s'],S,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);al=cv2.warpAffine(RK['a'],S,(W,H),flags=cv2.INTER_LINEAR)[...,None]
    b=b**1.35*np.array([1.05,.90,.74],'f4')*.88;lz=np.exp(-(((xx-540)/560)**2+((yy-560)/620)**2))[...,None];b=b*(.62+.5*lz)
    g=np.clip(g*1.12,0,1)**1.06*np.array([1.16,.99,.82],'f4');v=b*(1-al)+g*al;v=v*LAT;return np.clip(v+(v-.45)*.14*(1-np.abs(2*v-1)),0,1).astype('f4')
# ---- cenas
def junta(v0,v,a):k=np.clip((cv2.GaussianBlur(a,(0,0),1.2)-.3)/.62,0,1)[...,None];return v*(1-k)+v0*k
s=lambda f,a:(f-a)/60
def cena(f):
    if I[2]<=f<I[3]:return rocky(f,I[2],I[3])
    if f<I[3]:                      # janeiro
        v,a=pessoa(f);v0=v.copy();v=poe_titulo(v,a,('Antes de assinar','Academia','procura 3 palavras'),1 if f<I[1]*0+1 else 1);c1=I[1]+16
        objeto(v,'jan',900,770,320,1 if f<c1 else 1,f,0,vidro=0,sai=s(f,c1));objeto(v,'halter',160,775,340,s(f,c1),f,1);objeto(v,'kettle',915,790,300,s(f,c1+16),f,2.1);objeto(v,'bola',930,1090,210,s(f,I[2]+8),f,3.3);objeto(v,'cartao',150,1080,270,s(f,I[2]+20),f,.7);return junta(v0,v,a)
    if f<I[6]:                      # março
        v=pagina(f);a=I[3];c=I[4]+6
        objeto(v,'sofa',540,560,800,s(f,c),f,0,som=.28);objeto(v,'mar',540 if f<c else 540-330*min(1,mola(s(f,c),10,.8)),560 if f<c else 560-260*min(1,mola(s(f,c),10,.8)),500 if f<c else 500-230*min(1,mola(s(f,c),10,.8)),s(f,a)+.10,f,1);
        d=s(f,I[5]+8);w=0 if d<0 else min(1,(d/.55)**2.2);w=w-(.05*np.sin((d-.55)*22)*np.exp(-(d-.55)*7) if d>.55 else 0)
        rk=lambda:objeto(v,'rocky',560-15*w,372+163*w,460+150*w,s(f,c+14),f,2,gira=-84*w,som=.30)
        if w<.45:   # atrás do sofá: redesenha o sofá por cima
            rk();objeto(v,'sofa',540,560,800,s(f,c),f,0,som=0)
        else:rk()
        cartaz(v,f);return v
    if f<I[7]:                      # dezembro
        v=pagina(f);a=I[6];c=q(6,2.86);u=s(f,c)
        if u<0:objeto(v,'arvore',540,830,1120,s(f,a)+.08,f,0);objeto(v,'dez',230,520,360,s(f,a+12),f,1);objeto(v,'presente',850,1190,330,s(f,a+20),f,2);objeto(v,'presente',215,1180,250,s(f,a+26),f,4)
        else:objeto(v,'arvore',905,520,520,u+.1,f,0);objeto(v,'dez',165,460,290,u+.1,f,1);poe_fone(v,540,860,1010,u+.12,f,u);objeto(v,'cartao',905,1130,350,u-.10,f,2);objeto(v,'presente',150,1150,270,u-.2,f,3)
        return v
    if f<I[8]:                      # contrato + lupa
        v=M2.contrato(f-I[7],0);u=s(f,I[7]);objeto(v,'lupa',800-430*s_(u/1.5)+60*np.sin(u*3),720+620*s_(u/1.55),560,u-.05,f,0,som=.5,gira=-28);return v
    if f<I[9]:                      # tênis no pé
        v,a=pessoa(f);v0=v.copy();objeto(v,'caneta',185,800,390,s(f,I[8]+10),f,0);objeto(v,'tenis',905,1060,390,s(f,q(8,9.42)),f,1.5,gira=-8);return junta(v0,v,a)
    if f<I[10]:                     # não viu
        v,a=pessoa(f,150);v0=v.copy();v=poe_titulo(v,a,('','“Não viu”','',270),s(f,q(9,11.80)),y=225) if f>=q(9,11.80) else v;objeto(v,'lupa',150,905,440,s(f,I[9]+10),f,0);return junta(v0,v,a)
    if f<I[12]:                     # três palavras
        v,a=pessoa(f);v0=v.copy();c=q(11,6.05)
        if f>=c-16:v=poe_titulo(v,a,('procura','3 palavras',''),s(f,c-16))
        objeto(v,'cadeado',160,770,270,s(f,c),f,0);objeto(v,'moeda',920,790,290,s(f,c+9),f,1.4);objeto(v,'ciclo',150,1100,260,s(f,c+18),f,2.6);return junta(v0,v,a)
    if f<I[14]:                     # fidelidade
        v=pagina(f);c=I[13]+30;u=s(f,c);w=min(1,mola(u,10,.85)) if u>0 else 0
        objeto(v,'cadeado',540,560-345*w,600-360*w,s(f,I[12])+.06,f,0)
        if u>0:app(v,'fidelidade',352,u,680)
        cartaz(v,f,900 if not u>0 else 900);return v
    if f<I[17]:                     # multa
        v=pagina(f,True);c=I[15]+20;u=s(f,c);w=min(1,mola(u,10,.85)) if u>0 else 0
        objeto(v,'moeda',540,800-330*w,760-330*w,s(f,I[14])+.06,f,0,som=.6);objeto(v,'cartao',215,430,300,s(f,c+10),f,1,som=.6);objeto(v,'cadeado',880,440,250,s(f,c+18),f,2,som=.6);app(v,'multa',740,u,920);return v
    if f<I[18]:                     # renovação
        v=pagina(f);u=s(f,I[17]);objeto(v,'ciclo',540,545,560,u+.06,f,0,gira=-150*u);objeto(v,'dez',185,560,270,u-.05,f,1);objeto(v,'jan',895,560,270,u-.18,f,2);cartaz(v,f);return v
    if f<FALA:
        v,a=pessoa(f);v0=v.copy();objeto(v,'dez',885,770,320,s(f,I[18]+6),f,0);objeto(v,'cartao',925,1100,290,s(f,I[18]+22),f,1.5);return junta(v0,v,a)
    v=pagina(f);u=s(f,FALA)
    if f<FALA+VIRA:                 # ele fala o final, com o ciclo girando em cima
        objeto(v,'ciclo',540,545,600,u+.06,f,0,gira=-190*s_(u/1.2));objeto(v,'dez',540,545,270,1,f,1,sai=u-.42);objeto(v,'jan',540,545,290,u-.47,f,1);objeto(v,'halter',175,420,270,u-.62,f,2);objeto(v,'cartao',905,420,270,u-.78,f,3);cartaz(v,f,r=fala_final(f-FALA)[0]);return v
    u=s(f,FALA+VIRA);objeto(v,'ciclo',540,820,900,u+.10,f,0,gira=-190-40*u);objeto(v,'jan',540,820,430,u+.2,f,1);objeto(v,'halter',215,400,300,u+.05,f,2);objeto(v,'cartao',870,400,300,u+.0,f,3);objeto(v,'tenis',205,1230,320,u-.06,f,4);objeto(v,'rocky',870,1190,470,u-.02,f,1,gira=-80*(1-min(1.06,mola(u-.02,9,.6))));return v
# ---- legenda: 1 a 3 palavras, no tempo da fala
G=[(0,'Em janeiro'),(1.0,'você tá'),(1.32,'entrando'),(1.6,'na academia'),(2.0,'prometendo'),(2.8,'tudo'),(3.2,'em março'),(3.8,'já parou'),(4.2,'de ir'),(4.8,'já acabou'),(5.1,'tudo'),(5.4,'Aí chega'),(5.7,'dezembro'),(6.2,'você ainda'),(6.9,'tá pagando'),(7.7,'Acontece que'),(8.3,'lá no contrato'),(8.8,'tava escrito'),(9.35,'só que você'),(9.9,'já assinou'),(10.3,'tudo'),(10.5,'com o tênis'),(10.9,'no pé'),(11.2,'O problema'),(11.8,'foi que'),(12.25,'você não viu'),(12.9,'Antes de'),(13.2,'assinar'),(13.5,'o contrato'),(13.8,'vai procurar'),(14.2,'três palavras'),(14.76,'Fidelidade'),(15.3,'significa'),(15.8,'quantos meses'),(16.4,'você vai'),(16.65,'ficar preso'),(17.2,'Multa'),(17.8,'quanto custa'),(18.6,'pra você sair'),(19.1,'antes do prazo'),(19.85,'E a renovação'),(20.6,'Se você'),(20.95,'não avisar...'),(FALA/60+.10,'começa tudo'),(FALA/60+.86,'de novo')]
G=[(g*1.06/VEL if g<FALA/60*VEL/1.06 else g,x) for g,x in G[:-2]]+G[-2:]   # tempos medidos na velocidade 1,06
def leg(v,f):
    i=max(j for j,g in enumerate(G) if g[0]*60<=f+.01);t0,tx=G[i];t=f/60-t0;k=('l',tx)
    if FALA<=f<FALA+6:return
    if k not in T_:
        F=FN(76);m=Image.new('L',(W,190));d=ImageDraw.Draw(m);d.text((W/2,95),tx,font=F,fill=255,anchor='mm');w=d.textlength(tx,font=F);p=Image.new('L',(W,190));ImageDraw.Draw(p).rounded_rectangle([W/2-w/2-30,36,W/2+w/2+30,156],26,fill=255);T_[k]=(np.asarray(m).astype('f4')/255,np.asarray(p).astype('f4')/255)
    a,p=T_[k];pg=I[3]<=f<I[7] or I[12]<=f<I[18] or f>=FALA;papel=I[7]<=f<I[8];sp_=I[3]<=f<I[6] or I[12]<=f<I[14] or I[17]<=f<I[18] or FALA<=f<FALA+VIRA;y=(900 if sp_ else 1445)-95;e=1-np.exp(-20*t);o=min(1,.4+t/.05);y=y+int(16*(1-e))
    if pg or papel:
        R=v[y:y+190];g=cv2.GaussianBlur(R,(0,0),16)*.35+np.array([.045,.08,.15],'f4')*.65;A=(p*.86*o)[...,None];v[y:y+190]=R*(1-A)+g*A
    else:sobre(v,np.zeros((190,W,3),'f4'),np.clip(cv2.GaussianBlur(a,(0,0),13)*1.1,0,.6)*o,0,y+5)
    sobre(v,np.ones((190,W,3),'f4')*np.array([1,.985,.955],'f4'),a*o,0,y)
def quadro(f):
    v=np.array(cena(f),'f4');leg(v,f);i,j=(f*37)%64,(f*53)%64;v=v+M2.GR[f%3][i:i+H,j:j+W]*(2.4/255);return (np.clip(v,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    a=sys.argv
    if len(a)>4:
        SO=[int(x) for x in a[4].split(',')];o=Image.new('RGB',(360*min(6,len(SO)),640*-(-len(SO)//6)))
        for i,f in enumerate(SO):o.paste(Image.fromarray(quadro(f)).resize((360,640),1),(360*(i%6),640*(i//6)))
        o.save(a[3],quality=92);sys.exit()
    F0,F1=int(a[1]),int(a[2]);w=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(60//PS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',a[3]],stdin=sp.PIPE)
    for f in range(F0,F1,PS):w.stdin.write(quadro(f).tobytes())
    w.stdin.close();w.wait();print('pronto',F0,F1)
