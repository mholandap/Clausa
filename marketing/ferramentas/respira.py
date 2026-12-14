# Uso: python3 -I respira.py voz_entrada.wav voz_saida.wav [dB a abaixar, padrão 10]. Rodar só na voz (antes dos efeitos).
# Abaixa respirações e ruído entre as frases, sem filtrar a voz.
# Trecho "quieto" = 16 dB abaixo do pico local (1,5 s), durando 150 ms ou mais.
# Protege 100 ms depois do fim de cada palavra e 50 ms antes da próxima. Abaixa RED dB com rampas de 30 ms.
import numpy as np,subprocess,sys
from numpy.lib.stride_tricks import sliding_window_view as sw
SR=48000;ent,sai=sys.argv[1],sys.argv[2];RED=float(sys.argv[3]) if len(sys.argv)>3 else 10
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',ent,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
h=480;n=len(x)//h
db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9)
p=np.r_[np.full(75,-1e9),db,np.full(75,-1e9)];ref=sw(p,151).max(1)
dbs=np.convolve(db,np.ones(5)/5,"same")
q=dbs<ref-16
d=np.diff(np.r_[0,q.astype(int),0]);a=np.flatnonzero(d==1);b=np.flatnonzero(d==-1)
g=np.ones(n);segs=[]
for i,j in zip(a,b):
    if j-i<15: continue
    i2,j2=i+10,j-5
    if j2-i2<10: continue
    g[i2:j2]=10**(-RED/20);segs.append((i2/100,j2/100))
g=np.convolve(np.r_[np.ones(3),g,np.ones(3)],np.ones(3)/3,'same')[3:-3]
y=x*np.interp(np.arange(len(x)),np.arange(n)*h+h/2,g)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_f32le',sai],input=y.astype(np.float32).tobytes(),check=True)
print(len(segs),'trechos:',' '.join(f'{s:.2f}-{e:.2f}' for s,e in segs));print('abaixado %.1f s de %.1f s'%(sum(e-s for s,e in segs),n/100))
