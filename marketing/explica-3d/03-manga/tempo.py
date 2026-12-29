import json,re
FIM=47.7;W=[list(x) for x in json.load(open('v1.json'))]
i=next(k for k,x in enumerate(W) if x[2]=='saco');W[i:i+3]=[[W[i][0],W[i+2][1],'sacudidinha.']]
for x in W:
    if x[2]=='para':x[2]='pro'
    if x[2]=='está' and x[0]>9:x[2]='tá'
i=next(k for k,x in enumerate(W) if x[2]=='pro');W[i][1]=W[i+1][1];del W[i+1]
K='manga quintal comer furto? calma galho mão sua não ideia sacudidinha nem caída derrubar cair venta 30 mangas balde volta todas suas sozinha código civil vazio suco aluguel dono avisar? segue próximo'.split()
R=[];i=0
while i<len(W):
    a,b,w=W[i];fim=re.search(r'[.,!?]$',w)
    if len(w)<=2 and not fim and i+1<len(W) and W[i+1][0]-b<.3:
        n=W[i+1];W[i+1]=[a,n[1],w+' '+n[2]];i+=1;continue
    t=re.sub(r'[.,!]+$','',w).lower();R.append([a,b,t,t.split()[-1] in K]);i+=1
for i,x in enumerate(R):
    n=R[i+1][0] if i+1<len(R) else FIM
    x[1]=round(min(n,x[1]+.45),2)
R=[x if x[2]!='aluguel' or x[0]<44 else [x[0],x[1],'"aluguel"',True] for x in R]
if __name__=='__main__':
    print(' | '.join(('*' if l[3] else '')+l[2] for l in R));open('tempo.js','w').write('window.FIM=%f;window.LEG=%s;'%(FIM,json.dumps(R,ensure_ascii=False)))
