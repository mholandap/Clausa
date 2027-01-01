# Reel de Natal: "Querido Papai Noel" (25/12/2026)

Quadro de giz em 3D, sem gravação e sem voz. Feito a partir de uma referência que o Pedro mandou (giz que escreve sozinho num quadro, com luz de janela). 27 s, 1080×1920, 60 quadros por segundo; o fim emenda no começo.

**Texto:** Querido Papai Noel, esse ano eu fui bonzinho. Só assinei uns contratos **sem ler.** · Lista do Papai Noel: foi bonzinho (ok), comeu uva passa (ok), leu o contrato (X) · "Ele confere a lista duas vezes. Você, nem uma." · árvore feita de cláusulas · **2027** montado por centenas de gizes · **leia antes de assinar.**

## Como refazer
1. Fontes (livres, OFL, pelo npm `@fontsource`): Nothing You Could Do, Kalam e Instrument Serif itálica, em `fn/`. Criar as pastas `at/` e `mac/`.
2. `blender -b -P atlas.py -- b at/ 0` e `... 1`: o giz visto de 120 ângulos (é o que deixa ele girar livre no ar; o dourado é o mesmo, tingido).
3. `python3 quadro2.py`: escreve o quadro inteiro (cada pixel guarda o instante em que é riscado).
4. Recortar o "sem ler." do quadro em `mac/quadro.png`; `blender -b -P macro.py -- faixa mac/faixa.png` (canaleta de madeira) e `... -- 0,51,1 mac/ mac/quadro.png` (close do giz quebrado caindo, ~17 s por quadro).
5. `python3 filme2.py 0 0 fotos.jpg 1,5,12` para conferir; `python3 filme2.py F0 F1 parte.mp4` para renderizar.
6. Montagem: quadros 0 a 416, o close (102 quadros; os 32 primeiros sem interpolação, senão a queda borra), depois 437 a 1559.
7. `python3 som2.py 15`: som do giz pela velocidade real do traço, batidas do enxame e da queda. Sem música: entra pela biblioteca do Instagram.

## O que aprendi
- "Igual à referência" pede sala com profundidade (madeira, parede), giz girando com sombra e um plano de perto; só o quadro escrevendo parece chapado.
- Pedaço caindo que reaparece depois do close quebra a continuidade: conferir sempre a volta do corte.

## Versão final
`filme3.py`, `som3.py` e `ritmo.py` são a última versão (a que foi entregue): mesma ordem de passos, trocando `filme2.py` por `filme3.py` e `som2.py` por `som3.py`.
