# Reel "o advogado não gostou" no estilo da ref 5: fala cortada (velocidade 1), pausas de respiro cortadas
import json,subprocess,sys,numpy as np
B=sys.argv[1]
CH=[('182121',1.80,3.45),('182121',4.08,5.82),('182121',5.82,7.10),
    ('182823',2.40,4.30),('182823',5.10,8.20),
    ('182344',1.95,3.50),('182344',3.55,4.25),('182344',4.62,5.40),('182344',5.82,7.30),('182344',7.40,8.85),
    ('182344',9.32,11.62),('182344',12.48,13.28),
    ('182438',1.72,4.12),('182438',4.24,5.82),
    ('182540',1.55,5.05),('182540',5.18,6.05),('182540',6.50,8.25),('182540',8.38,9.48)]
# texto exibido por palavra (medium); '' esconde
TX={'182121':"Irmão,|Um|advogado|testou|o|aplicativo||ele|simplesmente|não|gostou.|Disse|que|a|experiência|não|foi|boa.",
 '182823':"E|ele|me|disse,|cara,|a|seguinte|coisa:|nem|sempre,|no|contrato|de|serviço,|o|mais|importante|está|na|lei.",
 '182344':"No|casamento,|por|exemplo,|você|tem|bufê,|você|tem|a|música,|você|tem|um|horário|de|uso|do|salão,|você|tem|uma|série|de|outras|coisas.|E|se|algumas|dessas|coisas|estiverem|faltando|no|contrato?|||E|aí,|o que|acontece?",
 '182438':"No|meu|app,|cara,|eu|só|procurava|aquilo|que|estava|na|lei.|No|fundo,|ele|tinha|muita|razão.",
 '182540':"Além|disso,|agora|o|advogado|cria|suas|próprias|regras.|Se|você|é|advogado,|quer|me|dizer|o que|está|de errado,|o que|está|ruim,|o|meu|link|está|na|bio."}
TX['182344']=TX['182344'].replace('o que|acontece?','que|acontece?').replace('|E|aí,|que','|E|aí,|o|que')
TX['182540']=TX['182540'].replace('|o que|está|de errado,|o que|','|que|está|de|errado,|que|')
SR=16000
def env(nm):
    b=subprocess.run(['ffmpeg','-v','error','-i',f'{B}/{nm}.mp4','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(b,np.float32);h=SR//100
    return np.sqrt(np.convolve(x*x,np.ones(h*2)/(h*2),'same')[::h])  # rms a cada 10 ms
E={}
def snap(nm,t,lado):
    e=E.setdefault(nm,env(nm));i=int(round(t*100))
    lo,hi=(i-8,i+3) if lado=='a' else (i-3,i+8)
    lo=max(lo,0);hi=min(hi,len(e)-1);k=lo+int(np.argmin(e[lo:hi+1]));return k/100
off=0;out=[];ins=[];fc=[];fimant=(None,0)
for i,(nm,a,b) in enumerate(CH):
    a=snap(nm,a,'a');b=snap(nm,b,'b')
    if fimant[0]==nm and a<fimant[1]: a=fimant[1]
    fimant=(nm,b)
    w=json.load(open(f'{B}/{nm}.m.json'));tx=TX[nm].split('|')
    assert len(tx)==len(w),(nm,len(tx),len(w))
    ws=[]
    for k,x in enumerate(w):
        if x['t0']>=a-0.12 and x['t0']<b-0.06 and tx[k]:
            ws.append({'w':tx[k],'t0':round(off+max(x['t0'],a)-a,3),'t1':round(off+min(x['t1'],b)-a,3)})
    d=round(b-a,3)
    out.append({'nm':nm,'a':a,'b':b,'off':round(off,3),'dur':d,'w':ws})
    ins+=['-ss',str(a),'-t',str(d+0.1),'-i',f'{B}/{nm}.mp4']
    fc.append(f"[{i}:v]fps=30,setpts=PTS-STARTPTS,scale=1080:1920,setsar=1,trim=0:{d}[v{i}];[{i}:a]asetpts=PTS-STARTPTS,highpass=f=80,atrim=0:{d},afade=t=in:d=0.012,afade=t=out:st={d-0.015}:d=0.015[a{i}]")
    off+=d
n=len(CH)
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[tv][ta]')
json.dump({'chunks':out,'dur':round(off,3)},open('plano.json','w'),ensure_ascii=False,indent=1)
subprocess.run(['ffmpeg','-loglevel','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[tv]','-map','[ta]','-c:v','libx264','-crf','12','-preset','medium','-pix_fmt','yuv420p','-c:a','pcm_s16le','talk.mkv'],check=True)
print('dur',round(off,2))
for c in out: print(c['nm'],c['a'],c['b'],c['off'],' '.join(x['w'] for x in c['w']))
