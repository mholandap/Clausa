"""Gera narração com a voz clonada do Pedro (Chatterbox Multilingual, Resemble AI, licença MIT).

Uso:  python -I voz_clonada.py REFERENCIA.wav SAIDA.wav roteiro.txt
- REFERENCIA.wav: 10 a 30 s do Pedro falando limpo (só a voz dele).
- roteiro.txt: uma frase por linha; cada linha vira um trecho, juntados com 0,25 s de pausa.
Roda em CPU (cerca de 4 s de processamento por segundo de áudio). Toda saída leva a marca
d'água PerTh da Resemble. Vídeo com essa voz: marcar o rótulo de IA no Instagram.
"""
import sys, torch, torchaudio
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

ref, saida, roteiro = sys.argv[1], sys.argv[2], sys.argv[3]
frases = [l.strip() for l in open(roteiro, encoding="utf-8") if l.strip()]
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
m.prepare_conditionals(ref, exaggeration=0.5)
pausa = torch.zeros(1, int(m.sr * 0.25))
partes = []
for i, f in enumerate(frases, 1):
    print(f"{i}/{len(frases)}: {f}", flush=True)
    partes += [m.generate(f, language_id="pt", cfg_weight=0.5), pausa]
torchaudio.save(saida, torch.cat(partes, dim=1), m.sr)
print("pronto:", saida)
