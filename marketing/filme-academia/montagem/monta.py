import sys,os,signal,glob,subprocess as sp,numpy as np
import cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from tl import *
cv2.setNumThreads(2);W,H=1080,1920;B='/root/b3d/';F0,F1=int(sys.argv[1]),int(sys.argv[2]);OUT=sys.argv[3];SO=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None
SOBE=66   # o quarto sobe um pouco para o letreiro ficar acima do cabelo
yy,xx=np.mgrid[0:H,0:W].astype('f4');VIN=(1-.5*((xx/W-.5)**2+((yy/H-.5)*1.1)**2))[...,None]
CHAO=(1-.80*(lambda z:np.clip(z,0,1)**2*(3-2*np.clip(z,0,1)))((yy-1190)/260))[...,None]
def brilho(im):
    l=(im.astype('f4')/255)**2.2;b=np.clip((l-.55)*2,0,1);p=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA)
    g=cv2.resize(cv2.GaussianBlur(p,(0,0),2.4),(W,H))*.16+cv2.resize(cv2.GaussianBlur(p,(0,0),14),(W,H))*.30*np.array([1.15,.95,.8],'f4')
    return .012+np.clip((l+g)*VIN,0,1)**(1/2.2)*.985
def arruma(im):
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4) if im.shape[1]!=W else im
    o=np.empty_like(im);o[:H-SOBE]=im[SOBE:];o[H-SOBE:]=im[-1:];return o
le=lambda f:cv2.imread(f)[...,::-1]
C_={}
def foto(n):
    if n not in C_:
        if n in('jan','mar','dez0','dez1'):
            f=B+f'fim/{n}.png';im=le(f if os.path.exists(f) else sorted(glob.glob(B+f'ra/{n[:3]}-*.png'))[-1])
        else:
            im=le(B+'fim/dez0.png').copy();f=B+f'fim/{n}.png'
            if os.path.exists(f):
                t=le(f);k=640;im[:k]=t[:k]
        C_[n]=brilho(arruma(im))
    return C_[n]
ULT={}
def monta_q(m,f):   # quadro f (60 q/s) da montagem do mês
    k=(m,f)
    if ULT.get('k')==k:return ULT['v']
    a=B+f'an60/{m}-{f:04d}.png'
    if f%2 and os.path.exists(a):v=brilho(arruma(le(a)))
    else:
        g=lambda i:(lambda p:brilho(arruma(le(p))) if os.path.exists(p) else brilho(arruma(le(min(glob.glob(B+f'ra/{m}-*.png'),key=lambda x:abs(int(x[-8:-4])-i))))))(B+f'an/{m}-{i:04d}.png')
        if ('g',m,f//2) not in ULT:
            for q_ in [z for z in ULT if isinstance(z,tuple)]:
                if q_[2]<f//2-1:del ULT[q_]
            ULT['g',m,f//2]=g(f//2)
        v=ULT['g',m,f//2]
        if f%2:
            if ('g',m,f//2+1) not in ULT:ULT['g',m,f//2+1]=g(f//2+1)
            v=(v+ULT['g',m,f//2+1])/2
    ULT['k'],ULT['v']=k,v;return v
s_=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
DUR={'jan':112,'mar':112,'dez':120}
def pisca(f):return s_((np.sin(2*np.pi*f/72)*1.6+1)/2)
def fundo(f):
    if f<MAR:m,t='jan',f-JAN
    elif f<DEZ:m,t='mar',f-MAR
    else:m,t='dez',f-DEZ
    if f>=FIM:
        t=f-FIM;a=foto('renovacao')
        if t<26:
            k=[1,.25,.8,.15,.5,.08][min(5,t//4)] if t<24 else .06
            return a*k,('dez',k)
        j=monta_q('jan',0);k=s_((t-26)/14);return j*k+a*.05*(1-k),('jan0',k)
    d=DUR[m]
    if t<d:
        v=monta_q(m,t)
        if t>d-14:v=v+(foto(m if m!='dez' else 'dez0')-v)*s_((t-d+14)/14)
        return v,(m,min(1,.35+t/24) if t<16 else 1)
    if m!='dez':return foto(m),(m,1)
    p=pisca(f);base=foto('dez0');v=base+(foto('dez1')-base)*p
    lista=[(ESC,'escrito'),(TRES,'tres'),(FID,'fidelidade'),(MUL,'multa'),(REN,'renovacao')]
    at=[(q_,n) for q_,n in lista if f>=q_]
    if at:
        q_,n=at[-1];u=f-q_;ant=foto(at[-2][1]) if len(at)>1 else base;k=[0,1,.2,.9,.35,1][min(5,u//2)]
        v=v+((foto(n)-ant)*k+(ant-base))
    return np.clip(v,0,1),('dez',1)
# luz do Pedro em cada mês (só luz e cor; rosto e corpo ficam como são)
G={'jan':((.93,.86,.76),(1.0,.78,.50)),'mar':((.66,.71,.84),(.35,.52,1.0)),'dez':((.86,.75,.62),(1.0,.66,.34)),'jan0':((.40,.37,.34),(1.0,.78,.5))}
class Seg:
    def __init__(s,k):
        z=np.load(f'seg/{k:02d}.npz');s.a,s.f=z['a'],z['f'];s.k=k;s.p=None;s.i=-1
        c=[];m=s.a[len(s.a)//2]>128;y=np.where(m.sum(1)>30)[0][0];s.topo=y*1.5
    def quadro(s,i):
        if s.p is None or i<=s.i-1:
            s.p=sp.Popen(['ffmpeg','-nostdin','-v','quiet','-ss',str(i/60),'-i',f'seg/{s.k:02d}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE);s.i=i-1
        while s.i<i:
            b=s.p.stdout.read(W*H*3)
            if len(b)<W*H*3:break
            s.v=np.frombuffer(b,'u1').reshape(H,W,3);s.i+=1
        j=min(i/2,len(s.a)-1);a0=int(j);a1=min(a0+1,len(s.a)-1);w=j-a0;mx=lambda A:(A[a0].astype('f4')*(1-w)+A[a1]*w)/255 if w else A[a0].astype('f4')/255
        a=cv2.resize(mx(s.a),(W,H),interpolation=cv2.INTER_CUBIC);g=cv2.resize(mx(s.f),(W,H));a=np.clip((a-.06)/.88,0,1);m=np.clip((cv2.erode(a,np.ones((5,5)))-.9)/.1,0,1)[...,None]
        c=s.v.astype('f4')/255*m+g*(1-m);q=lambda z:cv2.resize(z,(270,480),interpolation=cv2.INTER_AREA);n=q(np.clip((cv2.erode(a,np.ones((9,9)))-.97)/.03,0,1))[...,None];num=cv2.GaussianBlur(q(c)*n,(0,0),3.5);den=cv2.GaussianBlur(n,(0,0),3.5);den=den[...,None] if den.ndim==2 else den
        dentro=cv2.resize(num/np.maximum(den,1e-3),(W,H));bo=1-np.clip((cv2.GaussianBlur(cv2.erode(a,np.ones((7,7))),(0,0),2)-.35)/.6,0,1)[...,None];ok=cv2.resize(np.clip(den[...,0]*8,0,1),(W,H))[...,None]
        c=c*(1-bo*ok)+np.minimum(c,dentro*1.04)*bo*ok;return c,np.clip((a-.10)/.86,0,1)
SG={}
def pessoa(f):
    if f>=sum(D):k=len(D)-1;i=D[k]-1-(CAUDA-1-(f-sum(D)))//3*0   # segura no último trecho
    else:k=max(j for j in range(len(I)) if I[j]<=f);i=f-I[k]
    if k==len(D)-1:   # último trecho: depois do "avisar", desacelera até o fim
        c=FIM-I[k];r=D[k]-1-c
        if i>c or f>=sum(D):i=c+int((f-FIM)*r/(N-1-FIM))
    if k not in SG:SG.clear();SG[k]=Seg(k)
    return SG[k].quadro(i)
FT=lambda t:ImageFont.truetype(B+'cg.ttf',t);TX={}
def legenda(ls,des):
    k=(tuple(ls),des)
    if k in TX:return TX[k]
    im=Image.new('RGBA',(W,420));t=104 if max(map(len,ls))<16 else 92;y=70
    sh=Image.new('L',im.size);d=ImageDraw.Draw(im);e=ImageDraw.Draw(sh)
    for i,l in enumerate(ls):
        o=des and i==len(ls)-1;fo=FT(int(t*(1.16 if o else 1)));cor=(255,250,240) if o else (244,239,229);e.text((W/2,y+54),l,font=fo,fill=255,anchor='mm',stroke_width=5);d.text((W/2,y+54),l,font=fo,fill=cor+(255,),anchor='mm');y+=int(t*1.04)
    s=np.asarray(sh.filter(ImageFilter.GaussianBlur(9))).astype('f4')/255;s=np.clip(s*1.5,0,.85);a=np.asarray(im).astype('f4')/255;TX[k]=(a,s);return TX[k]
def cartao(n):
    if n in TX:return TX[n]
    im=Image.open(f'../academia/img/app-{n}.png').convert('RGB').crop((0,0,1050,456));w=860;h=round(456*w/1050);im=im.resize((w,h),1);m=Image.new('L',(w*2,h*2));ImageDraw.Draw(m).rounded_rectangle([0,0,w*2-1,h*2-1],44,fill=255);TX[n]=(np.asarray(im).astype('f4')/255,np.asarray(m.resize((w,h),1)).astype('f4')/255);return TX[n]
CARD=[(FID+14,MUL-4,'fidelidade'),(MUL+12,REN-4,'multa'),(REN+10,FIM-4,'renovacao')]
r_=np.random.default_rng(4);GR=[cv2.GaussianBlur(r_.normal(0,1,(H+64,W+64,3)).astype('f4')*.35+r_.normal(0,1,(H+64,W+64,1)).astype('f4')*.75,(0,0),.6) for _ in range(3)]
np_neve=np.random.default_rng(9).random((170,5))
PS=int(os.environ.get('PULA','1'))
def neve(f,frente):
    c=np.zeros((H,W),'f4');v=s_((f-DEZ-50)/40)*(1-s_((f-FIM)/10))
    if v<=0:return None
    for i,(x,y,z,p,q_) in enumerate(np_neve):
        if (i%6==0)!=frente:continue
        r=(5+6*z) if frente else (1.6+2.6*z);yp=(y*(H+80)+f*(1.5+2.2*z)*(1.5 if frente else .8))%(H+80)-40;xp=(x*W+26*np.sin(f/50+p*6.3))%W
        cv2.circle(c,(int(xp*8),int(yp*8)),int(r*8),float(.30 if frente else .55),-1,cv2.LINE_AA,3)
    return cv2.GaussianBlur(c,(0,0),4.5 if frente else 1.1)[...,None]*v
def quadro(f):
    b,(m,k)=fundo(f)
    if f>=DEZ and (n:=neve(f,False)) is not None:b=b+(1-b)*n*np.array([1,.95,.88],'f4')
    p,a=pessoa(f);A=a[...,None]
    pq=cv2.resize(a,(270,480),interpolation=cv2.INTER_AREA);som=cv2.resize(cv2.GaussianBlur(np.roll(pq,6,1),(0,0),14),(W,H))[...,None];b=b*(1-.34*som)*CHAO**.5
    g,r=map(lambda v:np.array(v,'f4'),G[m]);
    if m=='jan0':g=g*k+np.array(G['dez'][0],'f4')*.1*(1-k)
    else:g=g*(.18+.82*k)
    l=np.clip(p,0,1)**2.2;x=xx[...,None]/W
    lado={'jan':1.12-.34*x,'mar':1.16-.42*x,'dez':1.0-.16*np.sin(np.pi*x),'jan0':1.12-.34*x}[m];Y=(l@np.array([.21,.72,.07],'f4'))[...,None];l=(Y+(l-Y)*.84)*(g**2.2)*lado*CHAO
    borda=np.clip(a-cv2.resize(cv2.GaussianBlur(cv2.erode(pq,np.ones((3,3))),(0,0),3.2),(W,H)),0,1)[...,None]*A
    env=cv2.resize(cv2.GaussianBlur(cv2.resize(b.astype('f4'),(135,240),interpolation=cv2.INTER_AREA),(0,0),7),(W,H))
    l=l+borda*(r*.10*k*(1.3-x if m in('jan','mar','jan0') else 1)+env**2.2*.9*k);l=l/(1+.12*l);p=np.clip(l,0,1)**(1/2.2);p=.5+(p-.5)*1.05
    v=b*(1-A)+p*A
    if f>=DEZ and (n:=neve(f,True)) is not None:v=v+(1-v)*n
    for q0,q1,n in CARD:
        if q0<=f<q1:
            u=(f-q0)/60;e=1-np.exp(-9*u)*np.cos(9*u);o=min(1,u/.12)*min(1,(q1-f)/7);im,ma=cartao(n);h,w=ma.shape;y=int(1312+150*(1-e));x0=(W-w)//2;h2=min(h,H-y)
            z=np.zeros((H//4,W//4),'f4');z[(y+20)//4:(y+h2+20)//4,x0//4:(x0+w)//4]=1;v=v*(1-.5*o*cv2.resize(cv2.GaussianBlur(z,(0,0),7),(W,H))[...,None]);A2=(ma*o)[:h2,:,None];v[y:y+h2,x0:x0+w]=v[y:y+h2,x0:x0+w]*(1-A2)+im[:h2]*A2
    for q0,q1,ls,des in L:
        if q0<=f<q1:
            u=(f-q0)/60;o=min(1,u/.07+.25);y=1290+int(26*np.exp(-14*u));a_,s=legenda(ls,des);R=slice(y,y+420);v[R]=v[R]*(1-s[...,None]*o*.8);T=a_[...,3:]*o;v[R]=v[R]*(1-T)+a_[...,:3]*T
    gx=GR[f%3];i,j=(f*37)%64,(f*53)%64;v=v+gx[i:i+H,j:j+W]*(3.4/255)*(1.15-.5*v)
    return (np.clip(v,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    if SO:
        o=Image.new('RGB',(360*min(6,len(SO)),640*-(-len(SO)//6)))
        for i,f in enumerate(SO):o.paste(Image.fromarray(quadro(f)).resize((360,640),1),(360*(i%6),640*(i//6)))
        o.save(OUT,quality=92);sys.exit()
    w=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(60//PS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',OUT],stdin=sp.PIPE)
    for f in range(F0,F1,PS):
        w.stdin.write(quadro(f).tobytes())
        if f%60==0:print(f,flush=True)
    w.stdin.close();w.wait();print('pronto',F0,F1)
