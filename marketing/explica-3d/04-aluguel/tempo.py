import json,re
FIM=58.4;W=[list(x) for x in json.load(open('v1.json'))]
def troca(w,n,k=99):
    for x in W:
        if x[2].strip('.,!?')==w:x[2]=x[2].replace(w,n)
troca('calção','caução');troca('para','pra');troca('constituição','Constituição')
i=next(k for k,x in enumerate(W) if x[2]=='dipijama');W[i][2]='de pijama'
i=next(k for k,x in enumerate(W) if x[2]=='próximo.')
K='pediram bora aluguel dono avisar? domingo pijama chave porta ele olhadinha minha quiser não você emergência juiz ninguém constituição nunca entrar? calma vistoria deixar combinar dia hora vender comprador jeito marra crime reserva campainha devolve caução segue próximo'.split()
R=[];i=0
while i<len(W):
    a,b,w=W[i];fim=re.search(r'[.,!?]$',w)
    if len(w)<=2 and not fim and i+1<len(W) and W[i+1][0]-b<.5:
        n=W[i+1];W[i+1]=[a,n[1],w+' '+n[2]];i+=1;continue
    t=re.sub(r'[.,!]+$','',w).lower();R.append([a,b,t,t.split()[-1] in K]);i+=1
for i,x in enumerate(R):
    n=R[i+1][0] if i+1<len(R) else FIM
    x[1]=round(min(n,x[1]+.45),2)
    if x[2].endswith('caução') and x[0]>55:x[2]='"caução"'
    if x[2]=='ele' and not(12<x[0]<13):x[3]=False
if __name__=='__main__':
    print(' | '.join(('*' if l[3] else '')+l[2] for l in R));open('tempo.js','w').write('window.FIM=%f;window.LEG=%s;'%(FIM,json.dumps(R,ensure_ascii=False)))
