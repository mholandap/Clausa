# Explica 3D #2: a parede entrou no vizinho (~65 s)
Regras visuais: `REFERENCIAS.md`, segunda referência (boneco conduz e reage, câmera na altura dele, "só que", clima muda). Copiar a linguagem, nunca os desenhos.

| # | Fala | Cena | Selo |
|---|---|---|---|
| 1 | A parede da sua casa entrou no terreno do vizinho. Vai ter que derrubar? | Parede sobe e atravessa a linha da divisa; vizinho aparece com uma marreta | TEM QUE DERRUBAR? |
| 2 | Calma. A lei faz uma conta: quanto do terreno dele você pegou. O número é cinco por cento. | Vista de cima, terreno dele vira grade de 20 quadrados e 1 acende | 5% DO TERRENO DELE |
| 3 | O terreno dele tem duzentos metros quadrados? Cinco por cento são dez. | Quadrado aceso ganha a medida | 200 m² → 10 m² |
| 4 | Foi sem querer, pegou até isso, e a sua obra vale mais que o pedaço? O pedaço pode ficar com você. Só que você paga por ele, e pelo que o terreno do vizinho desvalorizou. | Pedaço muda de cor, moedas vão para o vizinho | ATÉ 5%, SEM QUERER |
| 5 | Só que passou de cinco por cento. Se foi sem querer, ainda dá pra ficar. Mas a conta engorda: entra também o que a sua casa ganhou de valor com a invasão. | Mancha cresce, céu fecha, conta de papel desenrola até o chão | PASSOU DE 5% |
| 6 | Agora, se foi de propósito e passou de cinco por cento? Aí derruba. E paga o prejuízo dele em dobro. | Noite e chuva, boneco puxa a cerca escondido; corte seco, parede cai, moedas dobram | DE PROPÓSITO |
| 7 | Dica de ouro. Vai levantar parede na divisa? Chama um topógrafo, marca a linha com o vizinho do lado e guarda tudo por escrito. | Fim de tarde, os dois com a linha esticada, papel com duas assinaturas | ANTES DA PAREDE |
| 8 | E a manga do vizinho que caiu no seu quintal? É sua ou é dele? Comenta "manga", que eu conto no próximo. | Manga cai e rola até o pé do boneco; os dois olham | É DE QUEM? |

## Como montar
Código em `02-parede/` (cenário novo no estilo da segunda referência: 20 planos com corte seco, personagem em quase todos, etiqueta com linha pontilhada, chuva e pôr do sol). Precisa das duas partes da narração (`v1.mp3`, `v2.mp3`, fora do repositório), transcritas com tempo em `v1.json` e `v2.json`; ligar `node_modules` da pasta de cima. Ordem: `tempo.py`, `som.py`, `mix.sh`, `tudo.sh`.

## Fontes (Código Civil, lido no Planalto em 27/12/2026)
- Falas 2 a 4: art. 1.258. Os 5% (vigésima parte) são do terreno invadido; exige boa-fé e que a construção valha mais que a parte invadida.
- Falas 5 e 6: art. 1.259.
- Fora da fala, vai na legenda: até 5% de má-fé há exceção no parágrafo único do art. 1.258 (perdas e danos em décuplo e outras condições).
- Muro solto, que não é parte da casa: dificilmente vale mais que o pedaço invadido; não prometer que a regra se aplica.
- Fala 7 é orientação prática, não exigência de lei. Os valores são exemplo.

## Próximo da série
"A manga do vizinho caiu no meu quintal" (frutos e galhos). ANTES de escrever, conferir no Planalto os arts. 1.282 a 1.284.
