import sys,numpy as np
from PIL import Image,ImageFilter
def pos(im,sem=0,grao=2.6):
    W,H=im.size;k=W/1080;a=np.asarray(im.convert('RGB')).astype('f4')/255;l=a**2.2
    al=np.clip(l-.55,0,1);b=Image.fromarray((np.clip(al*2,0,1)*255).astype('u1'))
    g1=np.asarray(b.filter(ImageFilter.GaussianBlur(9*k))).astype('f4')/255;g2=np.asarray(b.filter(ImageFilter.GaussianBlur(55*k))).astype('f4')/255
    l=l+g1*.16+g2*.30*np.array([1.15,.95,.8]);y,x=np.mgrid[0:H,0:W];d=((x/W-.5)**2+((y/H-.5)*1.1)**2);l*=(1-.55*d)[...,None]
    a=np.clip(l,0,1)**(1/2.2);a=.012+a*.985;R=np.random.default_rng(sem);n=R.normal(0,1,(H,W,1))*.75+R.normal(0,1,(H,W,3))*.35
    n=(n+np.roll(n,1,0)+np.roll(n,1,1))/1.75;a+=n*grao/255*1.4*(1-.5*a);return Image.fromarray((np.clip(a,0,1)*255).astype('u1'))
if __name__=='__main__':pos(Image.open(sys.argv[1])).save(sys.argv[2])
