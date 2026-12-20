# Cola a camada 3D (desenhada no espaço do quadro de referência) em cada quadro da gravação,
# seguindo a homografia do rastreio. Uso: junta.py trilha.json pasta_bruto pasta_camada inicio saida
import cv2, numpy as np, json, sys, glob, os
tr, br, cam, ini, out = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
os.makedirs(out, exist_ok=True); H = json.load(open(tr))['H']
cs = sorted(glob.glob(cam + '/f*.png'))
for k, c in enumerate(cs):
    i = ini + k
    fr = cv2.imread('%s/f%04d.jpg' % (br, i)).astype(np.float32)
    B = cv2.imread(c).astype(np.float32); Wt = cv2.imread(c.replace(cam, cam.replace('camB', 'camW'))).astype(np.float32)
    al = np.clip(1 - (Wt - B).mean(axis=2, keepdims=True) / 255.0, 0, 1)
    col = np.where(al > 1e-3, B / np.maximum(al, 1e-3), 0)
    lay = np.dstack([np.clip(col, 0, 255), al * 255])
    h = np.float64(H[i])
    w = cv2.warpPerspective(lay, h, (1080, 1920), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    a = w[..., 3:4] / 255.0
    # escurece um pouco a sala para as placas brilharem (como na referência)
    base = fr * 0.86
    o = base * (1 - a) + w[..., :3] * a
    cv2.imwrite('%s/f%04d.jpg' % (out, k), np.clip(o, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
print('ok', len(cs))
