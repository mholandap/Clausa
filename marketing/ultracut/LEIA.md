# UltraCut (17/12)

Editor de vídeo por transcrição, conectado ao Claude (plano grátis: marca "ultracut.app" no canto, 100 créditos/mês; só o recorte da pessoa gasta crédito).

- Projeto "Reel 30 dias - Clausa": primeira edição do bruto `clausa-bruto-cortado-celular.mp4` (Drive), 32 s.
- `telas/`: telas reais do app (`app.html?exemplo`, contrato fictício) em moldura de celular inclinada, fundo transparente, para flutuar em volta da cabeça (estilo HUD). `capturar.js` tira as telas (servidor local na porta 8765), `hud.js` faz a moldura. O UltraCut busca as imagens pelo link `raw.githubusercontent.com`.
- Música: o UltraCut tem trilhas prontas, mas a regra é música só própria ou da biblioteca do Instagram.
- Projeto "Reel Clausa - estilo ref 1 + telas" (17/12): estilo da ref 1 do Pedro (podcast com cortes rápidos, cartelas de uma palavra em tela cheia, zoom a cada frase, legenda em caixinha) nas cores da marca (marfim/marinho/dourado, serifa), e telas do app flutuando atrás da cabeça como na última ref (HUD). Recorte da pessoa feito no UltraCut (6 créditos). Cartelas: "li e aceito os termos", "ninguém", "no escuro", "custa muito", "Clausa" (cobre a legenda "Clause" que a transcrição errou). Sem música (entra pela biblioteca do Instagram).

## B-roll de acervo (18/12)
- `broll/`: 5 trechos da Prelinger Archives (archive.org), domínio público, uso comercial liberado, crédito não exigido. Procedência de cada um no `.provenance.json` ao lado.
  - `relogio-calendario.mp4` e `relogio-noite.mp4`, `relogios.mp4`, `homem-lendo.mp4`: *Conquer by the Clock* (1943).
  - `caneta.mp4`: *Twenty-Four Hours of Progress* (1950). É alguém traçando com régua, não assinando.
- Formato: cartão vertical marinho, filme 4:3 no meio (1080×810, sem esticar), filetes dourados, texto em cima e embaixo (sem vazio).
- No UltraCut, a legenda automática NÃO some sob texto com "hides the captions" no export (a prévia engana). Para tirar a legenda de um trecho: `split_clip` na legenda e `remove_clip` do pedaço. Nunca `remove_range` (puxa as palavras e dessincroniza).
