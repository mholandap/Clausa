# Montagem do "Vai assinar?" #3: Carro usado (25,6 s, 60 quadros)
Primeiro Reel no visual padrão de 24/12 (rosto real + mundo preto).
- `tl.py` cortes da fala · `voz.py` voz limpa · `monta5.py` imagem (letra com barra branca, letra inclinada com borrão, partículas, velocímetro, largada) · `som5.py` efeitos feitos em código (motor incluído).
- `cena.py` carro no Blender (A: faróis acendendo; B: arrancada), 30 quadros/s a 70%, uns 45 min em 4 núcleos; `nuvem.py` pontos do carro para as partículas, na mesma câmera.
- Carro: "Car Concept" (Khronos glTF-Sample-Assets), CC BY 4.0, sem os logotipos. O crédito vai na legenda.
- Fontes: Barlow Condensed, Instrument Serif, DSEG7 (npm, livres) e Inter Display.
- Pedro leu no computador as três partes técnicas: ali só entra a voz.
- Lições: esconder da câmera as placas de luz (`visible_camera`); quadros com luz piscando não passam pelo fluxo óptico; inversão de cor só em marfim e marinho; deslocar o rosto com borda repetida, nunca espelhada (aparece outra cabeça).
- Vídeo bruto e modelo 3D ficam fora do repositório.
- "Toretto" (0,4 a 1,4 s): foto real do ator na Comic-Con de 2013, de Gage Skidmore, [CC BY-SA 2.0](https://www.flickr.com/photos/gageskidmore/9347087083/), fundo trocado e cor ajustada (`recorte-foto.py`). Crédito obrigatório na legenda. O Pedro escolheu a foto do ator; pôster e cena do filme (Universal) ficaram de fora por não terem licença.
