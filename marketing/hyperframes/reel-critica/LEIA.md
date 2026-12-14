# Reel "Um advogado testou meu app" (14/12)

Mesma montagem do Reel da segurança (`../reel-final/`), passo a passo: legenda palavra por palavra, palavra-chave grande (~2 s),
telas cheias que sobem e saem para cima, zoom alternado a cada corte, @ piscando no começo e final preto com o @.
Diferenças: paleta nova (marinho, dourado, marfim) e Source Serif 4 reta; no lugar das fotos, trechos de acervo (b-roll) e telas reais do app.

- `index.html`: a página com a linha do tempo (GSAP). `window.render(t)` mostra o quadro do vídeo base, os quadros do acervo e a animação.
- `render.js`: `node render.js pasta` gera os 765 quadros (30 fps, 25,5 s). `sfx.py`: voz + efeitos próprios em `audio.wav`.
- `shots.js`: telas do app (resumo em linguagem simples e checklist de LGPD), contrato fictício, sem contar como análise.
- Brutos (VID_20261214_1748*, Drive "1 - Brutos") e quadros ficam fora do repositório.

Cortes da fala (arquivo, início, fim em s): 174845 0.64–1.54, 1.83–3.32, 3.81–7.47, 7.81–10.32 · 174911 0.69–3.29, 3.71–4.36, 4.52–7.50 ·
174933 0.63–3.17, 3.60–7.38, 7.76–10.43. Estabilização vidstab (smoothing 90), voz com highpass/afftdn/agate/loudnorm.

## Acervo usado (domínio público, Prelinger Archives via Internet Archive, uso comercial permitido)
- "Boy in Court" (1940), Willard Pictures — https://archive.org/details/BoyinCou1940 — 250–254 s (homem de terno lendo), 231–235 s (rapaz confuso).
- "On Guard! The Story of SAGE" (1956), IBM — https://archive.org/details/OnGuard1956 — 435–439 s (arquivo de fichas), 405–409 s (relógio), 110–114 s (homem no computador), 162–166 s (cartão perfurado).
Licença: Public Domain (CC PD dedication); atribuição não obrigatória.
