# Reel POV "Avengers: Doomsday" v2 — escritório à noite, câmera na mão.
# Janelas de vidro presas na sala (homografia), nome e ícones presos na pulseira, PDF preso nos dedos.
import sys, os, json, math
sys.path.insert(0, '/tmp/claude-0/s/054413961467/scratchpad/janela/vidro')
import cv2, numpy as np
from vidro import carrega, janela

S = '/tmp/claude-0/s/054413961467/scratchpad/'
D = S + 'noite/'; PNG = S + 'janela/vidro/png/'
P = {n: carrega(PNG + n + '.png') for n in ['vazio', 'principal', 'multa', 'checklist', 'contagem', 'data', 'lado', 'arquivo',
                                           'perfil', 'sigilo', 'b_pdf', 'b_word', 'b_sigilo', 'b_regras', 'b_rel', 'b_lgpd']}
NOME = cv2.imread(PNG + 'nome.png', -1).astype(np.float32)
TELA = cv2.imread(PNG + 'tela.png').astype(np.float32)
def txt(n):
    im = cv2.imread(PNG + 't_' + n + '.png', -1).astype(np.float32); return im[..., :3], im[..., 3:] / 255.
T = {n: txt(n) for n in ['pov', 'cta']}
BOT = ['b_pdf', 'b_word', 'b_sigilo', 'b_regras', 'b_rel', 'b_lgpd']
VEU = -.26

# ---------- trechos ----------
SEGS = [(1, 0, 64), (2, 0, 73), (3, 0, 101), (4, 30, 246), (6, 0, 101)]
ORDEM = [(n, i) for n, a, b in SEGS for i in range(a, b)]
N = len(ORDEM)
def inicio(n): return next(k for k, (m, i) in enumerate(ORDEM) if m == n)
Hs = {n: np.load(D + 'H%d.npy' % n) for n in [1, 2, 3, 4, 6]}
tela = json.load(open(D + 'tela.json'))
band = {int(k): v for k, v in json.load(open(D + 'band.json')).items()}

# mundo = quadro de referência do trecho 1. W[n]: mundo -> referência do trecho n
exec(open(S + 'noite_track.py').read().split('for n in sys.argv')[0])
def ref(n): return cv2.imread(D + 'q%d/%04d.jpg' % (n, len(Hs[n]) // 2))
R1 = feats(ref(1)); W = {1: np.eye(3)}
for n in [2, 4, 6]:
    W[n], _ = casa(R1, feats(ref(n)))
def M(n, i): return Hs[n][i] @ W[n]

# ---------- grade de cor: mais quente e claro (a gravação é de noite, luz fria) ----------
LUT = np.clip(255 * (np.arange(256) / 255.) ** .82, 0, 255).astype(np.float32)
def grade(x):
    x = LUT[np.clip(x, 0, 255).astype(np.uint8)] * np.array([.93, .97, 1.07], np.float32)
    g = x.mean(2, keepdims=True); return g + (x - g) * 1.08

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def suave(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t

# ---------- onde fica cada janela no mundo (coordenadas do trecho 1) ----------
def retang(cx, cy, larg, png):
    h, w = P[png][1].shape; A = larg * h / w
    return np.float32([[cx - larg / 2, cy - A / 2], [cx + larg / 2, cy - A / 2], [cx + larg / 2, cy + A / 2], [cx - larg / 2, cy + A / 2]])
JX, JY, JL = 540, 450, 620
MUNDO = {
    'vazio': retang(JX, JY, JL, 'vazio'), 'principal': retang(JX, JY + 18, JL, 'principal'),
    'lado': retang(JX - JL / 2 - 34, JY, 40, 'lado'),
    'data': retang(930, 250, 190, 'data'),
    'multa': retang(905, 590, 420, 'multa'), 'checklist': retang(165, 520, 360, 'checklist'),
    'contagem': retang(930, 250, 190, 'contagem'),
}
for k, n in enumerate(BOT): MUNDO[n] = retang(JX - 2.5 * 100 + k * 100, 760 + abs(k - 2.5) * 8, 86, n)
# o cartão do sigilo nasce onde o dedo aponta (trecho 2) e fica preso no armário
MUNDO['sigilo'] = retang(250, 150, 420, 'sigilo')
SIG2 = retang(620, 560, 440, 'sigilo')   # no trecho 2 fica em coordenadas do próprio trecho (onde o dedo aponta)
TOQUE2 = 24  # quadro do trecho 2 em que o dedo "toca"
DEDO2 = np.float32([430, 740])

def proj(n, i, pts, esc=1.0, centro=None, dx=0, dy=0):
    q = pts.copy()
    if esc != 1:
        c = q.mean(0) if centro is None else centro; q = c + (q - c) * esc
    q = q + [dx, dy]
    return cv2.perspectiveTransform(q.reshape(-1, 1, 2), M(n, i)).reshape(-1, 2)

def vidro(fr, desf, png, cantos, op=1, brilho=VEU, sombra=.18, limiar=.01):
    if op <= .01: return fr
    return janela(fr, P[png], cantos.tolist(), op=op, desf=desf, sombra=sombra, brilho=brilho, limiar=limiar)

def cola(fr, img, cantos, a=None, op=1.0):
    h, w = img.shape[:2]
    Mx = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(cantos))
    c = cv2.warpPerspective(img[..., :3], Mx, (1080, 1920), flags=cv2.INTER_LINEAR)
    al = np.ones((h, w), np.float32) if a is None else a
    m = cv2.warpPerspective(al, Mx, (1080, 1920), flags=cv2.INTER_LINEAR)[..., None] * op
    return fr * (1 - m) + c * m

def texto(fr, nome, cx, cy, op, esc=1.0):
    if op <= .01: return fr
    rgb, a = T[nome]; h, w = a.shape[:2]
    if esc != 1: rgb = cv2.resize(rgb, (int(w * esc), int(h * esc))); a = cv2.resize(a, (int(w * esc), int(h * esc)))[..., None]; h, w = a.shape[:2]
    x0, y0 = int(cx - w / 2), int(cy - h / 2); aa = a * op
    fr[y0:y0 + h, x0:x0 + w] = fr[y0:y0 + h, x0:x0 + w] * (1 - aa) + rgb * aa
    return fr

def pele(im):
    lab = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)
    m = np.clip((lab[..., 1] - 131) / 6, 0, 1) * np.clip((lab[..., 0] - 60) / 20, 0, 1)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    return cv2.GaussianBlur(m, (0, 0), 2)[..., None]

# pontas dos dedos marcadas à mão (trecho 4, coordenadas da imagem)
KF = {40: (600, 1080), 46: (560, 1060), 52: (560, 1060), 58: (560, 1060), 64: (640, 1120), 70: (640, 1300), 76: (600, 1320),
      82: (480, 1320), 88: (480, 1360), 94: (440, 1280), 100: (400, 1340), 106: (420, 1340), 112: (400, 1380), 118: (440, 1320),
      124: (420, 1320), 130: (420, 1320), 136: (440, 1320), 142: (440, 1300), 148: (440, 1300), 154: (440, 1280), 160: (420, 1280),
      166: (400, 1200), 172: (360, 980), 178: (400, 960), 184: (420, 840), 190: (420, 760), 196: (420, 800), 202: (430, 760)}
KK = sorted(KF)
def dedo4(i):
    if i <= KK[0]: return np.float32(KF[KK[0]])
    if i >= KK[-1]: return np.float32(KF[KK[-1]])
    a = max(k for k in KK if k <= i); b = min(k for k in KK if k > i); t = suave((i - a) / (b - a))
    return np.float32(KF[a]) * (1 - t) + np.float32(KF[b]) * t
PEGA4, SOLTA4 = 56, 200

def estado(n, i):
    """o que existe no mundo e com que força (0..1), por trecho"""
    g = inicio(n) + (i - dict((m, a) for m, a, b in SEGS)[n])  # quadro de saída
    e = {}
    if n == 1:
        e['vazio'] = suave((i - 4) / 14); e['lado'] = suave((i - 12) / 12); e['data'] = suave((i - 18) / 12)
        for k, b in enumerate(BOT): e[b] = suave((i - 22 - k * 3) / 10)
    elif n == 2:
        for k in ['vazio', 'lado', 'data'] + BOT: e[k] = 1
        e['sigilo'] = (i - TOQUE2) / 14
    elif n in (4, 6):
        for k in ['vazio', 'lado', 'data', 'sigilo'] + BOT: e[k] = 1
        if n == 4:
            r = (i - SOLTA4 - 6) / 10
            e['principal'] = suave(r); e['vazio'] = 1 - suave(r)
            e['multa'] = (i - SOLTA4 - 10) / 16; e['checklist'] = (i - SOLTA4 - 14) / 16
            e['contagem'] = suave((i - SOLTA4 - 18) / 10); e['data'] = 1 - e['contagem']
        else:
            e.update(principal=1, vazio=0, multa=1, checklist=1, contagem=1, data=0)
    return g, e

def quadro(f):
    n, i = ORDEM[f]
    bruto = cv2.imread(D + 'q%d/%04d.jpg' % (n, i)).astype(np.float32)
    bg = grade(bruto); fr = bg.copy()
    desf = cv2.GaussianBlur(bg, (0, 0), 11)
    g, e = estado(n, i)
    mao = pele(bg)
    # tela do notebook: o contrato no lugar do que estava aberto
    maotela = np.zeros((1920, 1080, 1), np.float32)
    if str(n) in tela:
        q = cv2.perspectiveTransform(np.float32(tela[str(n)]).reshape(-1, 1, 2), Hs[n][i]).reshape(-1, 2)
        q[3] = q[0] + (q[3] - q[0]) * .9; q[2] = q[1] + (q[2] - q[1]) * .9   # deixa a barra de baixo da tela de fora
        th, tw = TELA.shape[:2]; tex = TELA[:int(th * .9)]
        fr = cola(fr, tex * .96 + 6, q)
        # a mão na frente da tela: na tela clara, a mão é bem mais escura
        reg = np.zeros((1920, 1080), np.uint8); cv2.fillConvexPoly(reg, q.astype(np.int32), 1)
        Lc = cv2.cvtColor(np.clip(bruto, 0, 255).astype(np.uint8), cv2.COLOR_BGR2LAB)[..., 0]
        hm = ((Lc < 185) & (reg > 0)).astype(np.uint8)
        hm = cv2.morphologyEx(hm, cv2.MORPH_OPEN, np.ones((21, 21), np.uint8))
        nn, ll, st, _ = cv2.connectedComponentsWithStats(hm); keep = np.zeros_like(hm)
        for j in range(1, nn):
            if st[j, 4] > 2500: keep[ll == j] = 1
        maotela = cv2.GaussianBlur(cv2.dilate(keep, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 2)[..., None]
        fr = fr * (1 - maotela) + bg * maotela
    if n != 3:
        for k in ['data', 'contagem', 'lado', 'vazio', 'principal', 'sigilo', 'checklist', 'multa'] + BOT:
            v = e.get(k, 0)
            if v <= .01: continue
            pts = MUNDO[k]
            if k in ('multa', 'checklist'):        # saem de dentro da janela principal
                t = ease(v); c0 = np.float32([JX, JY]); c1 = pts.mean(0)
                cc = c0 + (c1 - c0) * t; pts = pts - c1 + cc
                q = proj(n, i, pts, esc=lerp(.35, 1, t)); fr = vidro(fr, desf, k, q, op=suave(v * 1.5)); continue
            if k == 'sigilo' and n == 2:
                t = ease(v); de = cv2.perspectiveTransform(DEDO2.reshape(1, 1, 2), np.linalg.inv(Hs[2][TOQUE2])).reshape(2)
                pts = SIG2.copy(); c1 = pts.mean(0); pts = pts - c1 + (de + (c1 - de) * t)
                c = pts.mean(0); pts = c + (pts - c) * lerp(.15, 1, t)
                q = cv2.perspectiveTransform(pts.reshape(-1, 1, 2), Hs[2][i]).reshape(-1, 2)
                fr = vidro(fr, desf, k, q, op=suave(v * 1.5)); continue
            esc = lerp(.85, 1, ease(v)) if k not in ('principal', 'vazio') else lerp(.9, 1, ease(v))
            lim, br, so = (.5, VEU * .5, .1) if k.startswith('b_') else (.01, VEU, .18)
            fr = vidro(fr, desf, k, proj(n, i, pts, esc=esc), op=suave(v), brilho=br, sombra=so, limiar=lim)
        # a mão fica na frente (só acima da mesa: a madeira tem a cor da pele)
        linha = cv2.perspectiveTransform(np.float32([[[0, 820]], [[1080, 820]]]), M(n, i)).reshape(-1, 2)
        yy = np.arange(1920)[:, None]; xx = np.arange(1080)[None, :]
        ylin = linha[0, 1] + (linha[1, 1] - linha[0, 1]) * (xx - linha[0, 0]) / max(1, linha[1, 0] - linha[0, 0])
        acima = np.clip((ylin - yy) / 30 + .5, 0, 1)[..., None]
        mm = np.maximum(mao * acima, maotela)
        if n == 4 and 30 <= i < 80: mm = np.maximum(mm, mao * 0)  # na tela branca a máscara já é limpa
        fr = fr * (1 - mm) + bg * mm
    else:
        # pulso: "Clausa" dourado em cima da pulseira e os botões girando em volta
        bx, by = np.mean([band[j] for j in range(max(0, i - 2), min(100, i + 2) + 1)], 0)
        v = suave((i - 6) / 16)
        h, w = NOME.shape[:2]; L = 380 * lerp(.6, 1, ease((i - 6) / 16)); A = L * h / w
        cx, cy = bx + 10, by - 250 - 30 * (1 - ease((i - 6) / 16))
        q = np.float32([[cx - L / 2, cy - A / 2], [cx + L / 2, cy - A / 2], [cx + L / 2, cy + A / 2], [cx - L / 2, cy + A / 2]])
        fr = cola(fr, NOME[..., :3], q, NOME[..., 3] / 255., op=v)
        ang0 = i / 25 * 2 * math.pi / 3.2
        itens = []
        for k, b in enumerate(BOT):
            a = ang0 + k * 2 * math.pi / 6; z = math.sin(a)
            x = bx + 250 * math.cos(a); y = by + 30 + 80 * z
            itens.append((z, b, x, y))
        for z, b, x, y in sorted(itens):
            vb = suave((i - 14 - BOT.index(b) * 2) / 10)
            larg = 110 * (1 + .18 * z) * lerp(.4, 1, ease((i - 14 - BOT.index(b) * 2) / 10))
            h, w = P[b][1].shape; A = larg * h / w
            q = np.float32([[x - larg / 2, y - A / 2], [x + larg / 2, y - A / 2], [x + larg / 2, y + A / 2], [x - larg / 2, y + A / 2]])
            fr = vidro(fr, desf, b, q, op=vb * (.75 + .25 * (z + 1) / 2), brilho=VEU * .4, sombra=.08, limiar=.5)
    # o PDF entre os dedos
    if n == 4 and PEGA4 <= i < SOLTA4 + 12:
        h, w = P['arquivo'][1].shape; L = 300; A = L * h / w
        if i < SOLTA4:
            p = dedo4(i); t = ease((i - PEGA4) / 10)
            L2 = lerp(120, L, t); A2 = L2 * h / w; cx, cy = p[0] + lerp(0, L2 / 2 - 30, t), p[1] + lerp(0, 20, t)
            q = np.float32([[cx - L2 / 2, cy - A2 / 2], [cx + L2 / 2, cy - A2 / 2], [cx + L2 / 2, cy + A2 / 2], [cx - L2 / 2, cy + A2 / 2]])
            fr = vidro(fr, desf, 'arquivo', q, op=suave((i - PEGA4) / 5), sombra=.25)
        else:
            t = ease((i - SOLTA4) / 12); p = dedo4(SOLTA4 - 1)
            alvo = cv2.perspectiveTransform(np.float32([[[JX, JY]]]), M(n, i)).reshape(2)
            cx, cy = lerp(p[0] + L / 2 - 30, alvo[0], t), lerp(p[1] + 20, alvo[1], t); L2 = L * lerp(1, .3, t); A2 = L2 * h / w
            q = np.float32([[cx - L2 / 2, cy - A2 / 2], [cx + L2 / 2, cy - A2 / 2], [cx + L2 / 2, cy + A2 / 2], [cx - L2 / 2, cy + A2 / 2]])
            fr = vidro(fr, desf, 'arquivo', q, op=1 - t, sombra=.25 * (1 - t))
    # textos fixos na tela
    fr = texto(fr, 'pov', 540, 120, suave(f / 8), .9)
    pf = P['perfil']; h, w = pf[1].shape; L = 330; A = L * h / w
    fr = vidro(fr, desf, 'perfil', np.float32([[540 - L / 2, 1800 - A / 2], [540 + L / 2, 1800 - A / 2], [540 + L / 2, 1800 + A / 2], [540 - L / 2, 1800 + A / 2]]), op=suave((f - 10) / 12))
    c = suave((f - (N - 70)) / 12)
    fr = texto(fr, 'cta', 540, 1660, c, lerp(.94, 1, c))
    return np.clip(fr, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    os.makedirs(D + 'out', exist_ok=True)
    so = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else range(N)
    for f in so: cv2.imwrite(D + 'out/%04d.png' % f, quadro(f))
    print('N', N, [(n, inicio(n)) for n, a, b in SEGS])
