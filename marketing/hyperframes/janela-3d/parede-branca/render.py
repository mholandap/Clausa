# Reel "POV: você viu Avengers: Doomsday" — mão na parede branca, janelas de vidro do Clausa
import sys, os, json, math
sys.path.insert(0, '/tmp/claude-0/s/054413961467/scratchpad/janela/vidro')
import cv2, numpy as np
from vidro import carrega, janela, quad

D = '/tmp/claude-0/s/054413961467/scratchpad/dia/'
PNG = '/tmp/claude-0/s/054413961467/scratchpad/janela/vidro/png/'
P = {n: carrega(PNG + n + '.png') for n in ['vazio', 'arquivo', 'principal', 'multa', 'checklist', 'lado', 'perfil',
                                           'b_pdf', 'b_word', 'b_sigilo', 'b_regras', 'b_rel', 'b_lgpd', 'contagem']}
def txt(n):
    im = cv2.imread(PNG + 't_' + n + '.png', -1).astype(np.float32); return im[..., :3], im[..., 3:] / 255.
T = {n: txt(n) for n in ['pov', 'cta']}
tips = json.load(open(D + 'tips.json'))
plate = cv2.imread(D + 'plate.png').astype(np.float32)
VEU = -.22
LUT = np.clip(255 * (np.arange(256) / 255.) ** .88, 0, 255).astype(np.float32)
def grade(x):
    x = LUT[np.clip(x, 0, 255).astype(np.uint8)]
    return x * np.array([.97, 1.0, 1.035], np.float32)  # BGR: um pouco mais quente e claro
PLG = None

SRC = list(range(0, 104)) + list(range(134, 322))
CAUDA = 62
N = len(SRC) + CAUDA
def o(s): return SRC.index(s)  # quadro de saída de um quadro original

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def suave(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t

# ponta do dedo suavizada (média de 5 quadros)
def ponta(s, k='ur'):
    pts = [tips[str(j)][k] for j in range(s - 2, s + 3) if 0 <= j < 322 and tips[str(j)]]
    return np.mean(pts, 0) if pts else None

SNAP = o(48); ABRE = o(86); DEDOS = o(212); PEGA = o(240); SOLTA = o(303)
TIP_SNAP = ponta(48); TIP_ABRE = ponta(90)
# janela principal
JX, JY, JL = 540, 630, 660
BOT = ['b_pdf', 'b_word', 'b_sigilo', 'b_regras', 'b_rel', 'b_lgpd']

def flutua(f, fase, a=3.0):
    return a * math.sin(f / 25 * 2 * math.pi / 4.2 + fase), a * .7 * math.cos(f / 25 * 2 * math.pi / 5.1 + fase)

def nasce(f, f0, dur, de, para, esc0=.2):
    """posição/escala/opacidade de algo que sai de 'de' e assenta em 'para'"""
    t = (f - f0) / dur
    if t <= 0: return None
    e = ease(t)
    return lerp(de[0], para[0], e), lerp(de[1], para[1], e), lerp(esc0, 1, e), suave(t * 1.6)

def desenha(fr, desf, f, nome, cx, cy, larg, esc=1, op=1, ry=0, sombra=.2, limiar=.01, brilho=VEU):
    if op <= .01 or esc <= .01: return fr
    dx, dy = flutua(f, hash(nome) % 7)
    return janela(fr, P[nome], quad(cx + dx, cy + dy, larg, P[nome], ry=ry, esc=esc), op=op, desf=desf, sombra=sombra, brilho=brilho, limiar=limiar)

def texto(fr, nome, cx, cy, op, esc=1.0):
    if op <= .01: return fr
    rgb, a = T[nome]; h, w = a.shape[:2]
    if esc != 1: rgb = cv2.resize(rgb, (int(w * esc), int(h * esc))); a = cv2.resize(a, (int(w * esc), int(h * esc)))[..., None]; h, w = a.shape[:2]
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    r = fr[y0:y0 + h, x0:x0 + w]; aa = a * op
    fr[y0:y0 + h, x0:x0 + w] = r * (1 - aa) + rgb * aa
    return fr

def quadro(f):
    if f < len(SRC):
        s = SRC[f]; bg = cv2.imread(D + 'q/%04d.jpg' % (s + 1)).astype(np.float32)
        m = cv2.imread(D + 'm/%04d.png' % s, 0).astype(np.float32)
        m = cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5), np.uint8)), (0, 0), 1.2)[..., None] / 255.
    else:
        s = 321; bg = cv2.imread(D + 'q/0322.jpg').astype(np.float32)
        m = cv2.imread(D + 'm/0321.png', 0).astype(np.float32)[..., None] / 255.
        k = suave((f - len(SRC)) / 8)           # a mão se desfaz no começo da cauda
        bg = bg * (1 - k) + plate * k; m = m * (1 - k)
    bg = grade(bg); fr = bg.copy()
    desf = cv2.GaussianBlur(PLG, (0, 0), 11)   # o vidro desfoca a parede (sem a mão)

    # 1) estalo: a janela do Clausa sai da ponta dos dedos
    pr = nasce(f, SNAP, 16, TIP_SNAP, (JX, JY), .12)
    troca = suave((f - SOLTA - 4) / 8)           # vazio -> resultado quando o PDF cai
    pulso = 1 + .035 * math.sin(min(1, max(0, (f - SOLTA - 4) / 10)) * math.pi)
    if pr:
        x, y, e, op = pr
        if troca < 1: fr = desenha(fr, desf, f, 'vazio', x, y, JL, e * pulso, op * (1 - troca))
        if troca > 0: fr = desenha(fr, desf, f, 'principal', x, y, JL, e * pulso, op * troca)
    lp = nasce(f, SNAP + 7, 14, (JX - 200, JY), (JX - JL / 2 - 46, JY), .4)
    if lp: fr = desenha(fr, desf, f, 'lado', lp[0], lp[1], 54, lp[2], lp[3], ry=.2)

    # 2) a mão abre: os botões se espalham a partir dela
    for i, n in enumerate(BOT):
        alvo = (205 + i * 134, 1110 + abs(i - 2.5) * 14)
        b = nasce(f, ABRE + i * 2, 14, TIP_ABRE, alvo, .1)
        if b: fr = desenha(fr, desf, f, n, b[0], b[1], 112, b[2], b[3], sombra=.10, limiar=.5, brilho=VEU * .5)

    # 3) os dedos abrem de novo: aparece quem fez
    pf = nasce(f, DEDOS, 14, (540, 1880), (540, 1840), .85)
    if pf: fr = desenha(fr, desf, f, 'perfil', pf[0], pf[1], 330, pf[2], pf[3])

    # 5) resultado: o alerta da multa, o checklist e a contagem saem da janela
    for k, (n, alvo, larg, ry, atraso) in enumerate([('multa', (800, 1400), 410, -.22, 6), ('checklist', (255, 1420), 370, .22, 10),
                                                    ('contagem', (960, 470), 160, -.28, 14)]):
        r = nasce(f, SOLTA + atraso, 16, (JX, JY + 40), alvo, .3)
        if r: fr = desenha(fr, desf, f, n, r[0], r[1], larg, r[2], r[3], ry=ry)

    # a mão fica na frente de tudo
    fr = fr * (1 - m) + bg * m

    # 4) o PDF preso entre os dedos (na frente da mão)
    if PEGA <= f < SOLTA + 10:
        s = SRC[min(f, len(SRC) - 1)]
        if f < SOLTA:
            p = ponta(s)
            if p is not None:
                quadro.ult = p
                fr = janela(fr, P['arquivo'], quad(p[0] + 150, p[1] + 40, 330, P['arquivo']), desf=desf, brilho=VEU, sombra=.25)
        else:
            t = ease((f - SOLTA) / 10); p = quadro.ult if quadro.ult is not None else ponta(SRC[SOLTA - 1])
            x, y = lerp(p[0] + 150, JX, t), lerp(p[1] + 40, JY, t)
            fr = janela(fr, P['arquivo'], quad(x, y, 330, P['arquivo'], esc=lerp(1, .35, t)), op=1 - t, desf=desf, brilho=VEU, sombra=.25 * (1 - t))

    # textos
    fr = texto(fr, 'pov', 540, 170, suave(f / 8))
    c = suave((f - (N - 46)) / 10)
    fr = texto(fr, 'cta', 540, 1725, c, lerp(.94, 1, c))
    # cauda: um leve avanço de câmera para não parar
    if f >= len(SRC) - 20:
        z = 1 + .03 * suave((f - (len(SRC) - 20)) / (CAUDA + 20))
        M = cv2.getRotationMatrix2D((540, 960), 0, z); fr = cv2.warpAffine(fr, M, (1080, 1920), borderMode=cv2.BORDER_REFLECT)
    return np.clip(fr, 0, 255).astype(np.uint8)
quadro.ult = None
PLG = grade(plate)

if __name__ == '__main__':
    os.makedirs(D + 'out', exist_ok=True)
    so = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else range(N)
    # o PDF precisa da última ponta: percorre em ordem quando renderiza tudo
    for f in so:
        cv2.imwrite(D + 'out/%04d.png' % f, quadro(f))
    print('N', N, 'SNAP', SNAP, 'ABRE', ABRE, 'DEDOS', DEDOS, 'PEGA', PEGA, 'SOLTA', SOLTA)
