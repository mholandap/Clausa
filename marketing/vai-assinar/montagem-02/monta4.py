import os,sys;AQ=os.path.dirname(os.path.abspath(__file__));ar=sys.argv[:];sys.argv=['x'];sys.path.insert(0,AQ+'/../bruto-academia');os.chdir(AQ+'/../bruto-academia')
import monta3 as M;from monta3 import *
os.chdir(AQ);sys.path.insert(0,AQ);import tl;from tl import *
TV=os.environ.get('TV','tv');PL_=np.load(AQ+'/../bruto-academia/cortina.npy').astype('f4')
qs=lambda t:int(round(t*60))+(SEG if t>=5.21 else 0)+(SEG2 if t>=11.61 else 0)      # segundo da montagem -> quadro
VD={};AL={};EL=[cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)) for k in(23,11)]
def bruto(k,t):
    n,a,_=P[k];i=int(round((a-S0[n])*60+t*VEL))
    if n not in VD:VD.clear();VD[n]=[cv2.VideoCapture(f'seg/{n}.mp4'),-1,None]
    c=VD[n]
    if i<c[1] or i>c[1]+90:c[0].set(1,i);c[1]=i-1
    while c[1]<i:
        ok,im=c[0].read();c[1]+=1
        if ok:c[2]=im
    if n not in AL:AL.clear();AL[n]=np.load(f'seg/{n}.npy',mmap_mode='r')
    z=AL[n];j=min(len(z)-1.001,i/2);j0=int(j);w=j-j0;m=z[j0].astype('f4')*(1-w)+z[j0+1].astype('f4')*w
    a=np.clip((cv2.resize(m/255,(W,H),interpolation=cv2.INTER_CUBIC)-.30)/.62,0,1);o=cv2.morphologyEx((a>.35).astype('u1'),cv2.MORPH_OPEN,EL[0]);o=cv2.GaussianBlur(cv2.dilate(o,EL[1]).astype('f4'),(0,0),1.2)
    return c[2][...,::-1].astype('f4')/255,a*np.clip(o*1.4,0,1)
EXP=float(os.environ.get('EXP','.80'));ZK={12:1.08,14:1.06}
def ped(f,desce=0,z=None):
    k=max(i for i in range(len(P)) if I[i]<=f);t=f-I[k]
    if t>=D[k]:t=D[k]-1+min(6,t-D[k])*.5
    v,a=bruto(k,t);v=(v**2.2*EXP*np.array([1.03,1.0,.95],'f4'))**(1/2.2);e=a[...,None]
    r=luz((PL_*(1-e)+v*e).astype('f4'),a,(z or ZK.get(k,1.0))*(1+.00022*t),desce);return r
def cart(v,f):cartaz(v,f,r=ped(f,None)[0])
K4={}
def aprox(v,t,f=None):
    u=min(1,max(0,(t-.14)/1.28));e=.5*u**2.2+.5*u**5;z=1+.60*e+.03*max(0,t-1.42)+(.045*np.exp(-9*(t-1.42))*np.sin(38*(t-1.42)) if t>1.42 else 0);cx,cy=ROSTO;Mx=np.float32([[z,0,cx+(540-cx)*e-cx*z],[0,z,cy+(790-cy)*e-cy*z]]);o=cv2.warpAffine(v,Mx,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if f is not None:      # detalhe fino vem do original em 4K
        i=int(round((P[1][1]-7.70)*60+(f-I[1])*VEL))
        if not K4 or i<K4['i'] :K4.update(c=cv2.VideoCapture('seg/41k.mp4'),i=-1,im=None)
        while K4['i']<i:
            ok,im=K4['c'].read();K4['i']+=1
            if ok:K4['im']=im
        g=cv2.cvtColor(K4['im'],cv2.COLOR_BGR2GRAY).astype('f4')/255;z0=1+.00022*(f-I[1]);A0=np.float32([[z0,0,540*(1-z0)],[0,z0,700*(1-z0)],[0,0,1]]);X=np.vstack([Mx,[0,0,1]])@A0;lo=cv2.warpAffine(cv2.resize(g,(W,H),interpolation=cv2.INTER_AREA),X[:2],(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);hi=cv2.warpAffine(g,(X@np.diag([.5,.5,1]))[:2],(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
        al=cv2.warpAffine(np.clip(bruto(1,f-I[1])[1],0,1),X[:2],(W,H));o=o+((hi-lo)*np.clip(cv2.erode(al,np.ones((9,9))),0,1)*.9)[...,None]
    return np.clip(o,0,1).astype('f4')
ROSTO=(540,800)
# ---- papéis desenhados
def papel(tipo):
    if ('pp',tipo) in T_:return T_[('pp',tipo)]
    q=2
    if tipo=='foto':
        w,h=430*q,510*q;im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,w-1,h-1],10*q,fill=(252,250,245,255));d.rectangle([26*q,26*q,w-26*q,404*q],fill=(214,205,188,255));o=Image.open(B+('furo-12.png' if os.path.exists(B+'furo-12.png') else '../pv/furo.png')).resize((400*q,400*q),1);c=Image.new('RGBA',(w,h),(0,0,0,0));c.alpha_composite(o,(15*q,15*q));m=Image.new('L',(w,h));ImageDraw.Draw(m).rectangle([26*q,26*q,w-26*q,404*q],fill=255);im.paste(Image.alpha_composite(im,c),(0,0),m);d=ImageDraw.Draw(im);d.text((w/2,456*q),'já tava aqui',font=FN(42*q,'SemiBold'),fill=(24,38,66),anchor='mm')
    elif tipo=='laudo':
        w,h=520*q,640*q;im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,w-1,h-1],14*q,fill=(252,250,245,255));d.text((40*q,64*q),'Vistoria de entrada',font=FN(42*q),fill=(20,34,62),anchor='lm');d.text((40*q,106*q),'exemplo fictício',font=FN(22*q,'Medium'),fill=(128,122,112),anchor='lm');d.line([40*q,140*q,w-40*q,140*q],fill=(201,177,131),width=3*q)
        for i,(a_,b_) in enumerate((('Pintura','riscada'),('Torneira','ok'),('Porta','ok'),('Parede','furo na sala'))):
            y=(200+100*i)*q;d.rounded_rectangle([40*q,y-20*q,80*q,y+20*q],8*q,fill=(24,42,76));d.line([(49*q,y),(57*q,y+9*q),(72*q,y-9*q)],fill=(255,250,240),width=5*q,joint='curve');d.text((102*q,y-15*q),a_,font=FN(32*q),fill=(20,34,62),anchor='lm');d.text((102*q,y+22*q),b_,font=FN(25*q,'Medium'),fill=(122,34,48) if b_!='ok' else (110,106,98),anchor='lm')
    else:
        w,h=330*q,400*q;im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,w-1,h-1],10*q,fill=(253,250,243,255));d.rounded_rectangle([0,0,w-1,84*q],10*q,fill=(122,34,48,255));d.rectangle([0,50*q,w-1,84*q],fill=(122,34,48,255));d.text((w/2,43*q),'COBRANÇA',font=FN(36*q),fill=(255,248,236),anchor='mm');d.text((w/2,160*q),tipo,font=FN(50*q),fill=(20,34,62),anchor='mm')
        for i,l in enumerate((.8,.62,.72)):d.rounded_rectangle([34*q,(220+36*i)*q,(34+262*l)*q,(232+36*i)*q],6*q,fill=(216,208,192))
        d.text((w/2,360*q),'exemplo',font=FN(22*q,'Medium'),fill=(150,144,132),anchor='mm')
    a=np.asarray(im).astype('f4')/255;a=a.copy();a[...,:3]*=a[...,3:];T_[('pp',tipo)]=a;return a
def poe_papel(v,tipo,cx,cy,larg,ang,t,de=None):
    if t<=0:return
    a=papel(tipo);h,w=a.shape[:2];e=mola(t,11,.72);o=min(1,t/.08);z=larg/w*(.35+.65*e if de else .75+.25*e)
    if de:cx=de[0]+(cx-de[0])*e;cy=de[1]+(cy-de[1])*e
    else:cy+=70*(1-e)
    cy+=6*np.sin(t*2.1+ang);L=int(np.hypot(w,h)*larg/w*1.08)+8;X=cv2.getRotationMatrix2D((w/2,h/2),ang+(1-e)*18+1.2*np.sin(t*1.8),z);X[:,2]+=[L/2-w/2,L/2-h/2];p=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),max(.01,.34/z)) if z<.8 else a,X,(L,L),flags=cv2.INTER_LINEAR);al=p[...,3]*o
    s_4=cv2.resize(cv2.GaussianBlur(cv2.resize(al,(L//4,L//4),interpolation=cv2.INTER_AREA),(0,0),7),(L,L))*.34;sobre(v,np.zeros((L,L,3),'f4')+.05,s_4,cx-L/2+6,cy-L/2+26);sobre(v,p[...,:3]/np.maximum(p[...,3:],1e-4),al,cx-L/2,cy-L/2)
def rot(v,tx,x,y,t,tam,cor=(16,28,52),peso='Bold'):
    if t<=0:return
    k=('t',tx,tam,peso)
    if k not in T_:
        F=FN(tam,peso);w=int(F.getlength(tx))+20;m=Image.new('L',(w,tam*2));ImageDraw.Draw(m).text((w/2,tam),tx,font=F,fill=255,anchor='mm');T_[k]=np.asarray(m).astype('f4')/255
    m=T_[k];e=mola(t,14,.85);sobre(v,np.zeros(m.shape+(3,),'f4')+np.array(cor,'f4')/255,m*min(1,t/.08),x-m.shape[1]/2,y-tam+34*(1-e))
ES={}
def estatua(f,f0,f1):              # tela cheia, no jeito da cena do Rocky
    if not ES:
        g=luz(PL_.copy(),np.zeros((H,W),'f4'),1,None)[0];ES['b']=cv2.GaussianBlur(g,(0,0),14)
    t=(f-f0)/60;u=t/((f1-f0)/60);e=1-np.exp(-5.5*t);k=.92+.10*e+.05*u;tr=7*np.exp(-9*t)*np.sin(75*t)
    zb=1.10+.04*u;b=cv2.warpAffine(ES['b'],np.float32([[zb,0,540*(1-zb)],[0,zb,900*(1-zb)]]),(W,H),borderMode=cv2.BORDER_REFLECT);lz=np.exp(-(((xx-540)/470)**2+((yy-700)/640)**2))[...,None];v=(b*(.28+1.05*lz)).astype('f4')
    q=np.clip(24*(.12+.76*u),0,23.99);i=int(q);w=q-i;p=osp('estatua',i)*(1-w)+osp('estatua',i+1)*w;h=p.shape[0];z=1235*k/h;cy=790+230*(1-e)+tr;X=np.float32([[z,0,540-h/2*z],[0,z,cy-h/2*z]]);o=cv2.warpAffine(p,X,(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC);o=np.clip(o,0,1);al=o[...,3:]
    base=int(cy+.405*h*z);sb=np.exp(-(((xx-540)/520)**2+((yy-base)/46)**2)*1.6)[...,None]*.75;v=v*(1-sb)
    c=qs(6.72)
    for i,(n,px,py,g) in enumerate((('Aluguel',565,185,-4),('Pintura',185,195,10),('Furo',900,170,-9))):poe_papel(v,n,px,py,215,g,s(f,c+7*i),de=(540,620))
    v=v*(1-al)+o[...,:3]*np.array([1.03,.98,.92],'f4')
    v=v*LAT;return np.clip(v+(v-.45)*.14*(1-np.abs(2*v-1)),0,1).astype('f4')
AZ=(16,28,52);MF=(238,233,223);DO=(201,177,131)
CAPA=26;VILA=qs(2.40);TVF=(qs(27.36),qs(28.24))
def cena(f):
    if f<CAPA:
        v,a=ped(f);return poe_titulo(v,a,('Antes de assinar','Aluguel','3 palavras'),1,y=150)
    if f<VILA:                       # a TV
        v=pagina(f);u=s(f,CAPA);rot(v,'14 meses',540,170,s(f,qs(1.0)),170);objeto(v,TV,540,605,850,u+.10,f,0,som=.3);objeto(v,'jan',135,440,230,s(f,qs(1.25)),f,1);objeto(v,'dez',945,440,230,s(f,qs(1.45)),f,2.2);cart(v,f);return v
    if f<I[1]:                       # na vila
        v=pagina(f);u=s(f,VILA);objeto(v,'predio',540,470,800,u+.08,f,0);objeto(v,'chave',185,640,320,s(f,VILA+16),f,1.2);objeto(v,'sofa',880,700,360,s(f,VILA+28),f,2);cart(v,f);return v
    if f<I[2]:                       # aproximação no rosto, contínua em 60 quadros
        v,a=ped(f);return aprox(v,s(f,I[1]),f)
    if f<I[3]:return estatua(f,I[2],I[3])
    if f<I[4]:v=pagina(f);objeto(v,'balde',540,500,900,s(f,I[3])+.06,f,0);poe_papel(v,'Pintura',190,480,230,8,s(f,qs(7.8)));cart(v,f);return v
    if f<I[5]:v=pagina(f);objeto(v,'chave',400,480,760,s(f,I[4])+.06,f,0);poe_papel(v,'Moradia',810,430,280,-7,s(f,qs(9.0)));cart(v,f);return v
    if f<I[6]:                       # o furo
        v=pagina(f);u=s(f,I[5]);objeto(v,'furo',540,740,1130*(1+.022*u),u+.10,f,0,som=.4);w=s(f,qs(10.4));objeto(v,'lupa',900-300*s_(w/.8),1330-330*s_(w/.8),620,w,f,1,gira=-14,som=.4);objeto(v,'caixa',215,1240,400,s(f,I[5]+115),f,2);objeto(v,'chave',880,285,360,s(f,I[5]+154),f,1);return v
    if f<I[7]:                       # três palavras
        v,a=ped(f);v0=v.copy();c=qs(13.10)
        if f>=c:v=poe_titulo(v,a,('procura','3 palavras',''),s(f,c),y=150)
        objeto(v,'caneta',150,800,330,s(f,qs(12.1)),f,0,sai=s(f,c+16));objeto(v,'moeda',145,760,280,s(f,c+24),f,1.4);objeto(v,'lupa',930,740,300,s(f,c+33),f,0);objeto(v,'chave',925,1050,250,s(f,c+42),f,2.6);return junta(v0,v,a)
    if f<I[8]:                       # multa: diminui
        v=pagina(f,True);a=I[7];c=qs(15.05);rot(v,'Multa',540,300,s(f,a)+.12,210,MF)
        for i,(x,t_,lb) in enumerate(((225,480,'no começo'),(590,330,'no meio'),(885,205,'no fim'))):
            tt=s(f,c+15*i);objeto(v,'moeda',x,960-t_*.36,t_,tt if i else s(f,a+8),f,i,som=.6);rot(v,lb,x,1060,tt if i else s(f,c),40,DO,'SemiBold')
        w=s_((f-c)/50)
        if w>0:
            L=int(880*w);sobre(v,np.zeros((5,L+1,3),'f4')+np.array(DO,'f4')/255,np.ones((5,L+1),'f4')*.8,100,1112)
        rot(v,'Lei do Inquilinato, art. 4º',540,1190,s(f,c+40),36,(176,170,158),'Medium');return v
    if f<I[10]:                      # vistoria
        v=pagina(f);a=I[8];p=qs(18.62);g=min(1,mola(s(f,p),10,.85)) if f>p else 0;poe_papel(v,'laudo',540-215*g,500+20*g,560-60*g,-2-4*g,s(f,a)+.10);w=s(f,qs(17.5));objeto(v,'caneta',870+260*g,560,460,w,f,0,sai=s(f,p+4));poe_papel(v,'foto',765,440,420,7,s(f,p))
        objeto(v,'jan',545,730,250,s(f,qs(19.25)),f,1);cart(v,f)
        if p<=f<p+14:v=v+(1-v)*.75*np.exp(-(f-p)/4)
        return v
    if f<I[12]:                      # caução
        v=pagina(f,True);a=I[10];c=qs(21.62);rot(v,'Caução',540,300,s(f,a)+.12,200,MF)
        for i in range(3):objeto(v,'moeda',210+330*i,790,370,s(f,(a+10+9*i)),f,i*1.3,som=.6)
        rot(v,'no máximo 3 aluguéis',540,1090,s(f,c),76,DO);rot(v,'Lei do Inquilinato, art. 38, § 2º',540,1190,s(f,c+18),36,(176,170,158),'Medium');return v
    if f<I[13]:                      # saiu sem dever
        v,a=ped(f);v0=v.copy();objeto(v,'caixa',165,790,360,s(f,I[12]+6),f,0);objeto(v,'chave',915,700,320,s(f,qs(23.3)),f,1.5);return junta(v0,v,a)
    if f<I[14]:                      # volta com rendimento
        v=pagina(f);u=s(f,I[13]);c=qs(25.12);objeto(v,'ciclo',540,480,760,u+.08,f,0,gira=-120*u);objeto(v,'moeda',540,480,330+90*min(1.05,mola(s(f,c),10,.6)),s(f,I[13]+5),f,1)
        for i,(x,y,t_) in enumerate(((165,300,210),(915,300,210),(165,700,240),(915,700,240))):objeto(v,'moeda',x,y,t_,s(f,c+7*i),f,i)
        cart(v,f);return v
    if TVF[0]<=f<TVF[1]:             # a TV volta
        v=pagina(f);objeto(v,TV,540,505,1010,s(f,TVF[0])+.12,f,0,som=.3);cart(v,f);return v
    if f<TVF[0]:return ped(f)[0]
    v,a=ped(f,z=1.10);return poe_titulo(v,a,('','você','',330),s(f,TVF[1]),y=140)
G=[(0,'O Seu Madruga'),(.74,'devia'),(1.02,'14 meses'),(1.84,'de aluguel'),(2.38,'e continuava'),(3.2,'morando'),(3.5,'na vila'),(I[1]/60,'Você não é'),(4.82,'o Seu Madruga'),(I[2]/60,'No teu contrato'),(6.24,'o Seu Barriga'),(6.74,'vai cobrar'),(I[3]/60,'Vai cobrar'),(7.84,'pintura'),(I[4]/60,'vai cobrar'),(9.02,'moradia'),(I[5]/60,'vai cobrar'),(10.14,'até um furo'),(10.66,'na parede'),(11.14,'que já estava lá'),(I[6]/60,'Então'),(11.86,'antes de assinar'),(12.42,'faz o seguinte'),(13.16,'procura'),(13.62,'três palavras'),(I[7]/60,'Multa'),(14.92,'tem que diminuir'),(15.48,'com o tempo'),(15.82,'que você'),(16.16,'já cumpriu'),(I[8]/60,'Vistoria'),(17.4,'você vai pedir'),(17.86,'por escrito'),(18.62,'com foto'),(19.22,'no dia que'),(19.56,'você entrar'),(I[10]/60,'E caução'),(20.86,'em dinheiro'),(21.66,'no máximo'),(21.96,'três aluguéis'),(I[12]/60,'Você saiu'),(23.26,'sem dever nada'),(I[13]/60,'vai voltar'),(24.42,'pra você'),(24.94,'e com'),(25.4,'rendimento'),(I[14]/60,'E aí, meu filho'),(26.7,'quem vai passar'),(27.2,'a cobrar'),(27.44,'o Seu Barriga'),(TVF[1]/60,'é você')]
IX=[i/60 for i in I]+[TVF[1]/60];G=[(t if t in IX else t+(SEG/60 if t>=5.21 else 0)+(SEG2/60 if t>=11.61 else 0),x) for t,x in G];G=sorted(G+[(I[5]/60+1.95,'antes de você'),(I[5]/60+2.72,'habitar'),(I[5]/60+3.02,'a residência')])
def leg(v,f):
    i=max(j for j,g in enumerate(G) if g[0]*60<=f+.01);t0,tx=G[i];t=f/60-t0;k=('l',tx)
    if k not in T_:
        F=FN(76);m=Image.new('L',(W,190));d=ImageDraw.Draw(m);d.text((W/2,95),tx,font=F,fill=255,anchor='mm');w=d.textlength(tx,font=F);p=Image.new('L',(W,190));ImageDraw.Draw(p).rounded_rectangle([W/2-w/2-30,36,W/2+w/2+30,156],26,fill=255);T_[k]=(np.asarray(m).astype('f4')/255,np.asarray(p).astype('f4')/255)
    a,p=T_[k];cs=CAPA<=f<I[1] or I[3]<=f<I[5] or I[8]<=f<I[10] or I[13]<=f<I[14] or TVF[0]<=f<TVF[1];pg=cs or I[5]<=f<I[6];y=(900 if cs else 1445)-95;e=1-np.exp(-20*t);o=min(1,.4+t/.05);y=y+int(16*(1-e))
    if pg:
        R=v[y:y+190];g=cv2.GaussianBlur(R,(0,0),16)*.35+np.array([.045,.08,.15],'f4')*.65;A=(p*.86*o)[...,None];v[y:y+190]=R*(1-A)+g*A
    else:sobre(v,np.zeros((190,W,3),'f4'),np.clip(cv2.GaussianBlur(a,(0,0),13)*1.1,0,.6)*o,0,y+5)
    sobre(v,np.ones((190,W,3),'f4')*np.array([1,.985,.955],'f4'),a*o,0,y)
def quadro(f):
    v=np.array(cena(f),'f4');leg(v,f);i,j=(f*37)%64,(f*53)%64;v=v+M2.GR[f%3][i:i+H,j:j+W]*(2.4/255);return (np.clip(v,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    a=ar
    if len(a)>4:
        SO=[int(x) for x in a[4].split(',')];o=Image.new('RGB',(360*min(7,len(SO)),640*-(-len(SO)//7)))
        for i,f in enumerate(SO):o.paste(Image.fromarray(quadro(f)).resize((360,640),1),(360*(i%7),640*(i//7)))
        o.save(a[3],quality=92);sys.exit()
    F0,F1=int(a[1]),int(a[2]);w=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',a[3]],stdin=sp.PIPE)
    for f in range(F0,F1):w.stdin.write(quadro(f).tobytes())
    w.stdin.close();print('pronto',F0,F1,w.wait())
