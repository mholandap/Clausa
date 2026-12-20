# Reel "o advogado não gostou", v3 (20/12)

Junta as duas referências que o Pedro mandou num arquivo só, ambas Reels do Matheus Gobbi:
- **Ref A, "Dia 3 construindo um app":** fundo claro, etiquetas numeradas ligadas por uma linha fina, uma palavra no meio da tela e a pessoa num retângulo embaixo.
- **Ref B, "O Claude me levou pra China":** escuro de cinema, letras gigantes e finas atrás da pessoa, pontos de luz que viram formas e drones sobre a água.

| Tempo | Fala | Estilo | Feito com |
|---|---|---|---|
| 0–3,97 s | "Um advogado testou… não gostou" | Ref B: Pedro em tela cheia, "ADVO/GADO" e "NÃO/GOSTOU" atrás dele (recorte) | `index.html` |
| 3,97–9,97 s | "…o mais importante está na lei" | Ref B: o placar real do app vira pó, anel, balão, CONTRATO e, por fim, "LEI" em drones | filme-epico (`epico-advogado.js`) |
| 9,97–31 s | casamento, o app, as regras, link na bio | Ref A: marfim, etiquetas 01 a 04, Pedro no retângulo; "MUITA RAZÃO" volta ao estilo B | reels-motion (`motion-claro.js`) + `index.html` |

- **Som:** som-de-cinema (`advogado3.som.json`), com trilha feita em código e -14 LUFS.
- **Corte:** o mesmo da v2 (corte-automatico).
- **Telas:** o app de verdade, com o contrato fictício de bufê.
- **Títulos:** Cormorant Garamond (OFL), a fonte da marca.

Os arquivos do pack do Matheus (motores, kits e sons) não entram aqui, porque a licença é pessoal. Só entra o código escrito para este vídeo.

## v4 (20/12, pedido do Pedro)
Quando o Pedro aparece no retângulo, ele surge de baixo para cima (mola com uma passada leve) e desce ao sair. O retângulo tem a borda arredondada e uma aura azul-marinho que pulsa devagar. Há um whoosh em cada subida (`advogado4.som.json`).

## v5 (20/12, pedido do Pedro)
- Também surge de baixo nas partes em tela cheia (começo e "muita razão"), com subida suave e sem passar do lugar.
- No retângulo, como na ref A, o topo do cabelo passa um pouco para fora da moldura (recorte RVM por cima da borda).
- Imagem mais nítida e com menos granulado: a base agora sai do `limpo.mp4` com redução de ruído (hqdn3d) e nitidez (unsharp), sem o grão que a v2 punha.

## v6 (20/12, pedido do Pedro)
- Pedro de ponta a ponta embaixo, com cantos de cima arredondados, borda branca e aura branca brilhante e maior. O cabelo passa uns 100 px para fora da moldura.
- Cabelo nítido: o recorte RVM agora é feito em downsample 0,5 (antes 0,25), com a borda endurecida (curves 0,35 a 0,65). Em 1,0 o recorte errava e pegava a estante.
- Voz sem ruído: passa-alta de 75 Hz, RNNoise (arnndn, modelo sh.rnnn com mix 0,9), afftdn leve e de-esser. O ruído de fundo caiu cerca de 10 dB.

## v7 (20/12)
Aura branca mais forte: borda de 8 px, três camadas de brilho branco e uma sombra azul-marinho leve por fora, para o branco aparecer sobre o marfim.

## v8 (20/12)
A lista do casamento foi redesenhada: título "Casamento" em Cormorant Garamond 600, cada item num quadro próprio com letra Inter 540 (a mesma das legendas), visto dourado no que está no contrato e etiqueta dourada "faltando" no que falta. O cartão ficou mais baixo, sem espaço vazio.

## v9 (20/12)
A pedido do Pedro, o cabelo não passa mais para fora da moldura. A borda de cima corta logo acima da testa e o rosto fica inteiro dentro.

## v10 (20/12)
Imagem mais limpa e mais nítida. A gravação passa por nlmeans (s=3, p=5, r=11), que tira o granulado sem borrar os contornos, depois por unsharp 5x5 1,4 e cas 0,5 para a nitidez, e por um leve ajuste de brilho. Feito em 4 partes ao mesmo tempo, com trim + setpts e fps_mode passthrough para não embaralhar os quadros.

## v11 (20/12)
Volta o "Irmão," do começo (pedido do Pedro: causa proximidade). O corte automático foi refeito sem tirar essa palavra, e tudo depois dela andou 19 quadros (20 depois de 9,95 s). Na abertura, IRMÃO aparece gigante atrás dele e troca para ADVO/GADO com um swish. Imagem limpa, recorte e voz sem ruído refeitos do corte novo; a trilha foi esticada 0,9% para cobrir os 31,47 s. Som em advogado6.som.json.

## v12 (20/12)
Sem música (pedido do Pedro). Só voz limpa e efeitos sonoros; imagem igual à v11. Som em advogado7.som.json.
