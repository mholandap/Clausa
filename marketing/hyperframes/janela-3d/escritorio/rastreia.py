# Rastreia a câmera em cada trecho: homografia de cada quadro em relação ao quadro de referência do trecho.
# Ignora a pele (a mão se mexe sozinha). Salva H{n}.npy  (lista de 3x3: ref -> quadro)
import cv2, numpy as np, glob, sys
D = '/tmp/claude-0/s/054413961467/scratchpad/noite/'
orb = cv2.ORB_create(4000, fastThreshold=10)
bf = cv2.BFMatcher(cv2.NORM_HAMMING)

def pele(im):
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    c = (lab[..., 1] - 128) + (lab[..., 2] - 128)
    return c > 22

def feats(im):
    g = cv2.cvtColor(cv2.resize(im, (540, 960)), cv2.COLOR_BGR2GRAY)
    m = (~pele(cv2.resize(im, (540, 960)))).astype(np.uint8) * 255
    m = cv2.erode(m, np.ones((15, 15), np.uint8))
    k, d = orb.detectAndCompute(g, m)
    return k, d

def casa(a, b):
    ka, da = a; kb, db = b
    if da is None or db is None or len(ka) < 20 or len(kb) < 20: return None, 0
    ms = bf.knnMatch(da, db, k=2)
    bons = [m for m, n in (x for x in ms if len(x) == 2) if m.distance < .75 * n.distance]
    if len(bons) < 25: return None, len(bons)
    pa = np.float32([ka[m.queryIdx].pt for m in bons]) * 2; pb = np.float32([kb[m.trainIdx].pt for m in bons]) * 2
    H, inl = cv2.findHomography(pa, pb, cv2.RANSAC, 4.0)
    return H, int(inl.sum()) if inl is not None else 0

for n in sys.argv[1:]:
    fs = sorted(glob.glob(D + 'q%s/*.jpg' % n)); N = len(fs)
    F = [feats(cv2.imread(f)) for f in fs]
    r = N // 2
    H = [None] * N; H[r] = np.eye(3)
    for direc in (1, -1):
        i = r + direc
        while 0 <= i < N:
            Hd, ni = casa(F[r], F[i])              # direto com a referência
            Hc, nc = casa(F[i - direc], F[i])      # encadeado
            if Hd is not None and ni >= 60: H[i] = Hd
            elif Hc is not None: H[i] = Hc @ H[i - direc]
            else: H[i] = H[i - direc]
            i += direc
    # suaviza (média de 3) para tirar tremidas do RANSAC
    Hs = []
    for i in range(N):
        js = [j for j in (i - 1, i, i + 1) if 0 <= j < N]
        M = sum(H[j] / H[j][2, 2] for j in js) / len(js); Hs.append(M)
    np.save(D + 'H%s.npy' % n, np.array(Hs))
    print(n, N, 'ref', r)
