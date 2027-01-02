# Motor do estilo "palitinho" (episódio: caução)
Regras e gosto na skill `/palitinho`. Aqui fica só como rodar.

| Arquivo | Faz |
|---|---|
| `baixa.py` | baixa modelos, texturas e céus do Poly Haven (CC0) para `a/` |
| `base.py` | ajudantes do Blender: material, luz, câmera, render |
| `rua.py` | rua em laço de 54 quadros (renderiza os pares; `meio.py` cria os do meio) |
| `sala.py` | sala do aluguel: `tarde`, `quebrada` ou `manha` |
| `coisas.py` | objetos recortados: `porco` e `saco` |
| `prep.py` | prepara cenários, profundidade e a planta azul em `i/` |
| `voz.py` | casa o mp3 (`orig.mp3`) com o texto e cria `falas.json` e `voz.npy` (precisa de `orig.json`, do Whisper) |
| `som.py` | trilha e efeitos, tudo em código |
| `boneco.js` | personagens: inquilino, dono, operário, mãe; 12 expressões |
| `cena.js` | o filme: cenas, expressões por palavra, câmera, letreiros |
| `foto.js` | `node foto.js f 1,2.5` tira quadros; `node foto.js r 4 0` renderiza 1 de cada 4 |
| `tudo.sh` | junta tudo |

Precisa de Blender 4.5, Node com Playwright, ffmpeg e Python com numpy, scipy e Pillow. Fontes Inter 600, 800 e 900 (`I6.otf`, `I8.otf`, `I9.otf`), Permanent Marker (`P.ttf`) e Patrick Hand (`M.ttf`) ficam na pasta, fora do repositório.

**Fontes da lei (caução):** Lei 8.245/91, art. 22 (deveres do dono), art. 23, III (devolver como recebeu, "salvo as deteriorações decorrentes do seu uso normal") e art. 38, § 2º (caução em dinheiro até 3 meses, em poupança, com o rendimento para o inquilino). A lei não dá prazo em dias para devolver a caução: não inventar.

**Cuidado:** nunca rodar `prep.py` ou `meio.py` com o `foto.js` ligado: a imagem entra pela metade (o saco de dinheiro já sumiu assim).
