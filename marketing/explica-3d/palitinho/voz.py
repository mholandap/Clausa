import numpy as np,json,subprocess,re
TX=["Ei! Volta *aqui com os meus *R$_4.500!","Saí do aluguel, e o dono falou que a *caução já *era. Motivo?","A *parede *desbotou.","Só que parede desbotada é uso *normal. Isso ele *não pode cobrar.","E tem uma parte que ele *não me *contou.","Esse dinheiro tinha que estar na *poupança. E o que *rendeu também é *meu.","Agora, se eu *quebrei a *porta, aí eu *pago.","Por isso, no dia que você *entrar, *filma *tudo. Até o *rodapé.","Ele fala que já estava assim, você *mostra o *vídeo.","E *música alta até a *meia-noite? O *vizinho pode, ouvir?","Comenta *BARULHO, que é o próximo."]
R=json.load(open('orig.json'));W=[]
for a,b,t in R:
    if W and (t.startswith(('$','.','-')) ):W[-1][1]=b;W[-1][2]+=t
    else:W.append([a,b,t])
W=[w for w in W];k=next(i for i,w in enumerate(W) if w[2]=='roda-pé.')
n=sum(len(z.split()) for z in TX);assert n==len(W),(n,len(W),[w[2] for w in W])
SR=48000;x=np.frombuffer(subprocess.run('ffmpeg -v error -i orig.mp3 -af highpass=f=70 -ac 1 -ar 48000 -f f32le -',shell=True,capture_output=True).stdout,np.float32).copy()
def vale(a,b):
    i=int(a*SR);m=int(.04*SR);c=np.cumsum(np.r_[0,x[i:int(b*SR)+m]**2]);r=c[m:]-c[:-m];return (i+int(np.argmin(r))+m//2)/SR
# pausas extras depois das linhas: queda, total, virada
PZ={0:-0,2:.3,4:.2,5:.45,7:.05,8:.1};out=[np.zeros(int(.12*SR))];base=0.12;L=[];P=[];k=0;cur=0.;t=.12
for li,s in enumerate(TX):
    ws=s.split();seg=W[k:k+len(ws)];fim=len(x)/SR if li==10 else vale(seg[-1][1]-.15,max(W[k+len(ws)][0]+.1,seg[-1][1]+.06))
    y=x[int(cur*SR):int(fim*SR)].copy();f=int(.008*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);d=t-cur
    for w,q in zip(ws,seg):P.append(dict(i=round(q[0]+d,3),f=round(q[1]+d,3),t=w.replace('*','').replace('_',' '),k='*' in w,l=li))
    a=seg[0][0];b=seg[-1][1]+.08;e=np.array([np.sqrt(np.mean(x[int((a+j/30)*SR):int((a+(j+1.4)/30)*SR)]**2)+1e-12) for j in range(int((b-a)*30))]);e=np.clip(e/np.percentile(e,92),0,1)**.8
    L.append(dict(i=round(a+d,3),d=round(b-a,3),e=[round(float(v),2) for v in e]));out.append(y);t+=len(y)/SR;cur=fim;k+=len(ws);pz=PZ.get(li,0)
    out.append(np.zeros(int(pz*SR)));t+=pz
out.append(np.zeros(int(1.1*SR)));v=np.concatenate(out);np.save('voz.npy',v.astype(np.float32));json.dump(dict(l=L,w=P,dur=round(len(v)/SR,2)),open('falas.json','w'),ensure_ascii=False)
