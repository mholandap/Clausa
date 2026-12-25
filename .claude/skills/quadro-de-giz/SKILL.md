---
name: quadro-de-giz
description: Cria Reel vertical sem gravação no formato "quadro de giz" do Pedro - um giz 3D escreve e desenha sozinho num quadro com luz de janela, canaleta de madeira, close do giz quebrando, texto que sai do quadro e vira objeto 3D, e enxame de gizes formando uma palavra. Use quando ele pedir "quadro de giz", "formato do giz", "igual o do Natal", "giz escrevendo", ou um Reel sem rosto, sem voz e feito no mesmo dia.
---

# /quadro-de-giz

Nasceu em 25/12/2026, no Reel de Natal ("Querido Papai Noel"), a partir de uma referência que o Pedro mandou. O Pedro pediu para guardar o formato. Código e passo a passo de render: `marketing/natal-giz/` (ler o `LEIA.md` de lá).

**Quando usar:** data comemorativa, assunto do dia, ou semana sem gravação. Não substitui o formato padrão com o rosto dele (skill `/reel`, seção 1a).

## A história (25 a 30 s, sem voz)
1. **0 a 3 s:** a primeira palavra já está escrita no primeiro quadro, e o giz continua a frase. Nada de quadro vazio.
2. **Confissão ou situação conhecida**, uma linha por vez, com a virada em dourado ("só assinei uns contratos **sem ler.**").
3. **O giz quebra** na virada: corte para o close dele caindo na madeira.
4. **Desenho simples** (rosto, objeto) e uma lista de 3 itens: dois ✓ e um ✗ dourado. O item do meio é a piada.
5. **Frase em serifa** por cima, com a lista ainda legível.
6. **O texto sai do quadro e vira um objeto 3D** ligado ao tema (no Natal, árvore feita de cláusulas).
7. **Enxame de gizes** forma a palavra final; embaixo, o recado escrito a giz e `@clausa.app`.
8. **O fim emenda no começo** (loop).

Texto passa pela `/voz`. Citou lei, passa pelo `juridico`. Nada de "com IA".

## O visual
- Quadro escuro, giz marfim e dourado; uma cor extra só no desenho (o vermelho do gorro). Sem laranja.
- Luz da janela presa na parede: ela anda junto com o quadro, não com a tela.
- O giz gira no ar entre uma linha e outra, inclina enquanto escreve e a sombra se afasta quando ele levanta.
- Câmera sempre andando, com giro; nas passagens rápidas, borrão de movimento.
- Canaleta de madeira e parede aparecem embaixo: são elas que dão profundidade.
- Linha inteira dentro da tela na hora da leitura. Texto importante acima de y = 1600.

## Como fazer
1. Copiar `marketing/natal-giz/` para a pasta de rascunho e montar `fn/`, `at/`, `mac/` (LEIA.md, passos 1 a 4). As 120 vistas do giz e a canaleta não mudam: renderizar uma vez.
2. `quadro2.py`: trocar textos, desenho e tempos (`txt`, `curva`, `arco`, `escreve`).
3. `filme2.py`: câmera (`CH`), frase em serifa (`leg`), objeto 3D (`arvore`) e palavra do enxame (`'2027'`).
4. **Fotos antes do vídeo:** `python3 filme2.py 0 0 p.jpg 0,1,3,...` e olhar uma por uma.
5. Close (`macro.py`): só refazer se mudar o texto atrás dele. São uns 15 min; o resto, uns 15 min em 3 partes ao mesmo tempo.
6. `som2.py`: os tempos dos efeitos acompanham os do vídeo. Alvo perto de -16 LUFS, pico até -2 dB. Sem música embutida: ela entra pela biblioteca do Instagram.
7. Conferir a folha de quadros do vídeo inteiro e, quadro a quadro, a entrada e a saída do close.

## Erros que já aconteceram
- Só o quadro escrevendo parece chapado: sem madeira, close e giz girando, o Pedro percebe que não está igual à referência.
- Letra no escuro some: na cena da árvore, a tinta precisa ficar acesa.
- Anel de texto com uma cópia só mostra letra espelhada na frente: usar duas cópias e apagar a de trás.
- Interpolar a queda do giz deixa borrão quadriculado: nos primeiros 16 quadros do close, repetir em vez de interpolar.
- Depois do close, o giz quebrado não pode reaparecer caindo.
- Frase em serifa em cima da lista: subir a câmera antes de ela entrar.

## Entrega
Só a versão em qualidade máxima, com legenda (até 5 hashtags), sugestão de capa e lembrete de música. Sem voz sintética, não precisa do rótulo por voz; se o Instagram perguntar, é animação 3D feita com ajuda de IA.
