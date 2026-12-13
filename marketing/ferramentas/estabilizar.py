# Estabiliza vídeo de celular pelo fundo (LK + RANSAC), suaviza o caminho e sai em 1080x1920.
# Uso: python3 -I estabilizar.py entrada.mov saida.mov SIGMA [x0,y0,x1,y1]
#   SIGMA 0 = trava (tripé); 30-60 = acompanha de leve. Retângulo opcional (frações) = onde procurar pontos parados.
# Sai sem áudio: junte depois com ffmpeg -i saida.mov -i entrada.mov -map 0:v -map 1:a -c copy final.mov
import cv2, numpy as np, sys, subprocess
src, out, sigma = sys.argv[1], sys.argv[2], float(sys.argv[3])
mask_rect = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None  # x0,y0,x1,y1 frações onde PROCURAR pontos
cap = cv2.VideoCapture(src); F = []
while True:
    ok, f = cap.read()
    if not ok: break
    F.append(f)
h, w = F[0].shape[:2]; s = 0.5
def g(f): return cv2.cvtColor(cv2.resize(f, None, fx=s, fy=s), cv2.COLOR_BGR2GRAY)
m = None
if mask_rect:
    m = np.zeros((int(h*s), int(w*s)), np.uint8); x0,y0,x1,y1 = mask_rect
    m[int(y0*h*s):int(y1*h*s), int(x0*w*s):int(x1*w*s)] = 255
T = [np.zeros(3)]; pg = g(F[0])
for f in F[1:]:
    cg = g(f)
    p0 = cv2.goodFeaturesToTrack(pg, 400, 0.01, 12, mask=m)
    dx = dy = da = 0
    if p0 is not None and len(p0) > 8:
        p1, st, _ = cv2.calcOpticalFlowPyrLK(pg, cg, p0, None, winSize=(21,21), maxLevel=3)
        a, b = p0[st==1], p1[st==1]
        if len(a) > 8:
            M, inl = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=1.5, maxIters=3000, confidence=0.995)
            if M is not None:
                dx, dy, da = M[0,2]/s, M[1,2]/s, np.arctan2(M[1,0], M[0,0])
    T.append(np.array([dx, dy, da])); pg = cg
P = np.cumsum(np.array(T), axis=0)
if sigma <= 0: S = np.tile(P.mean(0), (len(P),1))
else:
    k = int(sigma*3); x = np.arange(-k, k+1); kern = np.exp(-x**2/(2*sigma**2)); kern /= kern.sum()
    S = np.stack([np.convolve(np.pad(P[:,i], k, mode='reflect'), kern, 'valid') for i in range(3)], 1)
C = S - P
# zoom mínimo que cobre todas as correções
need = 1.0
for dx, dy, da in C:
    need = max(need, 1 + 2*abs(dx)/w + abs(np.sin(da))*h/w*1.0 + 0.002, 1 + 2*abs(dy)/h + abs(np.sin(da))*w/h + 0.002)
need = min(need, 1.25)
print(f"zoom {need:.3f}", file=sys.stderr)
p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30','-i','-',
    '-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,unsharp=5:5:0.4,setsar=1','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',out], stdin=subprocess.PIPE)
for f, (dx, dy, da) in zip(F, C):
    R = cv2.getRotationMatrix2D((w/2, h/2), np.degrees(da), need)
    R[0,2] += dx*need; R[1,2] += dy*need
    p.stdin.write(cv2.warpAffine(f, R, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).tobytes())
p.stdin.close(); p.wait()
