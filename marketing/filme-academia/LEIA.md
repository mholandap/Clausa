# Reel "Janeiro, março, dezembro" (academia)
Camada de luz (fundo preto) para somar ATRÁS do Pedro na gravação. Série "Vai assinar?", nº 1.
1. O motor é do pack "Luz, câmera, prompt" (licença pessoal, fora do repositório). Copiar `academia.js` e `academia.config.js` para `filmes/` de uma cópia do kit.
2. Trocar `TEMPOS` pelos tempos reais das falas e renderizar com `ferramentas/render.mjs --filme academia` (30 s em cerca de 3 min).
3. Recortar o Pedro (matte), escurecer a parede, somar a luz (screen) atrás dele e pôr os cartões reais do app na frente em Fidelidade, Multa e Renovação (contrato fictício).
Vídeo bruto nunca entra aqui.

## Versão aprovada pelo Pedro (22/12): quarto 3D realista
As cenas de linha foram recusadas ("não gostei muito"). Vale `quarto-3d/`: Blender 4.5, `ph.py` baixa modelos e texturas do Poly Haven (CC0), `sala.py` + `meses.py` montam o mesmo quarto em janeiro, março e dezembro. `PISCA=0/1` gera os dois estados do pisca-pisca; `dez:PALAVRA` troca o letreiro (só o topo do quadro).
Segunda rodada ("bem mais realista"): sol pela persiana, marcas de uso nos materiais, foco de lente, árvore cheia, luz quente e `pos.py` (brilho, vinheta e grão de câmera). `ph2.py` baixa o que faltava. O Pedro grava sentado, do peito para cima.

### O cenário se monta a cada fala (pedido do Pedro)
`sala_a.py` + `meses_a.py` + `anim.py`: quarto quase vazio no início de cada mês e as peças chegam (caem, voam, encaixam, crescem, acendem) em cerca de 1,5 s. `ANIM=0-56` escolhe os quadros. Rodar um render por vez: dezembro usa cerca de 4 GB de memória. No fim da montagem, passar para a foto em 1080×1920 feita por `sala.py`.

**60 quadros por segundo (pedido do Pedro):** `sala_60.py` + `anim60.py` com `QPS=60` e `PASSO=2` renderizam só os quadros ímpares; os de 30 q/s (`an/`, quadro n) entram como o quadro 2n, com o mesmo desfoque.

### Montagem (`montagem/`)
`segs.json` (cortes da fala) → `ext.py` (HDR para SDR) → `matte.py` (recorte) → `tl.py` (tempos e legendas) → `monta.py` (quarto atrás, luz do mês no Pedro, neve, cartões reais do app) → `som.py` (voz e efeitos próprios) → `junta.sh`. O fim volta para o quarto vazio de janeiro e emenda com o começo.

**Versão 2 (`tl2.py`, `monta2.py`, `som2.py`, `junta2.sh`):** a versão 1 (Pedro recortado dentro do quarto) foi reprovada: parecia falsa, ele grande demais, ritmo parado, texto e som ruins. Na 2, o Pedro aparece na gravação real, sem recorte, e o quarto se monta em tela cheia com a voz dele por cima.

**Versão 3 (`monta3.py`, `som3.py`, `junta3.sh`, `objetos/`):** formato da referência que o Pedro mandou em 22/12: ele na câmera, título grande atrás da cabeça, objetos 3D flutuando sobre o que ele fala, tela dividida e páginas claras. Objetos em Blender (`obj.py`); `site.py` faz as cenas da página inicial. Tênis 3D: Shopify, CC BY 4.0 (dar crédito na legenda).

## v4 (22/12, à noite)
Pedido do Pedro: fala mais devagar (velocidade 1,06 → 0,94) e o Rocky Balboa. Cena do filme tem direito autoral, então entrou a estátua da Filadélfia (foto "Estatua Rocky", Wikimedia Commons, CC BY 3.0; crédito obrigatório na legenda), recortada e animada em camadas: comemora em janeiro, cai no sofá em março, levanta no final.

v5: a fala final "Começa tudo de novo" é um áudio gravado depois pelo Pedro, com timbre e volume igualados ao resto em `montagem/som3.py`.

v6: o Pedro achou a fala final da v5 "embutida" (seca, colada no microfone). Lição: áudio gravado depois precisa entrar na mesma sala do vídeo; `montagem/sala_voz.py` mede eco, timbre e chiado do vídeo e aplica na fala nova. Não basta igualar volume e equalização.

v7: eco artificial também não agradou. O Pedro regravou a fala final em vídeo (mesma camisa) e entrou imagem e som reais: `fala_final` em `monta3.py` troca o fundo pela cortina e iguala a cor. Lição: para fala que falta, pedir vídeo de novo, não áudio de WhatsApp.

**Final: v4.** O Pedro preferiu o fim sem fala (só o texto "começa tudo de novo" e os efeitos). O código da v7 está no histórico do git.
