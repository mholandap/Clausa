import sys,os,glob,subprocess as sp,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from tl2 import *
import json
cv2.setNumThreads(2);W,H=1080,1920;B='/root/b3d/';PS=int(os.environ.get('PULA','1'))
yy,xx=np.mgrid[0:H,0:W].astype('f4');VIN=(1-.5*((xx/W-.5)**2+((yy/H-.5)*1.1)**2))[...,None];s_=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
le=lambda f:cv2.imread(f)[...,::-1]
def brilho(im):
    if im.shape[1]!=W:
        im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4);im=np.clip(im.astype('f4')*1.55-cv2.GaussianBlur(im,(0,0),1.5).astype('f4')*.55,0,255)
    l=(im.astype('f4')/255)**2.2;b=np.clip((l-.55)*2,0,1);p=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA)
    g=cv2.resize(cv2.GaussianBlur(p,(0,0),2.4),(W,H))*.12+cv2.resize(cv2.GaussianBlur(p,(0,0),14),(W,H))*.24*np.array([1.12,.95,.82],'f4')
    return (.012+np.clip((l*1.12+g)*VIN,0,1)**(1/2.2)*.985).astype('f4')
C_={}
def foto(n):
    if n not in C_:
        if n in('jan','mar','dez0','dez1'):
            f=B+f'fim/{n}.png';im=le(f if os.path.exists(f) else B+'fim/dez0.png' if n=='dez1' else sorted(glob.glob(B+f'an/{n[:3]}-*.png'))[-1])
        else:
            im=le(B+'fim/dez0.png').copy();f=B+f'fim/{n}.png'
            if os.path.exists(f):im[:640]=le(f)[:640]
        C_[n]=brilho(im)
    return C_[n]
AN={}
def an(m,i):
    k=(m,i)
    if k not in AN:
        for z in [z for z in AN if z[0]!=m or z[1]<i-2]:del AN[z]
        p=B+f'an/{m}-{i:04d}.png'
        if not os.path.exists(p):p=min(glob.glob(B+f'an/{m}-*.png')+glob.glob(B+f'ra/{m}-*.png'),key=lambda x:abs(int(x[-8:-4])-i))
        AN[k]=brilho(le(p))
    return AN[k]
def monta(m,t):
    t=max(0,t);i=int(t);a=B+f'an60/{m}-{i:04d}.png'
    if i%2 and os.path.exists(a):
        if (m,'o',i) not in AN:AN[(m,1e6+i)]=brilho(le(a))
        return AN.pop((m,1e6+i))
    j=t/2;j0=int(j);w=j-j0;return an(m,j0) if w<.02 else an(m,j0)*(1-w)+an(m,j0+1)*w
pisca=lambda f:s_((np.sin(2*np.pi*f/72)*1.6+1)/2)
def aproxima(im,z,cy=.42):
    if z<=1.0005:return im
    M=np.array([[z,0,W/2*(1-z)],[0,z,H*cy*(1-z)]],'f4');return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
FT=lambda t:ImageFont.truetype(B+'cg.ttf',t)
# ---- Pedro: imagem real, sem recorte
SG=[(n,a,b) for n,a,b in json.load(open('segs.json'))]
class Eu:
    def __init__(s,k):
        n,a,b,_,_=P[k];s.k=k;g=next(i for i,(m,x,y) in enumerate(SG) if m==n and x<=a+.001 and y>=b-.021);s.off=a-SG[g][1];s.arq=f'seg/{g:02d}.mp4';s.p=None;s.i=-1
    def q(s,t):
        i=int(t*VEL+.5)
        if s.p is None:s.p=sp.Popen(['ffmpeg','-nostdin','-v','quiet','-ss',f'{s.off:.4f}','-i',s.arq,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
        while s.i<i:
            b=s.p.stdout.read(W*H*3)
            if len(b)<W*H*3:break
            s.v=np.frombuffer(b,'u1').reshape(H,W,3);s.i+=1
        return s.v
EU={}
LUZ=1-.42*s_((yy-1250)/600);LUZ=(LUZ*(1-.30*s_((xx/W-.62)/.5)*s_((1100-yy)/700)))[...,None]   # acalma a janela à direita e a base
def eu(k,f):
    if k not in EU:EU.clear();EU[k]=Eu(k)
    t=f-I[k];v=EU[k].q(t).astype('f4')/255;l=v**2.2;Y=(l@np.array([.21,.72,.07],'f4'))[...,None];l=np.maximum(0,Y+(l-Y)*(.90-.75*s_((Y-.45)/.35)))*np.array([1.0,.955,.87],'f4')*.86*LUZ*VIN;v=l**(1/2.2);v=np.clip(v+(v-.5)*.10*(1-np.abs(2*v-1)),0,1)
    return aproxima(v.astype('f4'),P[k][4]*(1+.00022*t)+.0001,.36)
# ---- contrato (fictício) sobre a mesa
def papel():
    if 'papel' in C_:return C_['papel']
    w,h=1500,2100;im=Image.new('RGB',(w,h),(240,234,220));d=ImageDraw.Draw(im);S_=lambda n,t:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-'+n+'.otf',t);y=130
    d.text((w/2,y),'CONTRATO DE ADESÃO',font=FT(84),fill=(24,28,40),anchor='mm');d.text((w/2,y+80),'Plano anual de academia  ·  exemplo fictício',font=S_('Medium',34),fill=(110,104,92),anchor='mm');d.line((120,y+140,w-120,y+140),fill=(150,140,120),width=3);y=350;F=S_('Regular',41);BO=S_('Bold',41);marca=[]
    for t,c,hl in(('Cláusula 1. Objeto','A ACADEMIA disponibiliza ao ALUNO o uso das salas de musculação e das aulas coletivas, nos horários de funcionamento.',0),('Cláusula 2. Prazo','O plano tem fidelidade de 12 (doze) meses, com início em 05/01/2027.',1),('Cláusula 3. Pagamento','A mensalidade será cobrada no cartão indicado pelo ALUNO, todo dia 5 de cada mês.',0),('Cláusula 4. Cancelamento','O cancelamento antes do fim da fidelidade sujeita o ALUNO a multa de 30% (trinta por cento) sobre as mensalidades restantes.',1),('Cláusula 5. Renovação','O contrato será renovado automaticamente por igual período, salvo aviso por escrito com 30 (trinta) dias de antecedência.',1)):
        d.text((130,y),t,font=BO,fill=(24,28,40));y+=66;ln='';out=[]
        for p in c.split():
            if d.textlength(ln+p,font=F)>w-270:out.append(ln);ln=''
            ln+=p+' '
        out.append(ln)
        for o in out:
            if hl:marca.append((122,y-6,int(130+d.textlength(o.strip(),font=F)+10),y+54))
            d.text((130,y),o,font=F,fill=(44,46,54));y+=64
        y+=52
    d.line((130,y+150,680,y+150),fill=(60,60,60),width=3);d.text((130,y+166),'Assinatura do ALUNO',font=S_('Regular',32),fill=(110,104,92))
    pts=[(170+i*4.1,y+110-46*np.sin(i*.33)*np.exp(-((i-40)/60)**2)-16*np.sin(i*.9)) for i in range(110)];d.line(pts,fill=(28,44,110),width=7,joint='curve')
    a=np.asarray(im).astype('f4')/255;r=np.random.default_rng(1);a*=1+.018*cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.6)[...,None]*2
    me=le(B+'t/laminate_floor_02/Diffuse.jpg');me=cv2.resize(cv2.rotate(me,cv2.ROTATE_90_CLOCKWISE),(W+400,H+400)).astype('f4')/255*np.array([.36,.31,.29],'f4');C_['papel']=(a,marca,me);return C_['papel']
def contrato(u,n):
    a,ma,me=papel();a=a.copy();k=u/60
    for i,(x0,y0,x1,y1) in enumerate(ma):
        e=s_((k-.12-.13*i)/.20);x=int(x0+(x1-x0)*e)
        if e>0:a[y0:y1,x0:x]*=np.array([1.0,.86,.42],'f4')
    h,w=a.shape[:2];z=1+.05*k;c=np.float32([[120,250],[985,192],[1050,1650],[45,1715]]);c=(c-[540,900])*z+[540,900];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(c))
    p=cv2.warpPerspective(a,M,(W,H),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.ones((h,w),'f4'),M,(W,H));f=me[200:200+H,200:200+W];so=cv2.GaussianBlur(np.roll(m,(26,-20),(0,1)),(0,0),24);f=f*(1-.7*so[...,None]);lz=(1.02-.36*xx/W-.20*yy/H)[...,None]
    v=(f*(1-m[...,None])+p*m[...,None])*lz;b=cv2.GaussianBlur(v,(0,0),5);g=s_((np.abs(yy-960)-620)/420)[...,None];return np.clip((v*(1-g)+b*g)*VIN,0,1)
# ---- tela real do app, grande, com o quarto desfocado atrás
ALT={'fidelidade':716,'multa':664,'renovacao':612}
def cartao(n):
    k='c'+n
    if k not in C_:
        im=Image.open(f'../academia/img/app-{n}.png').convert('RGB').crop((0,0,1050,ALT[n]));w=940;h=round(ALT[n]*w/1050);im=im.resize((w,h),1);m=Image.new('L',(w*2,h*2));ImageDraw.Draw(m).rounded_rectangle([0,0,w*2-1,h*2-1],52,fill=255);C_[k]=(np.asarray(im).astype('f4')/255,np.asarray(m.resize((w,h),1)).astype('f4')/255)
    return C_[k]
def palavra(n,u,f,fim):
    k=[0,1,.25,1][min(3,u//2)];b=foto(n);b=b*(.35+.65*k);k2='b'+n
    if k2 not in C_:C_[k2]=cv2.GaussianBlur(foto(n),(0,0),9)
    e=s_((u-8)/14);mk=(e*s_((yy-640)/160))[...,None];v=b*(1-mk)+C_[k2]*.52*mk;v=aproxima(v.astype('f4'),1+.0004*u,.3)
    im,ma=cartao(n);h,w=ma.shape;t=max(0,u-7)/60;q_=1-np.exp(-10*t)*np.cos(10*t);o=min(1,t/.1);y=int(770+230*(1-q_));x=(W-w)//2;z=np.zeros((H//4,W//4),'f4');z[(y+26)//4:min(H,y+h+26)//4,x//4:(x+w)//4]=1
    v=v*(1-.55*o*cv2.resize(cv2.GaussianBlur(z,(0,0),9),(W,H))[...,None]);A=(ma*o)[...,None];v[y:y+h,x:x+w]=v[y:y+h,x:x+w]*(1-A)+im*A;return v
RN=np.random.default_rng(9).random((150,5))
def neve(f,ini):
    c=np.zeros((H,W),'f4');v=s_((f-ini-40)/40)
    if v<=0:return 0
    for i,(x,y,z,p,q_) in enumerate(RN):
        r=1.8+3.6*z;yp=(y*(H+80)+f*(1.2+2.4*z))%(H+80)-40;xp=(x*W+26*np.sin(f/50+p*6.3))%W;cv2.circle(c,(int(xp*8),int(yp*8)),int(r*8),float(.30+.35*(1-z)),-1,cv2.LINE_AA,3)
    return cv2.GaussianBlur(c,(0,0),1.6)[...,None]*v*np.array([1,.96,.9],'f4')
RIT={'jan':1.0,'mar':1.12,'dez':1.05}
def plano(f):
    n,a,b,k=next(p for p in PL if p[1]<=f<p[2]);u=f-a
    if n=='eu':return eu(k,f)
    if n in RIT:
        d=112 if n!='dez' else 118;t=u*RIT[n]
        if t<d:
            v=monta(n,t)
            if t>d-16:v=v+(foto('dez0' if n=='dez' else n)-v)*s_((t-d+16)/16)
        else:v=foto(n if n!='dez' else 'dez0')
        if n=='dez':
            if t>=d:v=v+(foto('dez1')-foto('dez0'))*pisca(f)*s_((t-d)/20)
            s=neve(f,a);v=v+(1-v)*s
        return aproxima(v.astype('f4'),1+.00035*u,.45)
    if n=='papel':return contrato(u,b-a)
    if n=='volta':
        if u<26:return foto('renovacao')*([1,.25,.75,.12,.45,.05,.03][min(6,u//4)])
        return monta('jan',0)*s_((u-26)/14)
    return palavra(n,u,f,b)
TX={}
def legenda(ls,onde):
    k=(tuple(ls),onde)
    if k in TX:return TX[k]
    im=Image.new('RGBA',(W,460));sh=Image.new('L',im.size);d=ImageDraw.Draw(im);e=ImageDraw.Draw(sh);t=122 if max(map(len,ls))<15 else 108;y=90 if len(ls)>1 else 130;cor=(17,28,52) if onde=='eu' else (250,245,235)
    for l in ls:
        fo=FT(t);e.text((W/2,y+50),l,font=fo,fill=255,anchor='mm',stroke_width=5);d.text((W/2,y+50),l,font=fo,fill=cor+(255,),anchor='mm');y+=int(t*.98)
    s=np.asarray(sh.filter(ImageFilter.GaussianBlur(14))).astype('f4')/255;TX[k]=(np.asarray(im).astype('f4')/255,np.clip(s*(1.3 if onde!='eu' else 0),0,.8));return TX[k]
r_=np.random.default_rng(4);GR=[cv2.GaussianBlur(r_.normal(0,1,(H+64,W+64,1)).astype('f4'),(0,0),.7)[...,None] for _ in range(3)]
def quadro(f):
    v=np.array(plano(f),'f4');n=next(p for p in PL if p[1]<=f<p[2])[0]
    for q0,q1,ls in L:
        if q0<=f<q1:
            u=(f-q0)/60;o=min(1,u/.06+.35);z=30*np.exp(-16*u);a,s=legenda(ls,n);y=int((118 if n=='eu' else 1330)+z);R=slice(y,y+460);v[R]=v[R]*(1-s[...,None]*o);T=a[...,3:]*o;v[R]=v[R]*(1-T)+a[...,:3]*T
    i,j=(f*37)%64,(f*53)%64;v=v+GR[f%3][i:i+H,j:j+W]*(3.6/255)*(1.1-.5*v);return (np.clip(v,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    a=sys.argv
    if len(a)>4:
        SO=[int(x) for x in a[4].split(',')];o=Image.new('RGB',(360*min(6,len(SO)),640*-(-len(SO)//6)))
        for i,f in enumerate(SO):o.paste(Image.fromarray(quadro(f)).resize((360,640),1),(360*(i%6),640*(i//6)))
        o.save(a[3],quality=92);sys.exit()
    F0,F1=int(a[1]),int(a[2]);w=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(60//PS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',a[3]],stdin=sp.PIPE)
    for f in range(F0,F1,PS):w.stdin.write(quadro(f).tobytes())
    w.stdin.close();w.wait();print('pronto',F0,F1)
