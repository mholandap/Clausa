# Rastreia a gravação inteira: quadros-chave nítidos + SIFT + RANSAC. Entrada: $PASTA/s/%04d.png (a partir de 0) e $PASTA/pts.txt.
# Saída: H6.npy (mundo -> quadro) e sh6.npy (nitidez de cada quadro). Usa só a parte de baixo da imagem (y>620 de 1280): ajuste à cena.
import os,cv2,numpy as np
from multiprocessing import Pool
D=os.environ['PASTA'].rstrip('/')+'/';cv2.setNumThreads(1);K=list(range(0,550,15))
def ft(i):
    cl=cv2.createCLAHE(3,(8,8));g=cv2.imread(D+'s/%04d.png'%i,0);sh=cv2.Laplacian(g[800:],cv2.CV_64F).var();g=cl.apply(g);m=np.zeros_like(g);m[620:]=255
    k,d=cv2.SIFT_create(2500).detectAndCompute(g,m);return np.float32([a.pt for a in k]),d,sh
def par(a):
    (p0,d0,_),(p1,d1,_)=a
    m=[x for x,y in cv2.BFMatcher().knnMatch(d0,d1,k=2) if x.distance<.75*y.distance]
    if len(m)<8:return None,0
    A,ma=cv2.estimateAffinePartial2D(p0[[x.queryIdx for x in m]],p1[[x.trainIdx for x in m]],method=cv2.RANSAC,ransacReprojThreshold=2,maxIters=3000)
    return A,(0 if ma is None else int(ma.sum()))
if __name__=='__main__':
    with Pool(4) as p:
        F=p.map(ft,range(550),chunksize=8);sh=np.array([f[2] for f in F])
        ks=[max(range(max(0,k-5),min(550,k+6)),key=lambda i:sh[i]) for k in K]          # quadros-chave nítidos
        ch=p.map(par,[(F[a],F[b]) for a,b in zip(ks,ks[1:])])
        near=[int(np.argmin([abs(k-i) for k in ks])) for i in range(550)]
        r=p.map(par,[(F[ks[n]],F[i]) for i,n in enumerate(near)],chunksize=8)
    h=lambda A:np.vstack([A,[0,0,1]]);G=[np.eye(3)]
    for A,_ in ch:G.append(h(A)@G[-1])
    c0=near[150];inv=np.linalg.inv(G[c0]);H=[];inl=[]
    for i,(A,n) in enumerate(r):
        H.append((h(A)@G[near[i]]@inv) if n>60 else np.full((3,3),np.nan));inl.append(n)
    H=np.array(H);
    for a in range(3):
        for b in range(3):
            v=H[:,a,b];ok=~np.isnan(v);H[:,a,b]=np.interp(np.arange(550),np.where(ok)[0],v[ok])
    np.save(D+'H6.npy',H);np.save(D+'sh6.npy',sh)
    print('chave min inliers',min(n for _,n in ch))
    pts=np.loadtxt(D+'pts.txt');c=np.array([360,530,1.])
    for i in range(0,550,15):
        q=H[i]@c-c;print(round(pts[i],1),q[:2].round().astype(int),round(np.degrees(np.arctan2(H[i][1,0],H[i][0,0])),1),round(np.hypot(H[i][0,0],H[i][1,0]),2),inl[i],int(sh[i]),end=' | ')
