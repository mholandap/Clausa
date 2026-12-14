# Remove a espinha da testa: procura o "desenho" dela (molde tirado do 1º quadro de cada trecho) perto da posição anterior.
# Uso: import espinha; pos,notas=espinha.seguir(lista_de_quadros,(x,y)); espinha.apagar(img,pos[i]). Semente (x,y) marcada à mão no 1º quadro de cada trecho; conferir com folha de recortes.
import cv2,numpy as np
def canal(img):
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32)
    g=lab[...,0]-cv2.GaussianBlur(lab[...,0],(0,0),12);a=lab[...,1]-cv2.GaussianBlur(lab[...,1],(0,0),12)
    return (g+2*a).astype(np.float32)
def seguir(paths,seed,H=26,busca=45):
    img=cv2.imread(paths[0]);c=np.array(seed,float);k=canal(img)
    T=k[int(c[1])-H:int(c[1])+H+1,int(c[0])-H:int(c[0])+H+1].copy();pos=[c.tolist()];notas=[1.0]
    for p in paths[1:]:
        k=canal(cv2.imread(p));x0,y0=int(c[0])-H-busca,int(c[1])-H-busca
        S=k[y0:y0+2*(H+busca)+1,x0:x0+2*(H+busca)+1]
        r=cv2.matchTemplate(S,T,cv2.TM_CCOEFF_NORMED);_,mx,_,ml=cv2.minMaxLoc(r)
        if mx>0.35: c=np.array([x0+ml[0]+H,y0+ml[1]+H],float)
        pos.append(c.tolist());notas.append(mx)
    return pos,notas
def apagar(img,c,ax=(25,21),off=(3,3)):
    mk=np.zeros(img.shape[:2],np.uint8);cv2.ellipse(mk,(int(c[0]+off[0]),int(c[1]+off[1])),ax,35,0,360,255,-1)
    out=cv2.inpaint(img,mk,13,cv2.INPAINT_TELEA)
    soft=cv2.GaussianBlur(mk,(0,0),5).astype(np.float32)[...,None]/255
    return (img*(1-soft)+out*soft).astype(np.uint8)
