# Reel "POV: você viu Avengers: Doomsday" — parede branca (21/12)

Gravação do Pedro (mão na parede branca, câmera parada) + janelas de vidro do Clausa (`../vidro/`).
A gravação NÃO fica no repositório.

- `mao.py`: recorta a mão pela cor da pele (Lab) e acha a ponta do dedo em cada quadro (`tips.json`).
- `render.py`: monta quadro a quadro. Estalo (quadro 48) → janela "Solte o contrato aqui" sai dos dedos;
  mão abre (86) → botões se espalham; dedos abrem (212) → perfil; pinça (240–302) → PDF preso no dedo;
  solta (303) → resultado, alerta da multa, checklist e contagem. Corta 104–133 (mão fora). Cauda com a chamada.
- Vidro levemente escuro (`brilho=-.22`) para a letra branca aparecer em parede clara.
- `trilha.py`: música própria calma (pad + sininhos). `vidro.som.json`: efeitos (kit som-de-cinema), -14 LUFS.
