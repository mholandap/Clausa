# Janela 3D (rascunho, 20/12)

Placas de vidro em 3D (three.js) com telas reais do Clausa analisando o contrato fictício do bufê (`exemplos/contrato-bufe-ficticio.pdf`), saindo de uma janela.

- `captura.js`: tira as telas do app em 3x (precisa de `telas/` ao lado).
- `cena.html`: a cena; `window.render(t)` desenha o instante t. Fundo provisório até chegar a gravação da mão do Pedro.
- `previa.js`: renderiza (porta do servidor local, pasta de saída e, opcionalmente, instantes).

Próximo: rastrear a câmera da gravação dele e prender as placas na janela de verdade; som.

## Teste na janela real (20/12)
- `rastreia.py`: homografia quadro a quadro (ORB + RANSAC) a partir de um quadro de referência.
- `cena_teste.html` + `previa2.js`: camada 3D renderizada sobre preto e sobre branco (`#branco`) para tirar a transparência.
- `junta.py`: cola a camada na gravação seguindo o rastreio.
A 1ª gravação tem só ~4 s firmes (quadros 200 a 330); pedido ao Pedro: regravar mais devagar.
