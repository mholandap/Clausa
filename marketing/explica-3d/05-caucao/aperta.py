import numpy as np,json,subprocess
R=48000;x=np.frombuffer(subprocess.run('ffmpeg -v error -i orig.mp3 -ac 1 -ar 48000 -f f32le -'.split(),capture_output=True).stdout,'float32').copy()
h=480;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);on=e>e.max()*.018
G=[];i=0
while i<len(on):
    if not on[i]:
        j=i
        while j<len(on) and not on[j]:j+=1
        G.append((i*h/R,j*h/R));i=j
    else:i+=1
M=.36;cut=[]
for a,b in G:
    if b-a>M:
        fim=b>=len(on)*h/R-.02
        cut.append((a+.2,b-(M-.2)) if a>0 else (0,max(0,b-.06)))
if cut and cut[-1][1]<cut[-1][0]:cut.pop()
out=[];p=0
for a,b in cut:
    s=x[int(p*R):int(a*R)].copy();n=240
    if len(s)>2*n:
        s[-n:]*=np.linspace(1,0,n)
        if p:s[:n]*=np.linspace(0,1,n)
    out.append(s);p=b
s=x[int(p*R):].copy();s[:240]*=np.linspace(0,1,240);out.append(s);y=np.concatenate(out)
mp=lambda t:round(t-sum(max(0,min(t,b)-a) for a,b in cut if t>a),2)
json.dump([[mp(a),mp(b),w] for a,b,w in json.load(open('orig.json'))],open('v1.json','w'),ensure_ascii=False)
subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 1 -i - -b:a 256k v1.mp3'.split(),input=y.astype('float32').tobytes())
print(len(x)/R,len(y)/R,[(round(a,2),round(b,2)) for a,b in cut]);print(' '.join(f'{a}:{w}' for a,b,w in json.load(open('v1.json'))))
