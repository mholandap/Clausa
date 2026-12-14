# Suaviza a pele do rosto, de leve (só dentro do rosto detectado e nos tons de pele), mantendo a textura fina.
# Uso: python3 -I pele.py pasta_de_quadros_jpg pasta_saida   (forca 0.7 aprovada pelo Pedro em 14/12)
import cv2,numpy as np,sys,glob,os
fc=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
ult=[None]
def pele(img,forca=0.7):
    g=cv2.cvtColor(cv2.resize(img,(270,480)),cv2.COLOR_BGR2GRAY)
    f=fc.detectMultiScale(g,1.1,5,minSize=(60,60))
    if len(f): ult[0]=max(f,key=lambda r:r[2]*r[3])*4
    reg=np.zeros(img.shape[:2],np.uint8)
    if ult[0] is not None:
        x,y,w,h=ult[0];cv2.ellipse(reg,(x+w//2,y+int(h*.55)),(int(w*.75),int(h*.85)),0,0,360,255,-1)
    else: return img
    ycc=cv2.cvtColor(img,cv2.COLOR_BGR2YCrCb)
    sk=cv2.inRange(ycc,(40,135,85),(255,180,130))
    m=cv2.GaussianBlur(cv2.bitwise_and(sk,reg),(41,41),0).astype(np.float32)/255*forca
    lis=cv2.bilateralFilter(img,0,26,9)
    # devolve um pouco da textura fina para não ficar plástico
    tex=img.astype(np.float32)-cv2.GaussianBlur(img,(0,0),1.2).astype(np.float32)
    out=img.astype(np.float32)*(1-m[...,None])+(lis.astype(np.float32)+0.45*tex)*m[...,None]
    return np.clip(out,0,255).astype(np.uint8)
if __name__=='__main__':
    src,dst=sys.argv[1],sys.argv[2];os.makedirs(dst,exist_ok=True)
    for p in sorted(glob.glob(src+'/*.jpg')):
        cv2.imwrite(dst+'/'+os.path.basename(p),pele(cv2.imread(p)),[cv2.IMWRITE_JPEG_QUALITY,95])
