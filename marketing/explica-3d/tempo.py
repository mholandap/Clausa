# amarra o tempo do projeto (cena) ao tempo real da narração; gera tempo.js e serve ao som.py
import numpy as np,json
A=[(0,0),(4,2.8),(5.6,4.15),(8.1,6.8),(10.45,9.45),(11.7,10.5),(12.9,11.74),(14.6,14.15),(15.6,15.1),(18.3,17.9),(20.5,19.5),(22.2,21.75),(24,23.9),(26.1,25.45),(28,28.4),(29.1,29.3),(31.1,30.6),(32.2,32),(34.4,33.8),(36.4,36.4),(37.5,37.6),(38.8,38.9),(40.6,40.65),(42.4,41.8),(43.6,43.15),(45,45),(46.5,46.7),(48,48.25),(50.3,50.05),(51.4,51.25),(53.2,52.8),(55.1,54.5),(57,56.05),(60.1,58.1),(61.3,58.8),(63.2,60.8),(64.6,62.2),(66.5,64.4)]
P,V=map(np.array,zip(*A));P=P*1.;V=V*1.
def pchip(x,y,q):
    h=np.diff(x);d=np.diff(y)/h;m=np.zeros_like(y);w1=2*h[1:]+h[:-1];w2=h[1:]+2*h[:-1]
    m[1:-1]=(w1+w2)/(w1/d[:-1]+w2/d[1:]);m[0],m[-1]=d[0],d[-1]
    i=np.clip(np.searchsorted(x,q,'right')-1,0,len(h)-1);s=(q-x[i])/h[i]
    return y[i]*(1+2*s)*(1-s)**2+h[i]*m[i]*s*(1-s)**2+y[i+1]*s*s*(3-2*s)+h[i]*m[i+1]*s*s*(s-1)
FIM=V[-1];q=np.arange(0,FIM+1/60,1/60);tab=pchip(V,P,np.minimum(q,FIM))
real=lambda t:float(np.interp(t,tab,q)) if t<=tab[-1] else FIM+1e3
L=[(0,1.0,'VOCÊ CONSTRUIU'),(1.0,1.62,'A <b>CASA</b>'),(1.62,2.5,'NO LOTE <b>ERRADO</b>'),(2.8,3.85,'DE QUEM <b>ELA É?</b>'),(4.25,5.95,'SEU <b>TERRENO</b> ERA ESSE'),(6.8,9.15,'A CASA TÁ NO <b>DO VIZINHO</b>'),(9.55,10.45,'PELA <b>REGRA</b>'),(10.5,11.45,'A CASA É <b>DELE</b>'),(11.74,12.45,'PAREDE'),(12.45,13.3,'<b>TELHADO</b>'),(13.35,14.0,'<b>TUDO</b>'),(14.3,14.8,'SÓ QUE'),(14.8,16.4,'SE VOCÊ <b>ACHAVA</b>'),(16.4,17.75,'QUE O TERRENO <b>ERA SEU</b>'),(17.9,19.4,'ELE TE <b>INDENIZA</b>'),(19.6,21.4,'OLHA A <b>VIRADA</b>'),(21.75,23.6,'O TERRENO: <b>50 MIL</b>'),(23.9,25.4,'A CASA: <b>200 MIL</b>'),(25.5,28.35,'SE A CASA VALE <b>MUITO MAIS</b>'),(28.4,28.95,'QUEM FICA'),(28.95,30.2,'COM O TERRENO <b>É VOCÊ</b>'),(30.6,31.8,'NÃO É <b>DE GRAÇA</b>'),(32,33.6,'VOCÊ <b>INDENIZA</b> O VIZINHO'),(33.85,36.15,'NÃO FAZ <b>DE PROPÓSITO</b>'),(36.4,37.35,'SE VOCÊ <b>SABIA</b>'),(37.6,38.35,'PERDE A <b>CASA</b>'),(38.38,40.45,'E NÃO RECEBE <b>NADA</b>'),(40.9,41.75,'E SE O <b>VIZINHO</b>'),(41.8,42.7,'TAMBÉM <b>SABIA</b>'),(43.15,44.3,'VIU A <b>OBRA</b> INTEIRA'),(44.4,46.2,'E FICOU <b>QUIETO?</b>'),(46.7,48.1,'ELE FICA COM A <b>CASA</b>'),(48.2,49.7,'MAS <b>PAGA</b> O VALOR DELA'),(50.0,51.0,'DICA DE <b>OURO</b>'),(51.2,52.6,'ANTES DO 1º <b>TIJOLO</b>'),(52.8,54.35,'PEGA A <b>MATRÍCULA</b>'),(54.5,55.95,'CONFERE O <b>LOTE</b>'),(56.0,57.6,'CHAMA UM <b>TOPÓGRAFO</b>'),(58.1,58.7,'E O <b>MURO</b>'),(58.72,60.4,'QUE ENTROU <b>MEIO METRO?</b>'),(60.75,61.95,'COMENTA <b>"MURO"</b>'),(62.15,64.0,'CONTO NO <b>PRÓXIMO</b>')]
if __name__=='__main__':
    v=np.diff(tab)*60;print('velocidade da cena',v.min().round(2),v.max().round(2),'fim',FIM)
    open('tempo.js','w').write('window.TAB='+json.dumps([round(float(z),4) for z in tab])+';window.LEG='+json.dumps(L,ensure_ascii=False)+';')
