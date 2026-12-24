import numpy as np,sys,cv2
for n in sys.argv[1:]:
    a=np.load(f'seg/{n}.npz')['a'];a=a if a.dtype==np.uint8 else (np.clip(a,0,1 if a.max()<=1.5 else 255)*(255 if a.max()<=1.5 else 1)).astype('u1');np.save(f'seg/{n}.npy',a.squeeze());print(n,a.shape)
