# Reel "30 dias" (15/12), estilo cinematográfico

Roteiro: ler as políticas de privacidade que a gente aceita levaria ~30 dias de trabalho por ano; ninguém lê; contrato de verdade não dá para assinar no escuro; o Clausa lê antes de você assinar.
Fonte do número: McDonald e Cranor, "The Cost of Reading Privacy Policies" (2008): ~244 h/ano (usuários dos EUA). Aparece na tela como "≈ 244 horas por ano · McDonald e Cranor (2008)".

## Montagem
- `prep.py`: junta as 7 falas (VID_20261215_0916–0919, Drive "1 - Brutos"), fala a 0,95, cor escura (curvas puxando sombras para o azul), e põe o apoio por cima (caderno, caneta, teclado: VID_20261215_0920–0926). Saída `A.mkv` (fala + apoio) e `talk.mkv` (só fala).
- Recorte da pessoa: `python3 -I ../../ferramentas/recortar_pessoa.py talk.mkv matte.mkv rvm.onnx 0.25`; depois `alphamerge` em WebP (`fgw/fNNNN.webp`). A máscara em CSS (mask-image) NÃO serve: carrega atrasada e a palavra aparece na frente da pessoa.
- `index.html`: camadas base · palavras gigantes atrás (30 DIAS, CLAUSA) · pessoa recortada · política de privacidade fictícia rolando com "Li e aceito os termos", palavras-chave sobre o apoio, cartões de risco, telas do app (`telas.js` gera `t-*.png` do contrato fictício), legenda palavra por palavra e zoom alternado a cada frase.
- `node render.js q` (30 fps) → ffmpeg com grão leve (`noise=alls=7:allf=t`) e voz `loudnorm=I=-13:TP=-1.5` (só highpass 80 Hz antes). Sem música: Skyfall entra pela biblioteca do Instagram, baixinha.
- Brutos, quadros e o vídeo final ficam fora do repositório.
