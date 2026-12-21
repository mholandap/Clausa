# Trilha própria, calma (pad + sininhos), para o Reel das janelas de vidro. Sem amostras de terceiros.
import sys, wave, numpy as np
SR = 48000; DUR = float(sys.argv[2]); N = int(SR * DUR); t = np.arange(N) / SR
L = np.zeros(N); R = np.zeros(N)
def hz(n): return 440 * 2 ** ((n - 69) / 12)
BPM = 84; B = 60 / BPM; BAR = 4 * B
ACC = [[57, 60, 64, 69], [53, 57, 60, 65], [48, 55, 60, 64], [55, 59, 62, 67]]  # Am F C G
def pad(notes, t0, d, g=.05):
    i0 = int(t0 * SR); n = min(int(d * SR), N - i0)
    if n <= 0: return
    tt = np.arange(n) / SR; env = np.minimum(1, tt / .8) * np.minimum(1, (d - tt) / .9)
    for k, nt in enumerate(notes):
        f = hz(nt); s = sum(np.sin(2 * np.pi * f * (1 + dd) * tt + k) for dd in (-.003, 0, .003)) / 3
        s += .25 * np.sin(2 * np.pi * 2 * f * tt)
        pan = (k - 1.5) * .25
        L[i0:i0 + n] += s * env * g * (1 - max(0, pan)); R[i0:i0 + n] += s * env * g * (1 + min(0, pan))
def sino(nt, t0, g=.06, pan=0):
    i0 = int(t0 * SR); n = min(int(2.2 * SR), N - i0)
    if n <= 0: return
    tt = np.arange(n) / SR; f = hz(nt)
    s = (np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * 2.76 * f * tt) * np.exp(-tt * 6)) * np.exp(-tt * 2.2) * np.minimum(1, tt / .004)
    L[i0:i0 + n] += s * g * (1 - max(0, pan)); R[i0:i0 + n] += s * g * (1 + min(0, pan))
nb = int(np.ceil(DUR / BAR)) + 1
for b in range(nb):
    pad(ACC[b % 4], b * BAR, BAR + .6)
    top = ACC[b % 4][-1] + 12
    for k, off in enumerate([0, 1.5, 2.5, 3]):
        sino(top - [0, 5, 3, 7][k], b * BAR + off * B + .02, g=.045, pan=[-.3, .3, -.15, .2][k])
# eco simples
for d, g in [(.29, .35), (.58, .18)]:
    k = int(d * SR); L[k:] += R[:-k] * g; R[k:] += L[:-k] * g
mix = np.stack([L, R], 1)
mix *= np.minimum(1, t / 1.2)[:, None] * np.minimum(1, (DUR - t) / 1.5)[:, None]
mix /= np.abs(mix).max() / .7
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok', DUR)
