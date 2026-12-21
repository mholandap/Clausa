# Vidro fosco de verdade: desfoca a gravação atrás de cada janela, clareia de leve, põe sombra suave
# e coloca o conteúdo (PNG transparente) por cima, em perspectiva (4 cantos na tela).
import cv2, numpy as np

def carrega(f):
    im = cv2.imread(f, cv2.IMREAD_UNCHANGED).astype(np.float32)
    return im[..., :3], im[..., 3] / 255.0

def janela(fr, png, cantos, op=1.0, desf=None, sombra=.20, brilho=.04, limiar=.01, sigma=11):
    """fr: quadro float32 BGR (1080x1920); png: (rgb, alfa); cantos: 4 pontos (sup-esq, sup-dir, inf-dir, inf-esq)."""
    rgb, a = png; h, w = a.shape; H, W = fr.shape[:2]
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]]); M = cv2.getPerspectiveTransform(src, np.float32(cantos))
    corpo = (a > limiar).astype(np.float32)
    mc = cv2.warpPerspective(corpo, M, (W, H), flags=cv2.INTER_LINEAR)[..., None] * op
    ca = cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_LINEAR)[..., None] * op
    cr = cv2.warpPerspective(rgb, M, (W, H), flags=cv2.INTER_LINEAR)
    if mc.max() <= 0: return fr
    # sombra suave embaixo
    sm = cv2.GaussianBlur(mc, (0, 0), 28)[..., None] if cv2.GaussianBlur(mc, (0, 0), 28).ndim == 2 else cv2.GaussianBlur(mc, (0, 0), 28)
    sm = np.roll(sm, 18, axis=0)
    fr = fr * (1 - sombra * sm * (1 - mc))
    # vidro: desfoque forte do que está atrás + véu claro + um pouco mais de cor
    d = desf if desf is not None else cv2.GaussianBlur(fr, (0, 0), sigma)
    g = d * (1 - abs(brilho)) + (255 if brilho >= 0 else 38) * abs(brilho)
    cinza = g.mean(axis=2, keepdims=True); g = cinza + (g - cinza) * 1.08
    fr = fr * (1 - mc) + g * mc
    # conteúdo por cima (o PNG já traz o véu e o contorno fino)
    fr = fr * (1 - ca) + cr * ca
    return fr

def quad(cx, cy, larg, png, ry=0.0, rx=0.0, esc=1.0):
    """retângulo centrado com leve giro (perspectiva simples): ry gira no eixo vertical, rx no horizontal"""
    h, w = png[1].shape; L = larg * esc; A = L * h / w
    x0, x1, y0, y1 = cx - L / 2, cx + L / 2, cy - A / 2, cy + A / 2
    k = ry * .35; j = rx * .35
    return [[x0, y0 + A * k * .5 + L * 0], [x1, y0 - A * k * .5], [x1, y1 + A * k * .5], [x0, y1 - A * k * .5]] if not rx else \
           [[x0 + L * j * .5, y0], [x1 - L * j * .5, y0], [x1, y1], [x0, y1]]
