---
name: palitinho
description: Cria Reel narrado sem rosto no estilo que o Pedro aprovou em 02/01/2027 - boneco de palito desenhado à mão, com expressão forte no rosto, dentro de cenário 3D realista feito no Blender. Use quando ele pedir "naquele estilo", "estilo da obra", "palitinho", "bonequinho com cenário realista", ou um episódio novo do Explica 3D.
---

# /palitinho: desenho à mão em cenário de cinema

Padrão dos vídeos narrados sem rosto desde 02/01/2027. O Pedro, depois do vídeo da obra: "Ficou bem legal, vamos passar a usar aí." Substitui a maquete com bonequinhos do Explica 3D. Código em `marketing/explica-3d/palitinho/` (ver o `LEIA.md`).

## O que ele reprovou, para não repetir
- **Sem gancho:** a caução antiga abria com dois bonecos sorrindo parados por 3,5 s. Ele: "tá me dando preguiça de assistir".
- **Sem expressão:** "tá faltando expressões faciais e mais realismo".
- **Aula:** muita explicação, 57 s num cômodo só.

## Roteiro
- **Uns 25 s** (no máximo 30). Aprovar o texto antes; o Pedro gera a voz no ElevenLabs e manda o mp3.
- **Primeiro quadro já é o conflito**, com os dois rostos visíveis e em movimento (dono fugindo com o saco de dinheiro). Tem que dar para entender sem som.
- Em primeira pessoa, frase curta, uma pessoa contra a outra. Uma virada no meio ("e tem uma parte que ele não me contou").
- Uma coisa útil no final (filma tudo no dia de entrar) e o gancho do próximo episódio.
- Lei só conferida na fonte oficial. Valor inventado leva "(valor de exemplo)". História inventada: dizer que é ficção na legenda. Voz sintética: rótulo de IA.

**Números da caução (02/01, cerca de 1 h no ar):** 1.363 visualizações, 61 curtidas, 13 comentários, 89,5% de não seguidores. Pulos: 24,1%, o menor da série até agora (manga 35,6%, parede 36,1%, dono pode entrar 51,5%). Mas a média assistida foi 9 s de 34, com queda de uns 19% para 11% aos 17 s, quando a dúvida já estava respondida, e nenhum salvamento. Lição: abertura em perseguição funciona; encurtar e guardar uma dúvida aberta até o fim.

## Imagem
- **Cenário:** Blender (Cycles) com modelos e texturas do Poly Haven (CC0). 3 ou 4 lugares por vídeo, com luzes diferentes: rua no fim da tarde, sala, planta azul, noite de festa. Trocar de lugar ou de enquadramento a cada 2 a 4 s.
- **Personagem:** `boneco.js`. Contorno preto grosso que treme (9 desenhos por segundo), cabeça grande, roupa com cor forte, luz do cenário no contorno (fina, senão engole as pernas), sombra no chão.
- **Expressão muda a cada frase**, na palavra certa (listas `EXD` e `EXO` em `cena.js`), dos dois personagens, inclusive de quem está calado. Boca segue as letras da palavra.
- **Rosto sempre livre:** nada passa na frente da cara (nota, papel, etiqueta, nota musical). O objeto da conversa (porta quebrada, parede) também não pode ficar atrás do personagem.
- **Um momento de desenho técnico** (planta azul, com a onda de hexágonos) quando a história "abre por dentro".
- Legenda de uma palavra por vez, amarela nas palavras fortes. Etiqueta curta quando a ideia precisa ficar.
- 1080×1920, 60 quadros por segundo.

## Som
Tudo nosso, em `som.py`: música diferente para cada parte, efeito em cada ação. Conferir −14 LUFS e pico abaixo de −1.

## Cuidados
- Copiar da referência só a linguagem. Nunca desenho, personagem, texto, história ou marca de outro perfil. Sem semelhança com pessoa real.
- Narração em mp3 e modelos baixados não entram no repositório.

## Ordem de trabalho
1. Roteiro aprovado → mp3 → `voz.py` (tempos por palavra).
2. Testar cada cenário pequeno (32%, 12 amostras), olhar, só então renderizar grande em segundo plano.
3. Montar com os cenários provisórios e olhar folhas de quadros de todas as cenas.
4. Som, render final, conferir quadros parados, volume e folha do vídeo inteiro.
5. Entregar vídeo em qualidade máxima, capa e legenda com até 5 hashtags.
