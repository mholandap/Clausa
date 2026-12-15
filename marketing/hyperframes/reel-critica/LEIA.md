# Reel "Um advogado testou meu app" (14/12)

Mesma montagem do Reel da segurança (`../reel-final/`), passo a passo: legenda palavra por palavra, palavra-chave grande (~2 s),
telas cheias que sobem e saem para cima, zoom alternado a cada corte, @ piscando no começo e final preto com o @.
Diferenças: paleta nova (marinho, dourado, marfim) e Source Serif 4 reta; no lugar das fotos, trechos de acervo (b-roll) e telas reais do app.

- `index.html`: a página com a linha do tempo (GSAP). `window.render(t)` mostra o quadro do vídeo base, os quadros do acervo e a animação.
- `render.js`: `node render.js pasta` gera os quadros (30 fps). `sfx.py`: voz + efeitos próprios em `audio.wav`.
- `shots.js`: telas do app (resumo em linguagem simples e checklist de LGPD), contrato fictício, sem contar como análise.
- Brutos (VID_20261214_1748*, Drive "1 - Brutos") e quadros ficam fora do repositório.

Cortes (14/12, v2, pedido do Pedro): sem cortar pausas dentro de cada vídeo, só a emenda de um vídeo no outro:
174845 0.64–10.32 · 174911 0.69–7.50 · 174933 0.63–10.43. Fala 5% mais lenta (setpts=PTS/0.95, atempo=0.95, sem mudar o tom).
Imagem 5% mais afastada: vidstab com optzoom=0, zoom=5.6, crop=keep (antes ficava ~11% de zoom). Voz só com highpass 80 Hz + loudnorm, direto do bruto (v3: o afftdn abafava a voz).
Lição no fim (VID_20261214_174954, 0.62–7.78 s), antes da tela preta. Pele suavizada de leve com `marketing/ferramentas/pele.py` (força 0.7).
Palavrão aparece como "p***a" na legenda. 30 fps, 37,9 s (1136 quadros).

## Acervo usado (domínio público, Prelinger Archives via Internet Archive, uso comercial permitido)
- "Boy in Court" (1940), Willard Pictures — https://archive.org/details/BoyinCou1940 — 250–254 s (homem de terno lendo), 231–235 s (rapaz confuso).
- "On Guard! The Story of SAGE" (1956), IBM — https://archive.org/details/OnGuard1956 — 435–439 s (arquivo de fichas), 405–409 s (relógio), 110–114 s (homem no computador), 162–166 s (cartão perfurado).
Licença: Public Domain (CC PD dedication); atribuição não obrigatória.


v7 (14/12): sem imagem congelada no fim (tela preta em 35,2 s, logo depois do "crescer"; vídeo com 36,9 s) e áudio mais alto (compressor leve + loudnorm -11 LUFS, pico -1 dB).

v8/v9 (14/12): lição trocada pela nova tomada (VID_20261214_182409, 0,25–6,95 s; espinha seguida a partir de (519,491) com elipse (32,25) e deslocamento (-4,-5)). Ruído só nas pausas: trechos sem fala (abaixo de -50 dBFS, com 60 ms antes e 250 ms depois de cada som preservados) abaixados 15 dB; a voz não passa por filtro. Final 0,7 dB acima do resto. v9: tudo 2% mais lento (`VEL=0.98 node render.js` e `atempo=0.98` no áudio final), 37,2 s.

v10 (14/12): voz natural. Sem compressor (o Pedro achou a voz "gritada", de palco). Respirações e ruído entre frases abaixados 10 dB com `marketing/ferramentas/respira.py`; depois só ganho fixo + limitador de pico (-1 dB) e `atempo=0.98`. Resultado: -13,6 LUFS.

FINAL (15/12): voz igual à da v3 (só highpass 80 Hz e fala 0,95; sem compressor, sem redutor de respiração, sem os 2% extras; o Pedro achou a v10 "engolida"). Lição nova sem tratamento além de ganho para igualar ao resto. Saída `loudnorm=I=-13:TP=-1.5` (deu -13,8 LUFS). Pele mantida; espinha NÃO removida (pedido dele). `node render.js` sem VEL, 36,4 s.
