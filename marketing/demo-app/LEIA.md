# Vídeo de demonstração do Clausa (vertical, 41 s, sem música)

- `demo.html`: a "cena" (textos grandes, celular flutuando) com o **app de verdade** num iframe; `window.render(t)` controla o app quadro a quadro.
- `render-demo.js`: gera os quadros (precisa do site em `http://localhost:8766`, com `python3 -m http.server 8766` na raiz). Usa um login de mentira num "Escritório Modelo" fictício.
- `contrato-demo.txt`: o contrato fictício usado.
- `demo-clausa.mp4`: o vídeo pronto (1080×1920, 60 fps, sem áudio, a pedido do Pedro).

Montagem: `ffmpeg -framerate 60 -i quadros/f%05d.jpg -c:v libx264 -crf 17 -pix_fmt yuv420p -an -movflags +faststart demo-clausa.mp4`

## Demo de 2 minutos para escritórios (15/12)
- `demo-clausa-2min.mp4`: 1920×1080, 1min49, sem áudio, com legendas. App de verdade, contrato fictício (`exemplos/relatorios/contrato-tecnologia-lgpd.txt`), conta de mentira "Escritório Modelo". Mostra: modo sigilo, análise, resumo, checklist de LGPD, trecho exato, aprovar, ajustar o nível de uma regra, conta de equipe com convite e relatório em PDF/Word.
- Refazer: `node marketing/demo-app/grava-2min.js pasta` (gera os quadros e `pasta/lista.txt`), depois
  `ffmpeg -f concat -safe 0 -i pasta/lista.txt -vf "fps=30,format=yuv420p" -c:v libx264 -crf 14 -preset slow -tune stillimage -movflags +faststart demo-clausa-2min.mp4`.
