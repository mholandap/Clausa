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
