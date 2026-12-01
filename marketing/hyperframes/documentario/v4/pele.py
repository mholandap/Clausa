import cv2, numpy as np, sys
def limpa(img, forca=0.7):
    ycc = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
    cr, cb = ycc[...,1].astype(np.int16), ycc[...,2].astype(np.int16)
    m = ((cr > 133) & (cr < 175) & (cb > 80) & (cb < 128)).astype(np.float32)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9,9),np.uint8))
    m = cv2.GaussianBlur(m, (0,0), 22)[...,None] * forca
    # suaviza mantendo bordas (olhos, boca, contorno)
    s = cv2.bilateralFilter(img, 0, 22, 9)
    s = cv2.bilateralFilter(s, 0, 16, 5)
    # devolve um pouco de textura fina para não ficar "plástico"
    det = img.astype(np.float32) - cv2.GaussianBlur(img, (0,0), 1.2).astype(np.float32)
    out = s.astype(np.float32) + det * 0.35
    out = img.astype(np.float32) * (1 - m) + out * m
    # leve brilho e uniformidade no tom da pele
    out = out + m * 3
    return np.clip(out, 0, 255).astype(np.uint8)
if sys.argv[1] == "teste":
    a = cv2.imread(sys.argv[2]); b = limpa(a)
    cv2.imwrite(sys.argv[3], np.hstack([a, b]))
else:
    W, H = 1080, 1920; n = W*H*3
    while True:
        buf = sys.stdin.buffer.read(n)
        if len(buf) < n: break
        f = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        sys.stdout.buffer.write(limpa(f).tobytes())
