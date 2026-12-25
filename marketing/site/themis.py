# Estátua da página dos advogados: pinta a foto nas cores da marca e separa os pratos da balança.
# Origem: imagem pública do modelo 3D "Lady Justice", Kenny Maguire Studio (sketchfab.com/3d-models/67b91f4d07ee423b9c5c53a08d8aa454), CC BY 4.0. O crédito no rodapé é obrigatório.
# Uso: salvar a imagem como foto.jpg (1920x1080) na pasta atual e rodar.
import numpy as np,cv2,os
g=cv2.imread('foto.jpg',0).astype(np.float32);H,W=g.shape;O='/home/user/Clausa/img/themis/';os.makedirs(O,exist_ok=True)
t=np.clip((g-11)/(238-11),0,1)
def hx(h):return [int(h[i:i+2],16) for i in(1,3,5)]
P=[(0,'#0A1322'),(.10,'#121F38'),(.34,'#44506B'),(.62,'#A99C86'),(.85,'#EADBBE'),(1,'#FFF8E8')]
xs=[p[0] for p in P];C=np.array([hx(p[1]) for p in P],float);rgb=np.stack([np.interp(t,xs,C[:,i]) for i in range(3)],-1)[...,::-1].astype(np.float32)
def poly(p,f):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array(p)],255);return cv2.GaussianBlur(m,(0,0),f).astype(np.float32)/255
E=[(392,404),(432,404),(470,700),(500,820),(500,905),(262,905),(262,820),(300,760)]
D=[(664,300),(706,300),(742,640),(790,830),(790,940),(506,940),(506,830),(560,700)]
mE,mD=poly(E,2.5),poly(D,2.5)
fundo=cv2.GaussianBlur(cv2.erode(rgb,np.ones((41,41))),(0,0),25)
m=np.clip(poly(E,2.5)+poly(D,2.5),0,1)[...,None];base=rgb*(1-m)+fundo*m
cv2.imwrite(O+'base.webp',base.round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86])
for n,mm,(x0,y0,x1,y1) in(('prato-e',mE,(250,392,512,920)),('prato-d',mD,(494,288,802,952))):
    a=np.dstack([rgb,mm*255])[y0:y1,x0:x1].round().clip(0,255).astype(np.uint8);cv2.imwrite(O+n+'.webp',a,[cv2.IMWRITE_WEBP_QUALITY,88]);print(n,[round(100*v,3) for v in(x0/W,y0/H,(x1-x0)/W)])
cv2.imwrite(O+'inteira.webp',rgb.round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84])
