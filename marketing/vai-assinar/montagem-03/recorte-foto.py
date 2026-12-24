import numpy as np,cv2,onnxruntime as ort
im=cv2.imread('com/v9347087083.jpg');im=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);im=np.clip(im+.5*(im.astype('f4')-cv2.GaussianBlur(im.astype('f4'),(0,0),2)),0,255).astype('u1')
o=ort.SessionOptions();o.intra_op_num_threads=4;s=ort.InferenceSession('../rvm.onnx',o,providers=['CPUExecutionProvider']);x=(im[...,::-1].astype('f4')/255).transpose(2,0,1)[None];r=[np.zeros((1,1,1,1),'f4')]*4
for _ in range(5):f,a,*r=s.run(None,dict(src=x,r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=np.array([.25],'f4')))
a=np.clip((a[0,0]-.06)/.88,0,1);f=f[0].transpose(1,2,0)[...,::-1]
cv2.imwrite('com/corte.png',(np.dstack([np.clip(f,0,1),a])*255).astype('u1'))
