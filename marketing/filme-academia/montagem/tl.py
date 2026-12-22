import json
S=json.load(open('segs.json'));D=[round((b-a)*60) for _,a,b in S];I=[sum(D[:k]) for k in range(len(D))]
CAUDA=54   # final em câmera lenta: o quarto se apaga e volta para janeiro
N=sum(D)+CAUDA
def q(seg,abs_):return I[seg]+round((abs_-S[seg][1])*60)   # segundo do bruto -> quadro da montagem
JAN,MAR,DEZ=0,I[2],I[3]
ESC=q(4,6.50);TRES=q(7,5.95);FID=q(8,7.60);MUL=q(9,10.76);REN=q(10,14.26);FIM=q(11,16.62)
# legendas: (entra, sai, linhas, destaque)
L=[(q(0,9.10),q(0,10.55),['Em janeiro'],1),(q(0,10.55),I[1],['você tá entrando','na academia'],1),(I[1],I[2],['prometendo tudo'],0),
(q(2,14.22),q(2,15.18),['Em março'],1),(q(2,15.18),q(2,16.28),['já parou de ir'],0),(q(2,16.28),I[3],['já acabou tudo'],1),
(q(3,1.66),q(3,2.98),['Aí chega dezembro'],0),(q(3,2.98),I[4],['e você ainda','tá pagando'],1),
(q(4,5.34),q(4,6.50),['Lá no contrato'],0),(q(4,6.50),I[5],['tava escrito'],1),(I[5],q(5,9.50),['só que você já','assinou tudo'],0),(q(5,9.50),I[6],['com o tênis','no pé'],1),
(I[6],q(6,11.96),['O problema foi que'],0),(q(6,11.96),I[7],['você não viu'],1),(I[7],q(7,5.62),['Antes de assinar','o contrato'],0),(q(7,5.62),I[8],['procura três','palavras'],1),
(FIM,N,['pode começar','tudo de novo'],1)]
