# Documentário v4 (gravação nova, câmera do celular)

Tratamento por bloco (ver conversa de 01/12):
1. Voz: `highpass 95`, corta 160/320 Hz, realça 1,5/3,2/5,5 kHz + highshelf 8 kHz, `afftdn` leve, deesser, compressor, `loudnorm I=-14`.
2. Tremor: `vidstabdetect` + `vidstabtransform smoothing=45 zoom=6`.
3. Pele: `pele.py` (suaviza só a pele, mantém textura), depois `unsharp` leve.
4. Composição HyperFrames (`cena1.html`) + efeitos sonoros (`sfx.py`). Sem música.
