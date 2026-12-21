# Reel "30 dias" no estilo da ref 1: fala cortada sem pausas (velocidade 1, sem quadro repetido)
import json,subprocess,sys
B=sys.argv[1]  # pasta dos brutos
# (bruto, inicio, fim, palavras exibidas: (texto, indice whisper ou None p/ seguir o anterior))
CH=[('091639',0.30,3.82),('091639',4.24,7.08),('091650',0.18,1.66),('091650',1.88,3.28),
    ('091713',0.71,1.92),('091713',2.15,4.30),('091713',4.68,6.62),('091816',0.30,1.25),
    ('091816',1.36,3.95),('091830',0.15,2.70),('091830',2.70,4.72),('091856',0.18,4.42),
    ('091856',4.56,5.95),('091911',0.30,2.92),('091911',3.12,5.45)]
# texto exibido por palavra do Whisper (mesma ordem); '' esconde, '+' junta com a anterior
TX={'091639':"Para|você|ler|as|políticas|de|privacidade|que|você|aceita,|você|precisaria|de|cerca|de|30|dias|por|ano.",
    '091650':"Só|que|ninguém|lê||isso.|Nem|eu|li,|pra|falar|a|verdade.",
    '091713':"|Contrato||de|verdade:|aluguel,|emprego,|fornecedor,|você|não|pode|assinar|no|escuro.",
    '091816':"Só|que|aí,|uma|cláusula|escondida|custa|muito|caro.",
    '091830':"Eu|passei|noites|construindo|um|aplicativo|para|poder|solucionar|esse|problema.",
    '091856':"Ele|lê|o contrato,||aponta|o que|merece|atenção|e|te|mostra|o|risco.|Ele|se|chama|Clausa.",
    '091911':"Lê|o seu|contrato|antes|de|você|assinar,|até|porque|um|mês|ninguém|tem."}
TX['091713']="||Contrato|de|verdade:|aluguel,|emprego,|fornecedor,|você|não|pode|assinar|no|escuro."
G="null"
off=0;out=[];ins=[];fc=[]
for i,(nm,a,b) in enumerate(CH):
    w=json.load(open(f'{B}/{nm}.mp4.palavras.json'));tx=TX[nm].split('|')
    assert len(tx)==len(w),(nm,len(tx),len(w))
    ws=[]
    for k,x in enumerate(w):
        if x['t0']>=a-0.06 and x['t0']<b-0.05 and tx[k]:
            ws.append({'w':tx[k],'t0':round(off+max(x['t0'],a)-a,3),'t1':round(off+min(x['t1'],b)-a,3)})
    out.append({'nm':nm,'a':a,'b':b,'off':round(off,3),'dur':round(b-a,3),'w':ws})
    ins+=['-ss',str(a),'-t',str(b-a),'-i',f'{B}/{nm}.mp4']
    d=b-a
    fc.append(f"[{i}:v]scale=1080:2400,crop=1080:1920:0:200,fps=30,setpts=PTS-STARTPTS,{G},setsar=1,trim=0:{d}[v{i}];[{i}:a]asetpts=PTS-STARTPTS,highpass=f=80,afade=t=in:d=0.012,afade=t=out:st={d-0.015}:d=0.015,atrim=0:{d}[a{i}]")
    off+=d
n=len(CH)
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[tv][ta]')
json.dump({'chunks':out,'dur':round(off,3)},open('plano.json','w'),ensure_ascii=False,indent=1)
subprocess.run(['ffmpeg','-loglevel','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[tv]','-map','[ta]','-c:v','libx264','-crf','12','-preset','medium','-pix_fmt','yuv420p','-c:a','pcm_s16le','talk.mkv'],check=True)
print('dur',off)
