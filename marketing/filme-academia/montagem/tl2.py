VEL=1.06;FPS=60
# (bruto, entra, sai, imagem, zoom)
P=[('0430',9.10,10.22,'jan',0),('0430',10.60,11.95,'jan',0),('0430',12.82,13.78,'eu',1.06),
('0430',14.18,14.80,'mar',0),('0430',15.12,16.10,'mar',0),('0430',16.28,16.95,'mar',0),
('0431',1.64,4.22,'dez',0),('0431',5.34,7.14,'papel',0),('0431',8.36,10.34,'eu',1.0),('0431',10.92,12.54,'eu',1.22),
('0432',3.64,4.62,'eu',1.0),('0432',5.66,6.72,'eu',1.22),
('0432',7.56,8.30,'fidelidade',0),('0432',8.38,10.22,'fidelidade',0),('0432',10.74,11.28,'multa',0),('0432',11.44,12.28,'multa',0),('0432',12.40,13.82,'multa',0),
('0432',14.22,15.04,'renovacao',0),('0432',15.20,16.66,'eu',1.12)]
D=[round((b-a)/VEL*FPS) for _,a,b,_,_ in P];I=[sum(D[:k]) for k in range(len(D))];FALA=sum(D);CAUDA=108;N=FALA+CAUDA
def q(k,t):return I[k]+round((t-P[k][1])/VEL*FPS)
PL=[]   # planos: imagem, início, fim
for k,p in enumerate(P):
    if PL and PL[-1][0]==p[3] and p[3]!='eu':PL[-1][2]=I[k]+D[k]
    else:PL.append([p[3],I[k],I[k]+D[k],k])
PL.append(['volta',FALA,N,None])
L=[(0,I[1],['Em janeiro']),(I[1],I[2],['você tá entrando','na academia']),(I[2],I[3],['prometendo tudo']),(I[4],I[5],['já parou de ir']),(I[5],I[6],['já acabou tudo']),
(q(6,2.98),I[7],['e você ainda','tá pagando']),(I[8],q(8,9.50),['só que você já','assinou tudo']),(q(8,9.50),I[9],['com o tênis','no pé']),(I[9],q(9,11.96),['O problema foi que']),(q(9,11.96),I[10],['você não viu']),
(I[10],I[11],['Antes de assinar']),(I[11],I[12],['procura três','palavras']),(I[18],FALA,['Se você','não avisar...']),(FALA+14,N,['pode começar','tudo de novo.'])]
