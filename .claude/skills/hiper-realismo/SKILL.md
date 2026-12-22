---
name: hiper-realismo
description: Coloca efeitos impossíveis (planetas, luzes, objetos, naves, clarões, névoa) dentro de uma gravação real do Pedro de um jeito que pareça filmado de verdade. Use quando ele pedir "hiper realista", "realista", "parecer de verdade", efeito no céu, incursão, VFX, CGI ou reclamar que um efeito ficou falso, "paia", com cara de desenho ou de computador.
---

# /hiper-realismo: o efeito tem que parecer que a câmera filmou

Responda em português do Brasil, simples. As regras do `CLAUDE.md` e da skill `/reel` continuam valendo (vídeo bruto nunca no repositório, só publicar com "pode publicar").

**Princípio:** o olho não acusa o objeto impossível, acusa o que a câmera não faria. Antes de melhorar o efeito, imite a câmera e o ar da cena.

## Passo a passo
1. **Meça a referência** (se houver): tire quadros em tamanho cheio e anote posição, tamanho, transparência, cor, momento de cada evento e o que NÃO existe nela. Não faça de memória.
2. **Escolha o trecho** com o efeito bem enquadrado nos momentos importantes. Mantenha o movimento real da câmera; tire só a tremidinha. Não congele a cena, a não ser que ele peça.
3. **Rastreie** (`scripts/rastreia.py`) e prenda o efeito no MUNDO, não na tela. Névoa e luz também ficam presas.
4. **Limpe a filmagem** juntando quadros vizinhos já alinhados, com mais peso nos nítidos. Isso tira grão sem borrar e serve para câmera lenta.
5. **Componha**, teste 5 a 7 quadros, amplie e compare com a lista abaixo. Só depois gere o vídeo inteiro.

## O que faz parecer real
| Item | Como fazer |
|---|---|
| Material | Textura de foto real com licença livre. Ruído inventado fica com cara de desenho. |
| Direção da luz | Um lado iluminado, o outro some no escuro. À noite, a parte de trás é invisível, não cinza. |
| Transparência | Objeto longe no céu soma luz ao céu (mistura em tela). Bem fraco: 40 a 50%. |
| Ar | Objeto distante perde contraste e some perto do horizonte. |
| Névoa | Quase invisível, cor do céu, sem borda desenhada. Se dá para notar que é uma nuvem colada, está forte. |
| Brilho | Queda lenta (lei de potência, não um borrão redondo), centro branco e borda quente. Estoura suave. |
| Luz na cena | O clarão ilumina árvores, paredes e névoa, mais perto dele, menos longe. |
| Vazamento | A luz passa um pouco por cima da borda do que está na frente. |
| Exposição | Quando a luz cresce, a câmera escurece o resto um pouquinho (até 10%). |
| Nitidez | O efeito tem a mesma "moleza" da filmagem. Efeito mais nítido que o fundo denuncia. |
| Grão | Um grão só, leve, por cima de tudo. Nunca efeito liso em filmagem com grão. |
| Recorte | Miolo sólido e, na borda, o brilho de cada folha. Contorno preto ou claro = refazer. |
| Contato | Corpos encostam na borda e param. Um não aparece dentro do outro. |
| Tempo | Devagar. Coisa enorme se move devagar. |

## Sinais de que ficou falso
- Raios retos saindo do brilho, faíscas grossas, tudo iluminado por igual.
- Efeito escorregando em relação ao cenário quando a câmera anda.
- Cor saturada demais à noite, nitidez exagerada, céu cinza chapado ou com degraus.
- Mancha clara solta, reflexo que ninguém explica, objeto mudando de tamanho sem motivo.
- Brilho tomando a tela inteira.

## Gosto do Pedro (22/12)
Planetas pequenos, próximos, bem transparentes, com as costas totalmente escuras; aproximação lenta e sem crescer; névoa fraquinha; brilho contido; vídeo um pouco desacelerado; sem música e sem efeitos sonoros no arquivo (ele põe a música do Instagram).

## Honestidade
- Nada de cena falsa que pareça notícia, desastre real ou prova de algo. Efeito de fantasia, com texto de POV ou humor, tudo bem.
- Dar crédito às texturas na legenda quando a licença pedir. Não usar imagem, logo ou música de filme.

## Arquivos
- `scripts/rastreia.py`: rastreio da gravação inteira.
- `scripts/render_planetas.py`: exemplo completo do Reel dos planetas (copie e adapte; não é botão mágico).

Preparo dos quadros:
```bash
ffmpeg -i bruto.mp4 -fps_mode passthrough -start_number 0 "$PASTA/s/%04d.png"
ffprobe -v error -select_streams v -show_entries frame=pts_time -of csv=p=0 bruto.mp4 | tr -d ',' > "$PASTA/pts.txt"
```
