# Remotion (vídeos do Clausa)

- Instalar: `npm install` nesta pasta.
- `public/` não vai para o GitHub (vídeos brutos e fotos pessoais ficam fora do repositório público).
  Coloque ali o vídeo-base (`base.mp4`, já cortado e tratado com ffmpeg) e as imagens.
- Ver um quadro: `npx remotion still src/index.ts ReelSeguranca out/q.png --frame=45`
- Renderizar: `npx remotion render src/index.ts ReelSeguranca out/reel.mp4`
- O navegador usado é o Chromium já instalado (`remotion.config.ts`).
