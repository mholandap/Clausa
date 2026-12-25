# Reel de Natal: "Querido Papai Noel" (25/12/2026)

Quadro de giz em 3D, sem gravação e sem voz. Feito a partir de uma referência que o Pedro mandou (giz que escreve sozinho num quadro, com luz de janela). 26 s, 1080×1920, 60 quadros por segundo; o fim emenda no começo.

**Texto:** Querido Papai Noel, esse ano eu fui bonzinho. Só assinei uns contratos **sem ler.** · Lista do Papai Noel: foi bonzinho (ok), comeu uva passa (ok), leu o contrato (X) · "Ele confere a lista duas vezes. Você, nem uma." · árvore feita de cláusulas · **Em 2027, leia antes de assinar.**

## Como refazer
1. Fontes (livres, licença OFL, pelo npm `@fontsource`): Nothing You Could Do, Kalam e Instrument Serif itálica, em `fn/`.
2. `blender -b -P giz.py -- b giz/` e `-- o giz/`: o giz branco e o dourado.
3. `python3 quadro.py`: escreve o quadro inteiro (cada pixel guarda o instante em que é riscado).
4. `python3 filme.py 0 0 fotos.jpg 1,5,12` para conferir; `python3 filme.py 0 1560 saida.mp4` para renderizar (dividir em 4 partes).
5. `python3 som.py 15.5`: som do giz, que segue a velocidade real do traço. Sem música: ela entra pela biblioteca do Instagram.

Serve de base para outros posts escritos no quadro: trocar os textos e os tempos em `quadro.py` e a câmera (`CH`) em `filme.py`.
