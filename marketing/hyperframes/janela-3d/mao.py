# Fundo limpo (mediana dos quadros vazios), máscara da mão por diferença e ponta dos dedos por quadro.
import cv2, numpy as np, json, glob, os
fs = sorted(glob.glob('f[0-9]*.jpg')); N = len(fs)
vaz = list(range(170, 215)) + list(range(345, 415))
plate = np.median(np.stack([cv2.imread(fs[i]).astype(np.float32) for i in vaz]), 0)
cv2.imwrite('plate.png', plate.astype(np.uint8))
os.makedirs('mask', exist_ok=True)
pg = cv2.GaussianBlur(cv2.cvtColor(plate.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32), (9, 9), 0)
info = []
for i in range(N):
    im = cv2.imread(fs[i]); g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32), (9, 9), 0)
    d = g - pg  # a mão é mais clara que a parede
    m = np.clip((d - 9) / 12, 0, 1)
    mb = (m > .5).astype(np.uint8); mb[:, 1030:] = 0
    n, lab, st, cen = cv2.connectedComponentsWithStats(mb)
    keep = np.zeros_like(mb)
    for k in range(1, n):
        if st[k, 4] > 4000 and st[k, 2] > 90: keep[lab == k] = 1
    m = m * cv2.dilate(keep, np.ones((25, 25), np.uint8))
    m = cv2.GaussianBlur(m, (7, 7), 0)
    cv2.imwrite('mask/m%04d.png' % i, (m * 255).astype(np.uint8))
    ys, xs = np.nonzero(keep)
    if len(xs) > 4000:
        # ponta: o ponto da mão mais longe da borda por onde o braço entra (esquerda/baixo)
        s = xs * 1.0 - ys * 0.35
        j = np.argsort(s)[-60:]
        info.append({'i': i, 'x': float(xs[j].mean()), 'y': float(ys[j].mean()), 'area': int(len(xs))})
    else:
        info.append({'i': i, 'x': None, 'y': None, 'area': int(len(xs))})
json.dump(info, open('mao.json', 'w'))
for k in range(0, N, 15):
    a = info[k]; print(round(k / 30, 2), a['area'], None if a['x'] is None else (int(a['x']), int(a['y'])))
