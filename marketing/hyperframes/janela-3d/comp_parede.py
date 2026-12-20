# Junta: gravação (tratada) + placas 3D (camada tirada de preto/branco) + mão por cima das placas.
# Uso: comp_parede.py pasta_graduada camB camW saida [quadros...]
import cv2, numpy as np, json, sys, os
gd, cb, cw, out = sys.argv[1:5]; lista = [int(x) for x in sys.argv[5:]]
edl = json.load(open('b2/edl.json')); os.makedirs(out, exist_ok=True)
def rgba(f):
    im = cv2.imread(f, cv2.IMREAD_UNCHANGED).astype(np.float32); return im[..., :3], im[..., 3:4] / 255.0
POV, POVa = rgba('txt_pov.png'); CTA, CTAa = rgba('txt_cta.png')
cl = lambda v: max(0.0, min(1.0, v))
ks = lista or range(len(edl))
for k in ks:
    s = edl[k]['src']
    fr = cv2.imread('%s/g%04d.jpg' % (gd, s)).astype(np.float32)
    B = cv2.imread('%s/f%04d.png' % (cb, k)).astype(np.float32); Wt = cv2.imread('%s/f%04d.png' % (cw, k)).astype(np.float32)
    a = np.clip(1 - (Wt - B).mean(axis=2, keepdims=True) / 255.0, 0, 1)
    col = np.where(a > 1e-3, B / np.maximum(a, 1e-3), 0)
    mh = cv2.imread('b2/mask/m%04d.png' % s, cv2.IMREAD_GRAYSCALE).astype(np.float32)[..., None] / 255.0
    o = fr * (1 - a) + col * a
    # luz das placas batendo na mão (brilho dourado-azulado espalhado)
    luz = cv2.GaussianBlur(B, (0, 0), 60) * 1.6
    mao = fr + luz * 0.55
    o = o * (1 - mh) + mao * mh
    t = k / 30
    ap = cl(t / .3) * (1 - cl((t - 12.0) / .3)); o = o * (1 - POVa * ap) + POV * POVa * ap
    ac = cl((t - 12.45) / .5)
    if ac > 0:
        sc = 1 + .045 * cl((t - 12.45) / 3.3); M = cv2.getRotationMatrix2D((540, 880), 0, sc)
        C2 = cv2.warpAffine(CTA, M, (1080, 1920)); A2 = cv2.warpAffine(CTAa, M, (1080, 1920))[..., None]
        o = o * (1 - A2 * ac) + C2 * A2 * ac
    cv2.imwrite('%s/f%04d.jpg' % (out, k), np.clip(o, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 96])
print('ok', len(list(ks)))
