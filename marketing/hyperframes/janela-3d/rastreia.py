# Rastreia o movimento da câmera (homografia quadro a quadro, plano da parede/janela)
# e grava homografias do quadro de referência para cada quadro: H[t] leva pontos do REF para o quadro t.
import cv2, numpy as np, json, sys, glob
pasta = sys.argv[1]; REF = int(sys.argv[2]); saida = sys.argv[3]
fs = sorted(glob.glob(pasta + '/f*.jpg')); N = len(fs)
def cinza(i):
    im = cv2.imread(fs[i], cv2.IMREAD_GRAYSCALE); return cv2.resize(im, (540, 960))
orb = cv2.ORB_create(3000)
def par(a, b):
    """homografia de a->b (escala 540x960), usando ORB + RANSAC; cai para LK se faltar ponto"""
    ka, da = orb.detectAndCompute(a, None); kb, db = orb.detectAndCompute(b, None)
    if da is None or db is None or len(ka) < 30 or len(kb) < 30: return None, 0
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(da, db)
    if len(m) < 30: return None, 0
    pa = np.float32([ka[x.queryIdx].pt for x in m]); pb = np.float32([kb[x.trainIdx].pt for x in m])
    H, ok = cv2.findHomography(pa, pb, cv2.RANSAC, 3.0)
    return H, int(ok.sum()) if ok is not None else 0
I = [cinza(i) for i in range(N)]
H = [None] * N; H[REF] = np.eye(3); q = [0] * N
for i in range(REF + 1, N):
    h, n = par(I[i - 1], I[i]); q[i] = n
    H[i] = (h if h is not None else np.eye(3)) @ H[i - 1]
for i in range(REF - 1, -1, -1):
    h, n = par(I[i + 1], I[i]); q[i] = n
    H[i] = (h if h is not None else np.eye(3)) @ H[i + 1]
S = np.diag([2, 2, 1.0]); Si = np.diag([.5, .5, 1.0])  # volta para 1080x1920
out = [(S @ h @ Si / (S @ h @ Si)[2, 2]).tolist() for h in H]
json.dump({'ref': REF, 'H': out, 'inliers': q}, open(saida, 'w'))
print('quadros', N, 'piores', sorted(range(N), key=lambda i: q[i])[:12], [q[i] for i in sorted(range(N), key=lambda i: q[i])[:12]])
