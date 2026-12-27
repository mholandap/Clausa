# Explica 3D #1: Você construiu a casa no lote errado (~75 s)

Situação: roteiro refeito em 27/12/2026 no estilo da referência do Pedro, esperando o ok dele. Sem data. Só publica com o "pode publicar".
Formato: vertical 1080×1920, serve para Shorts e Reels.
O que copiar da referência (ritmo, não os desenhos): maquete 3D vista de cima, câmera que nunca para, obra se montando sozinha, etiqueta em cima com a ideia, legenda de 2 a 4 palavras com uma em amarelo, um exemplo com números, uma dica prática e o final que emenda no começo.
Nosso: dois bonequinhos (você, de capacete; o vizinho, de chapéu e bigode) e a virada da lei.

| Fala | O que aparece | Etiqueta |
|---|---|---|
| Você construiu a casa no lote errado. De quem ela é? | Tijolos caindo no lugar, reboco, telhado; você comemora | LOTE ERRADO |
| O seu terreno era esse aqui. E a casa tá no do vizinho. | Câmera sobe; um lote acende em amarelo, o outro em vermelho | SEU LOTE / LOTE DO VIZINHO |
| Pela regra, a casa é dele. Parede, telhado, tudo. | O vizinho entra andando e acena da porta; você põe a mão na cabeça | REGRA: É DO VIZINHO |
| Só que, se você achava de verdade que o terreno era seu, ele tem que te indenizar. | Moedas saem do vizinho para você | BOA-FÉ: TEM INDENIZAÇÃO |
| Agora olha a virada. O terreno vale cinquenta mil. A casa, duzentos. | Casa e terreno se separam e sobem numa balança | R$ 50 MIL × R$ 200 MIL |
| Se a casa vale muito mais que o terreno, quem fica com o terreno é você. Não é de graça: você indeniza o vizinho. | A cerca muda de cor; as moedas voltam | O TERRENO É SEU |
| Mas não tenta fazer de propósito. Se você sabia, perde a casa e não recebe nada. | A casa desmonta tijolo por tijolo | DE PROPÓSITO: PERDE TUDO |
| E se o vizinho também sabia, viu a obra inteira e ficou quieto? Aí ele fica com a casa, mas paga o valor dela. | Vizinho no muro, tomando café, enquanto a casa sobe | VIU E FICOU QUIETO: PAGA |
| Dica de ouro. Antes do primeiro tijolo: pega a matrícula no cartório, confere o número do lote e chama um topógrafo. | Papel, placa do lote e estacas com linha marcando o chão | 1, 2, 3 |
| E o muro que entrou meio metro no vizinho? Comenta "muro" que eu conto no próximo. | Zoom num muro torto; emenda no primeiro tijolo | E O MURO? |

## Voz
A voz clonada foi reprovada pelo Pedro em 17/12: não usar. Ele grava, ou ElevenLabs (com rótulo de IA).
Para encaixar a voz: medir quando começa cada uma das 10 falas e pôr esses tempos, mais o fim, em `window.VOZ` antes do módulo de `cena.html`. A imagem e a legenda se ajustam por bloco; `som.py` precisa dos mesmos tempos.

## Legenda (rascunho)
Antes de construir: 1) matrícula atualizada no Registro de Imóveis; 2) lote, quadra e medidas do contrato iguais aos da matrícula; 3) topógrafo marcando o terreno.
Salva pra antes da obra. Valores de exemplo. Cada caso tem detalhes: procure um advogado.
Fonte: Código Civil, arts. 1.255 e 1.256.

## Próximo da série
"O muro entrou no terreno do vizinho": até 5% e mais de 5% (arts. 1.258 e 1.259).

## Fontes (Código Civil, lido no Planalto em 27/12/2026; nenhum destes artigos consta como alterado ou revogado)
https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm
- Perde a construção; de boa-fé, tem indenização: art. 1.255.
- Construção que vale consideravelmente mais que o terreno: art. 1.255, parágrafo único (exige boa-fé; indenização fixada pelo juiz, se não houver acordo).
- De propósito: a indenização do art. 1.255 é só para quem agiu de boa-fé.
- Dono que viu e não reclamou: art. 1.256 e parágrafo único. Vale quando os dois estão de má-fé; a do dono é presumida se a obra foi feita na presença dele, sem oposição.
- Invasão de até um vigésimo (5%): art. 1.258, para obra feita em parte no terreno próprio. Atenção: até 5%, mesmo de má-fé, o parágrafo único tem uma exceção (paga dez vezes as perdas e danos). Fica fora da fala; vai na descrição.
- Mais de 5%: art. 1.259. De má-fé, demole e paga em dobro. De boa-fé, fica com o pedaço e indeniza.
- O que é boa-fé: art. 1.201. Dono é quem está no registro: art. 1.245, § 1º.
