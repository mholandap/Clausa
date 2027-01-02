import numpy as np,subprocess,os,sys
from PIL import Image,ImageFilter
from scipy import ndimage as N
W,H=1296,2304
def exr(p):
    o=subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().split(',');w,h=int(o[0]),int(o[1])
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','gbrpf32le','-'],capture_output=True).stdout,np.float32).reshape(3,h,w);return np.stack([a[2],a[0],a[1]],2)
rs=lambda a:np.asarray(Image.fromarray(a).resize((W,H),Image.BICUBIC))
os.makedirs('i',exist_ok=True)
def fonte(n):return ('pl/'+n) if os.path.exists(f'pl/{n}.png') else ('pl/t'+n)
for n in('tarde','quebrada','manha'):
    f=fonte(n)
    if not os.path.exists(f+'.png'):continue
    im=Image.open(f+'.png').convert('RGB').resize((W,H),Image.LANCZOS);
    if 0:
        v=np.asarray(im).astype(float)/255;v=1-(1-v)**1.32;g=v.mean(2,keepdims=True);v=g+(v-g)*1.22;v*=np.array([1.05,1.0,.95]);im=Image.fromarray((np.clip(v,0,1)*255).astype('uint8'))
    im.save(f'i/{n}.jpg',quality=94)
    z=exr(f+'_z_0001.exr')[...,0];z=N.median_filter(N.minimum_filter(z,3),5);iz=np.clip(3.2/np.maximum(z,.1),0,1);iz=rs((N.minimum_filter(N.maximum_filter(iz,5),3)*255).astype('uint8'));Image.fromarray(N.gaussian_filter(iz.astype(float),2).astype('uint8')).save(f'i/{n}_z.png')
    if n=='tarde':
        no=exr(f+'_n_0001.exr');al=exr(f+'_a_0001.exr').mean(2);l=np.log(np.maximum(z,.1));l=np.minimum(l,5)
        s=lambda a,g:np.hypot(N.gaussian_filter(a,g,(0,1)),N.gaussian_filter(a,g,(1,0)))
        esc=z.shape[1]/1296;L0=np.asarray(Image.open(f+'.png').convert('L')).astype(float)/255;L0=N.median_filter(L0,3)
        nl=np.stack([N.median_filter(N.gaussian_filter(no[...,i],2.2*esc),5) for i in range(3)],2)
        e1=sum(s(nl[...,i],1.2*esc) for i in range(3));e2=s(l,max(.6,1.1*esc))*5;lg=np.log(L0+.06);e3=s(lg-N.gaussian_filter(lg,14*esc),max(.6,1.1*esc))*1.9
        e=np.clip(np.maximum(np.maximum(np.clip(e1*2.6-.16,0,1),np.clip(e2-.06,0,1)),np.clip(e3-.10,0,.8)),0,1)**.9;gl=N.gaussian_filter(e,5*esc)
        lum=np.asarray(Image.open(f+'.png').convert('L')).astype(float)/255
        y=np.linspace(0,1,z.shape[0])[:,None];prof=np.clip(1-l/4.2,0,1)
        b=np.stack([.018+.03*lum,.085+.10*lum+.03*prof,.22+.17*lum+.06*prof],2)*(1.05-.25*y)[...,None]
        b=b+e[...,None]*np.array([.42,.80,1.05])+gl[...,None]*np.array([.05,.24,.5])
        # malha de desenho técnico
        q=int(round(54*esc));g2=np.zeros(z.shape);g2[::q]=1;g2[:,::q]=1;b+=g2[...,None]*np.array([.015,.05,.085])
        Image.fromarray((np.clip(b,0,1)*255).astype('uint8')).resize((W,H),Image.LANCZOS).save('i/planta.jpg',quality=94)
for n in('saco','porco'):
    i=Image.open(f'o/{n}.png');b=i.getchannel('A').point(lambda v:255*(v>20)).getbbox();i.crop(b).save(f'i/{n}.png')
os.makedirs('i/e',exist_ok=True)
for k in range(54):
    p=f'pl/e/{k:03d}.png'
    if os.path.exists(p) and not os.path.exists(f'i/e/{k:03d}.jpg'):Image.open(p).convert('RGB').resize((1166,2073),Image.LANCZOS).save(f'i/e/{k:03d}.jpg',quality=92)
