import numpy as np,json,subprocess
R=48000;x=np.frombuffer(subprocess.run('ffmpeg -v error -i v1.mp3 -ac 1 -ar 48000 -f f32le -'.split(),capture_output=True).stdout,'float32').copy()
a,b=int(49.0*R),int(49.5*R);h=480;e=[np.abs(x[i:i+h]).mean() for i in range(a,b,h)];i=int(np.argmin(np.convolve(e,np.ones(5),'same')))*h+a;p=i/R;D=.8
y=np.concatenate([x[:i],np.zeros(int(D*R),'float32'),x[i:]]);print('pausa em',p,'nível',min(e),len(y)/R)
W=json.load(open('v1.json'));json.dump([[round(s+(D if s>p-.05 else 0),2),round(f+(D if s>p-.05 else 0),2),w] for s,f,w in W],open('v1.json','w'),ensure_ascii=False)
subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 1 -i - -b:a 256k v1.mp3'.split(),input=y.tobytes())
