# recorte em 720p, quadro sim quadro não (a pessoa quase não se mexe); a composição interpola
import subprocess as sp,sys,numpy as np,onnxruntime as ort,time
o=ort.SessionOptions();o.intra_op_num_threads=4;s=ort.InferenceSession('../rvm.onnx',o,providers=['CPUExecutionProvider']);W,H=720,1280
for k in map(int,sys.argv[1:]):
    t0=time.time();r=sp.Popen(['ffmpeg','-nostdin','-v','error','-i',f'seg/{k:02d}.mp4','-vf','fps=30:round=down,scale=720:1280:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
    rec=[np.zeros((1,1,1,1),'f4')]*4;A=[];F=[]
    while True:
        b=r.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        x=np.frombuffer(b,'u1').reshape(H,W,3).transpose(2,0,1)[None].astype('f4')/255
        for _ in range(4 if not A else 1):f,a,*rec=s.run(None,{'src':x,'r1i':rec[0],'r2i':rec[1],'r3i':rec[2],'r4i':rec[3],'downsample_ratio':np.array([.35],'f4')})
        A.append((np.clip(a[0,0],0,1)*255).astype('u1'));F.append((np.clip(f[0].transpose(1,2,0),0,1)*255).astype('u1'))
    np.savez(f'seg/{k:02d}.npz',a=np.array(A),f=np.array(F));print(k,len(A),round(len(A)/(time.time()-t0),1),'q/s',flush=True)
