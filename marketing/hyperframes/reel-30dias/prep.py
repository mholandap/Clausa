import json,subprocess
B='../brutos30/'
V=0.95
SEG=[('091639',0.25,7.25),('091650',0.10,3.50),('091713',0.12,6.90),('091816',0.22,4.15),('091830',0.06,4.90),('091856',0.10,6.35),('091911',0.22,5.75)]
G="curves=r='0/0.02 0.5/0.44 1/0.88':g='0/0.03 0.5/0.45 1/0.88':b='0/0.07 0.5/0.48 1/0.86',eq=saturation=0.82:contrast=1.08"
off=0;segs=[]
for nm,a,b in SEG:
    w=json.load(open(B+nm+'.mp4.palavras.json'))
    segs.append({'nm':nm,'a':a,'b':b,'off':round(off,4),'w':[x for x in w if x['t0']>=a-0.05 and x['t1']<=b+0.05]})
    off+=(b-a)/V
json.dump({'V':V,'segs':segs,'dur':off},open('segs.json','w'),ensure_ascii=False,indent=0)
def T(i,s):return segs[i]['off']+(s-segs[i]['a'])/V
# b-roll: (arquivo, inicio no bruto, janela de saida [t0,t1], velocidade)
BR=[('092147',0.2,T(1,0.90),T(1,2.05),1.0),
    ('092048',0.0,T(2,2.28),T(2,3.12),1.0),
    ('092234',2.0,T(2,3.12),T(2,3.56),1.0),
    ('092103',0.3,T(2,3.56),T(2,4.80),1.0),
    ('092131',0.9,T(2,4.80),T(2,6.90),0.8),
    ('092448',0.0,T(3,2.50),T(3,4.15),0.9),
    ('092609',0.5,T(4,0.06),T(4,2.00),1.0)]
json.dump(BR,open('broll.json','w'))
ins=[];fc=[]
for i,(nm,a,b) in enumerate(SEG):
    ins+=['-ss',str(a),'-t',str(b-a),'-i',B+nm+'.mp4']
    fc.append(f"[{i}:v]scale=1080:-2,crop=1080:1920:0:200,fps=30,setpts=(PTS-STARTPTS)/{V},{G},setsar=1[v{i}];[{i}:a]asetpts=PTS-STARTPTS,highpass=f=80,atempo={V}[a{i}]")
n=len(SEG)
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[tv][ta]')
k=n;last='tv'
for j,(nm,s,t0,t1,vel) in enumerate(BR):
    d=t1-t0
    ins+=['-ss',str(s),'-i',B+nm+'.mp4']
    fc.append(f"[{k}:v]scale=1080:-2,crop=1080:1920,fps=30,setpts=(PTS-STARTPTS)/{vel},trim=0:{d+0.1},setpts=PTS-STARTPTS+{t0}/TB,{G},eq=brightness=-0.05,setsar=1[b{j}];[{last}][b{j}]overlay=enable='between(t,{t0},{t1-0.001})':eof_action=pass[o{j}]")
    last=f'o{j}';k+=1
fc.append(f'[{last}]null[vout]')
cmd=['ffmpeg','-loglevel','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[vout]','-map','[ta]','-c:v','libx264','-crf','10','-preset','medium','-pix_fmt','yuv420p','-c:a','pcm_s16le','A.mkv']
subprocess.run(cmd,check=True)
# fala sem b-roll (para a máscara)
cmd2=['ffmpeg','-loglevel','error','-y']+ins[:6*n]+['-filter_complex',';'.join(fc[:n+1]),'-map','[tv]','-map','[ta]','-c:a','pcm_s16le','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','talk.mkv']
subprocess.run(cmd2,check=True)
print('dur',off)
