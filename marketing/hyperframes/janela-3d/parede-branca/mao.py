import cv2, numpy as np, glob, json, sys
fs=sorted(glob.glob('q/*.jpg')); out={}
import os; os.makedirs('m',exist_ok=True)
for i,f in enumerate(fs):
    im=cv2.imread(f); lab=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),2),cv2.COLOR_BGR2LAB).astype(np.float32)
    c=(lab[...,1]-128)*1.0+(lab[...,2]-128)*1.0
    m=np.clip((c-14)/10,0,1)
    mb=(m>.5).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(mb)
    keep=np.zeros_like(mb)
    for k in range(1,n):
        if st[k,4]>6000: keep[l==k]=1
    m=m*cv2.dilate(keep,np.ones((15,15),np.uint8))
    m=cv2.GaussianBlur(m,(0,0),1.5)
    cv2.imwrite('m/%04d.png'%i,(m*255).astype(np.uint8))
    ys,xs=np.nonzero(keep)
    if len(xs)<3000: out[i]=None; continue
    # ponta: extremo na direção cima-direita e extremo à direita
    s=xs*0.6-ys*0.8; j=np.argmax(s); r=np.argmax(xs)
    out[i]={'a':int(len(xs)),'ur':[int(xs[j]),int(ys[j])],'r':[int(xs[r]),int(ys[r])],'top':[int(xs[np.argmin(ys)]),int(ys.min())]}
json.dump(out,open('tips.json','w'))
for i in range(0,322,10): print(i,out[i])
