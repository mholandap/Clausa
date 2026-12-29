# Explica 3D #3: a manga do vizinho (47,7 s)
Uma pergunta só; a resposta fica guardada para o fim (o #1 perdeu gente quando a história pareceu resolvida). Mesmos bonecos e mesma linguagem do #2.

| # | Fala | Cena | Selo |
|---|---|---|---|
| 1 | A manga do vizinho caiu no seu quintal. Pode comer? Ou é furto? | Manga cai e rola até o pé do boneco; ele olha para os lados | É SUA OU É DELE? |
| 2 | Calma. Primeiro, a que ainda está no galho. O galho passou pro seu lado, a manga tá na altura da sua mão. Só que essa não é sua. | Galho por cima do muro; ele estica a mão, vizinho aparece atrás do muro e ele disfarça | NO GALHO: DELE |
| 3 | Aí você tem uma ideia: dar uma sacudidinha. Nem vem. A lei fala em fruta caída. Derrubar não é cair. | Boneco sacode o galho com um cabo de vassoura; chove manga na cabeça dele | DERRUBAR NÃO VALE |
| 4 | Só que de noite venta forte. De manhã, tem trinta mangas no seu chão. E o vizinho no portão, com um balde, querendo todas de volta. | Noite azul, vento, mangas caindo; corte para a manhã com o chão cheio e o vizinho de balde | 30 MANGAS |
| 5 | E aí, de quem são? Suas. Caiu sozinha no seu terreno, é sua. Tá no Código Civil. | Pausa nos dois rostos; as mangas acendem uma a uma do lado dele | CAIU, É SUA |
| 6 | O vizinho que volte com o balde vazio. Ou que aceite um suco. | Os dois sentados no muro, cada um com um copo | (sem selo) |
| 7 | E se você mora de aluguel: o dono pode entrar na sua casa sem avisar? Comenta "aluguel" e me segue, que é o próximo. | Chave gira na porta pelo lado de fora; boneco no sofá arregala os olhos | PODE ENTRAR? |

## Como montar
Código em `03-manga/` (22 planos sobre o cenário do #2). A narração (`v1.mp3`, uma parte só) fica fora do repositório; transcrever com tempo por palavra em `v1.json` (`[[início, fim, "palavra"]]`) e ligar `node_modules` da pasta de cima. Os tempos da cena já são os da voz. Ordem: `tempo.py`, `som.py`, `mix.sh`, `tudo.sh`.

## Fontes (Código Civil, lido em 29/12/2026 no Planalto e na Câmara, mesmo texto)
- Art. 1.284: "Os frutos caídos de árvore do terreno vizinho pertencem ao dono do solo onde caíram, se este for de propriedade particular."
- Falas 2 e 3: a lei só dá ao vizinho o fruto CAÍDO. Que a fruta no galho segue do dono da árvore, e que não vale sacudir, é a leitura comum do artigo, não uma frase dele.
- Se a árvore nasce bem na linha da divisa, presume-se dos dois (art. 1.282): por isso o tronco fica inteiro do lado do vizinho no cenário.
- Fora da fala: raízes e galhos que invadem podem ser cortados até a linha da divisa pelo dono do terreno invadido (art. 1.283); regra ambiental da cidade pode exigir autorização.
- Fruta caída na rua não entra nessa regra.

## Próximo
Aluguel: "o dono pode entrar na sua casa sem avisar?". ANTES de escrever, conferir no Planalto a Lei 8.245/91, arts. 22 e 23.
