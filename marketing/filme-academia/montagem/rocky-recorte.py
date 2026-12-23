import cv2,numpy as np
im=cv2.imread('es.jpg');H,W=im.shape[:2];z=np.load('z.npy')
z=cv2.morphologyEx(z,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(15,15)));cv2.fillPoly(z,[np.array([[345,1192],[368,1177],[588,1190],[584,1217],[345,1213]])],1)
z[1050:1165,:372]=0;z[1050:1160,470:517]=0
n,lb,st,_=cv2.connectedComponentsWithStats(z);z=(lb==1+np.argmax(st[1:,4])).astype('u1')
a=cv2.resize(cv2.GaussianBlur(z.astype('f4'),(0,0),1.6),(W,H),interpolation=cv2.INTER_CUBIC);a=np.clip((a-.5)/.4,0,1);a=cv2.GaussianBlur(a,(0,0),.9)
f=im.astype('f4');core=(cv2.erode((a>.95).astype('u1'),np.ones((9,9)))).astype('f4')[...,None]
d=cv2.GaussianBlur(f*core,(0,0),7)/np.maximum(cv2.GaussianBlur(core,(0,0),7)[...,None],1e-3);c=f*core+np.minimum(f,d*1.1)*(1-core)
fora=(cv2.dilate((a>.02).astype('u1'),np.ones((25,25)))==0).astype('f4')[...,None];q=lambda x:cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA)
fq,mq=q(f),q(fora)[...,None];b=fq*mq;w=mq.copy()
for s in(4,9,20,45,90):
    g=cv2.GaussianBlur(fq*mq,(0,0),s)/np.maximum(cv2.GaussianBlur(mq,(0,0),s)[...,None],1e-5);k=np.clip(cv2.GaussianBlur(mq,(0,0),s)[...,None]*6,0,1);b=b+g*k*(1-w);w=w+(1-w)*k
b=cv2.GaussianBlur(cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),26)
np.savez('r.npz',s=np.clip(c,0,255).astype('u1')[...,::-1],a=a.astype('f2'),b=np.clip(b,0,255).astype('u1')[...,::-1])
ys,xs=np.where(a>.1);L=int(max(np.ptp(ys),np.ptp(xs))*1.06);cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;M=np.float32([[1,0,L/2-cx],[0,1,L/2-cy]]);o=np.dstack([c,a*255]);o[...,:3]=np.clip(o[...,:3]*np.array([.84,.98,1.10])*1.02+3,0,255)
o=cv2.resize(cv2.warpAffine(o,M,(L,L)),(900,900),interpolation=cv2.INTER_AREA);cv2.imwrite('/root/b3d/obj/rocky-00.png',np.clip(o,0,255).astype('u1'));print(L,xs.min(),xs.max(),ys.min(),ys.max())
