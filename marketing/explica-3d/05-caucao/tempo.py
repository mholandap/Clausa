import json,re
FIM=56.9;W=[list(x) for x in json.load(open('v1.json'))]
def troca(w,n,k=99):
    for x in W:
        if x[2].strip('.,!?')==w:x[2]=x[2].replace(w,n)
troca('calção','caução');troca('está','tá')
for x in W:
    if x[2]=='10':x[2]='dez'
    if x[2]=='3':x[2]='três'
K='saiu aluguel chave dono sumiu caução ela? presente garantia dinheiro seu três meses ninguém poupança rendeu também descontar desbotada não normal calma porta? devendo aluguel? sim duas foto tudo vistoria escrito mostra vizinho barulho dez noite? segue próximo'.split()
R=[];i=0
while i<len(W):
    a,b,w=W[i];fim=re.search(r'[.,!?]$',w)
    if len(w)<=2 and not fim and i+1<len(W) and W[i+1][0]-b<.5:
        n=W[i+1];W[i+1]=[a,n[1],w+' '+n[2]];i+=1;continue
    t=re.sub(r'[.,!]+$','',w).lower();R.append([a,b,t,t.split()[-1] in K]);i+=1
for i,x in enumerate(R):
    n=R[i+1][0] if i+1<len(R) else FIM
    x[1]=round(min(n,x[1]+.45),2)
    if x[2]=='barulho' and x[0]>53:x[2]='"barulho"'
if __name__=='__main__':
    print(' | '.join(('*' if l[3] else '')+l[2] for l in R));open('tempo.js','w').write('window.FIM=%f;window.LEG=%s;'%(FIM,json.dumps(R,ensure_ascii=False)))
