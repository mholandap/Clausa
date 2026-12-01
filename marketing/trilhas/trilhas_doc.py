"""Trilhas próprias (sem amostras de terceiros) para o Reel-documentário "4.000 anos assinando sem ler".
Uso: python3 trilhas_doc.py PASTA_SAIDA [duração]
Gera: 1-documentario.wav (piano + pad, 70 BPM), 2-relogio.wav (pulso de relógio + cordas crescendo, 90 BPM),
      3-reflexivo.wav (lo-fi: batida suave + teclado elétrico, 80 BPM)."""
import sys, wave, numpy as np
SR = 44100
OUT = sys.argv[1]; DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 80.0
N = int(SR * DUR); rng = np.random.default_rng(7)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def env(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)

def reverb(x, seg=2.4, mix=0.35):
    n = int(SR * seg); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / (SR * seg / 6))
    L = len(x) + n; F = 1 << (L - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, F) * np.fft.rfft(ir, F), F)[:len(x)]
    y /= np.max(np.abs(y)) + 1e-9
    return x * (1 - mix) + y * mix * np.max(np.abs(x))

def lowpass(x, cut):  # filtro simples no domínio da frequência
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cut) ** 4); return np.fft.irfft(X, len(x))

def put(buf, sig, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf): return
    s = sig[:len(buf) - i]; buf[i:i + len(s)] += s * g

def piano(m, d=2.5, g=1.0):
    n = int(SR * d); t = np.arange(n) / SR; f = hz(m)
    y = sum((0.6 ** k) * np.sin(2 * np.pi * f * (k + 1) * t * (1 + 0.0004 * k)) * np.exp(-t * (1.2 + k * 0.9)) for k in range(6))
    return y * np.minimum(1, t / 0.004) * g

def pad(ms, d, g=1.0):
    n = int(SR * d); t = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * hz(m) * t + 0.3 * np.sin(2 * np.pi * 0.2 * t)) + 0.5 * np.sin(2 * np.pi * hz(m) * 1.003 * t) for m in ms)
    a = np.minimum(1, t / 1.5) * np.minimum(1, (d - t) / 1.5)
    return y * a * g / len(ms)

def norm(x, peak=0.85):
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    fi = int(SR * 2); x[:fi] *= np.linspace(0, 1, fi); x[-fi * 2:] *= np.linspace(1, 0, fi * 2)
    return x

def salvar(nome, x):
    st = np.stack([x, np.roll(x, int(SR * 0.012))], 1)
    with wave.open(f"{OUT}/{nome}", "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())

# Lá menor: Am – F – C – G (raízes MIDI) e notas dos acordes
ACORDES = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [52, 55, 60]), (55, [55, 59, 62])]

# 1) Documentário: arpejo de piano + pad grave, 70 BPM
b = np.zeros(N); B = 60 / 70; bar = 4 * B; t = 0.0; k = 0
while t < DUR:
    r, ns = ACORDES[k % 4]
    put(b, pad([r - 12, r - 5], bar + 1.5, 0.5), t)
    seq = [ns[0] + 12, ns[1] + 12, ns[2] + 12, ns[1] + 12, ns[0] + 24, ns[2] + 12, ns[1] + 12, ns[2] + 12]
    for i, m in enumerate(seq):
        put(b, piano(m, 2.6, 0.32 if i % 4 else 0.42), t + i * B / 2)
    if k >= 8 and k % 2 == 0: put(b, piano(ns[0] + 24, 3, 0.25), t + 3 * B)
    t += bar; k += 1
salvar("1-documentario.wav", norm(reverb(b, 3.0, 0.4)))

# 2) Relógio: tique-taque + cordas que crescem, 90 BPM
b = np.zeros(N); B = 60 / 90; bar = 4 * B; t = 0.0; k = 0
tick = lambda hi: (np.sin(2 * np.pi * (2600 if hi else 1900) * np.arange(int(SR * .03)) / SR) * env(int(SR * .03), .0005, .006))
while t < DUR:
    r, ns = ACORDES[k % 4]; cres = min(1, t / (DUR * 0.7))
    for i in range(8): put(b, tick(i % 2 == 0), t + i * B / 2, 0.22)
    put(b, pad([r - 12] + ns, bar + 1.2, 0.35 + 0.45 * cres), t)
    kick = np.sin(2 * np.pi * (55 + 60 * np.exp(-np.arange(int(SR * .5)) / SR * 30)) * np.arange(int(SR * .5)) / SR) * env(int(SR * .5), .002, .18)
    if k >= 4: put(b, kick, t, 0.55 * cres); put(b, kick, t + 2 * B, 0.4 * cres)
    if k >= 12: put(b, piano(ns[2] + 12, 3, 0.25), t + B)
    t += bar; k += 1
salvar("2-relogio.wav", norm(reverb(b, 2.2, 0.3)))

# 3) Reflexivo (lo-fi): teclado elétrico + batida suave + chiado de vinil, 80 BPM
b = np.zeros(N); B = 60 / 80; bar = 4 * B; t = 0.0; k = 0
def rhodes(ns, d):
    n = int(SR * d); tt = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * hz(m) * tt + 1.5 * np.sin(2 * np.pi * hz(m) * 2 * tt) * np.exp(-tt * 3)) for m in ns)
    return y * env(n, .01, 1.4) * (1 + 0.15 * np.sin(2 * np.pi * 4.5 * tt)) / len(ns)
kick = np.sin(2 * np.pi * (50 + 70 * np.exp(-np.arange(int(SR * .4)) / SR * 35)) * np.arange(int(SR * .4)) / SR) * env(int(SR * .4), .002, .12)
snare = lowpass(rng.standard_normal(int(SR * .25)), 3500) * env(int(SR * .25), .001, .05)
hat = lowpass(rng.standard_normal(int(SR * .05)), 9000) - lowpass(rng.standard_normal(int(SR * .05)), 5000)
while t < DUR:
    r, ns = ACORDES[k % 4]
    put(b, rhodes([n + 12 for n in ns] + [r], bar), t, 0.8)
    if k >= 2:
        for i in range(8):
            put(b, hat * env(len(hat), .001, .015), t + i * B / 2 + (0.04 if i % 2 else 0), 0.25)
        put(b, kick, t, 0.9); put(b, kick, t + 2.5 * B, 0.7); put(b, snare, t + B, 0.5); put(b, snare, t + 3 * B, 0.5)
    t += bar; k += 1
vin = lowpass(rng.standard_normal(N), 4000) * 0.015 + (rng.random(N) > 0.9997) * rng.standard_normal(N) * 0.2
salvar("3-reflexivo.wav", norm(lowpass(reverb(b, 1.6, 0.25), 7000) + vin))
print("trilhas prontas em", OUT)
