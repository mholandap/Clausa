# Reel "30 dias" no estilo da ref 1 (19/12)

Mesma fala do Reel "30 dias" (`../reel-30dias/`), remontada igual à ref 1 do Pedro (podcast com cortes rápidos):
palavra gigante atrás da cabeça, cartões marinho/marfim de uma palavra com entrada borrada, telas do app e apoio
deslizando com a palavra em cima, número "30" piscando em dourado → marfim. Azul da ref → marinho; branco → marfim.

## Montagem
1. `prep.py PASTA_DOS_BRUTOS`: junta as 7 falas cortadas sem pausa, **velocidade 1** (a 0,95 do Reel antigo repetia
   quadro e dava a "travadinha"). Saída `talk.mkv` + `plano.json` (palavras no tempo final).
2. Base com a skill `clonar-estilo` (pack do Matheus Gobbi, fica fora do repositório): `plano_base.json` → zoom que começa
   perto e abre (curva medida na ref) e cor casada com o rosto da ref (0,3–1,6 s, força 0,6). Saída `base.mp4`.
3. Recorte: `recortar_pessoa.py base.mp4 matte.mkv rvm.onnx 0.25` → `alphamerge` em WebP (`fg/`), quadros em `base/`.
4. `index.html` (camadas) + `node render.js q` (30 fps) → ffmpeg com a voz + efeitos do kit (whoosh nas telas,
   swish nos cartões, impacto no "30" e no "CARO.") em -14 LUFS.
5. Conferência: `comparar.py ref_analise final.mp4 --rapido`. Fora da faixa de propósito: fala mais lenta que a da ref
   (é o ritmo do Pedro) e palavra mais alta (rosto dele ocupa mais o quadro).

Fonte do número: McDonald e Cranor (2008), aparece na tela. Legenda do post: `../reel-30dias/legenda.md`.
Brutos, quadros, `t-resumo/t-multa/t-placar` (gerados por `../reel-30dias/telas.js`) e o vídeo final ficam fora do repositório.
