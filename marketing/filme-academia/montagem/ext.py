import json,subprocess as sp,sys
from concurrent.futures import ThreadPoolExecutor as P
S=json.load(open('segs.json'));T="zscale=w=1080:h=1920:t=linear:npl=203:f=lanczos,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=0.4:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
def f(k):
    n,a,b=S[k];sp.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a),'-t',str(round(b-a,3)),'-i',f'IMG_{n}.MOV','-an','-vf',T+',fps=60','-c:v','libx264','-preset','veryfast','-crf','10',f'seg/{k:02d}.mp4'],check=True);return k
with P(3) as p:print(list(p.map(f,[int(x) for x in sys.argv[1:]] or range(len(S)))))
