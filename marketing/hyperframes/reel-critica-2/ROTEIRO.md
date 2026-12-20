# Reel "Ele não pegou leve" (roteiro v2, 20/12)

Refeito no formato da referência que o Pedro mandou em 20/12 (vídeo "tutorial de editar com o Claude"): **Pedro falando na metade de baixo** e, em cima, **uma tela escura contínua com 4 painéis numerados** ligados por linhas que brilham; a câmera anda pelas linhas de um painel ao outro. No fim, os 4 painéis juntos e a última frase emenda no começo (o vídeo "dá a volta").

O advogado autorizou usar o feedback dele, **sem o nome**. Nome e foto desfocados no painel 02.

Fala dele (LinkedIn, 16/12), usada só em trechos: "Em prestação de serviço, principalmente, o objeto do contrato não está na lei. Um contrato de festa de casamento, o que dizer sobre a comida, a música, a qualidade, o horário? O que é uma entrega defeituosa ou parcial? É a essência do contrato e não está na lei."

## Visual (marca Clausa, nada de laranja)
- Fundo marinho `#0A1322`; painéis com cantos redondos; número do painel em dourado `#C9B183`, título em marfim.
- Linhas de ligação em dourado com brilho; câmera viaja com desfoque de movimento (HyperFrames + GSAP).
- Legenda: **uma palavra por vez**, branca, Source Serif 4, entre os painéis e o rosto.
- Pedro ocupa a metade de baixo (do peito para cima), fundo real dele.

## Roteiro (~34 s)
| Tempo | Painel em cima | Fala do Pedro |
|---|---|---|
| 0–2 s | Os 4 painéis vazios: 01 o teste · 02 a crítica · 03 o que faltava · 04 a mudança | "Um advogado testou meu app e não pegou leve." |
| 2–8 s | **02 a crítica**: mensagem dele (nome e foto desfocados), "o objeto do contrato não está na lei" grifado | "Ele disse que, num contrato de serviço, o mais importante nem está na lei." |
| 8–13 s | **02** vira uma árvore: contrato de buffet → comida / música / horário / "e se vier com defeito?" | "Num casamento: a comida, a música, o horário. E se vier com defeito?" |
| 13–16 s | Câmera desce pela linha até o **03** | "E o meu app só procurava o que tava na lei. Ele tinha razão." |
| 16–24 s | **03 o que faltava**: balança no meio ligada a escopo (art. 601 CC), aceite, defeito (art. 20 CDC), atraso, horário, encerrar (art. 603 CC) | "No dia seguinte, o Clausa passou a mostrar o que tá faltando: o que vai ser feito, como se aprova a entrega, o que acontece se vier com defeito." |
| 24–28 s | **04 a mudança**: telas reais do checklist e do "Nova regra" | "E agora o advogado cria as próprias regras." |
| 28–34 s | Os 4 painéis cheios, juntos | "Se você é advogado, comenta CONTRATO que eu te mando o link. E me diz onde eu tô errado… porque o último que testou não pegou leve." |

A última frase ("…não pegou leve") emenda no começo ("Um advogado testou meu app e não pegou leve"): quem assiste até o fim vê de novo sem perceber o corte.

**Chamada:** "comenta CONTRATO" (como na referência, que teve mais de 2 mil comentários). Comentário ajuda o alcance e quem pede recebe o link direto. Custo: o Pedro responde cada um na mão, com o texto abaixo. Se preferir não responder, troca por "o link tá na bio".

Resposta pronta (direct): "Opa! Tá aqui: https://mholandap.github.io/Clausa/teste.html. Abre já com um contrato de exemplo; depois testa com um seu. Grátis até 31/01. Se achar algo errado, me fala."

## Gravação (Pedro)
- Celular apoiado, **enquadrado do peito para cima** (vai ocupar só a metade de baixo), luz de frente, lugar quieto.
- Grave cada fala separada, 2 vezes. Pode falar do seu jeito: o sentido importa mais que a frase exata.
- Mande também o print da mensagem do LinkedIn (eu desfoco nome e foto).
- Suba na pasta "1 - Brutos" do Drive.

## Legenda
Um advogado testou meu app e não pegou leve.

Ele me disse que, em contrato de serviço, o mais importante nem está na lei. Num casamento: a comida, a música, o horário. E o que é uma entrega com defeito?

Ele tinha razão. O Clausa só procurava o que a lei diz.

No dia seguinte, ele passou a mostrar o que tá faltando no contrato de serviço: escopo, como se aprova a entrega, o que acontece se vier com defeito ou se acabar no meio. E agora o advogado cria as próprias regras.

Se você é advogado, comenta CONTRATO que eu te mando o link. Grátis até 31/01.

Fontes: Código Civil, arts. 601 e 603; CDC, art. 20.

#advocacia #contratos #direito #empreendedorismo #startup

(Voz real: sem rótulo de IA. Collab @clausa.app.)

## Feito (20/12, v1)
Montado com os takes que o Pedro gravou em 19/12 (Drive "1 - Brutos", VID_20261219_18*), sem regravar:
182121 1,15–5,81 s (corta antes de "disse que a experiência não foi boa", que o advogado não disse) · 182823 2,40–8,40 · 182344 2,02–13,45 · 182438 1,62–6,05 · 3 s só de painel ("No dia seguinte, o Clausa passou a mostrar o que falta no contrato", fala que não foi gravada) · 182540 1,78–10,45.
Chamada final: "o meu link tá na bio" (foi o que ele gravou), com a pílula "link na bio · grátis até 31/01". O final não emenda no começo.
Vídeo de baixo: recorte 1080×900 a partir de y=330, gamma 1,08; voz só com highpass 80 Hz e `loudnorm=I=-13:TP=-1.5`; sem música (efeitos próprios de `sfx.py`).
Arquivos: `index.html` (câmera, painéis e legenda palavra por palavra; `render(t)`), `tempo.js` (cortes e palavras do Whisper, "mil" corrigido para "bio"), `render.js` (`node render.js pasta`), `sfx.py`. Os quadros do vídeo (`base/`) e as telas `p-*.png` (de `marketing/linkedin/o-que-mudou/`) ficam fora daqui.
