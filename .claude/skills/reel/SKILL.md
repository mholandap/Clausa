---
name: reel
description: Edita ou cria um Reel/vídeo vertical do Clausa ou do perfil do Pedro no padrão que ele aprova (1080×1920, cortes simples, sem silêncio, voz limpa, legendas em serifa reta, câmera estabilizada). Use quando o Pedro pedir para editar vídeo, montar Reel, cortar brutos do Drive, pôr legenda ou estabilizar.
---

# /reel: vídeo no padrão do Pedro

Responda sempre em português do Brasil, simples. Roteiro, legenda e texto na tela passam pela skill `/voz`. Antes de tudo, leia a seção 10 de `marketing/GUIA-DA-MARCA.md` (gosto do Pedro) e as regras do `CLAUDE.md`.

## 1. Entender antes de editar
- Qual a história em 1 frase? Qual o gancho dos primeiros 2 segundos? Tem a voz dele? (Vídeo sem a voz dele rende menos: os melhores posts foram ele falando para a câmera.)
- Referências: olhe a pasta do Drive "0 - Referências" (`1Z3R6faQYulOxUd5hLZnkYVdgJV9ORtot`) e os vídeos passados em `marketing/hyperframes/`. Siga a referência à risca.
- Se o material bruto for fraco (tudo na mão, tremido, sem fala), diga isso ANTES de gastar horas, e sugira regravar com o celular apoiado.

## 1a. FORMATO PADRÃO desde 24/12: rosto real + mundo preto (o Pedro: "a partir de hoje a gente usa essa referência"; ao ver o #3 pronto: "lindo, perfeito, use sempre esse formato nas edições")
Referência: Reel "episódio 1, fitness" do @gabeberaldo, mandado pelo Pedro. Copiar o jeito de editar, nunca os objetos, textos ou a trilha dele. Primeiro uso: `marketing/vai-assinar/03-carro-usado.md`.
- **Estrutura:** abertura com o Pedro entrando perto da câmera e o nome do episódio, 1 s de amostra do que vem, rosto contando o problema, mergulho no mundo preto (a melhor parte, uns 50% do vídeo), volta ao rosto, final que emenda no começo. Alvo: 30 s (a referência passa de 1 min; a nossa não).
- **Rosto:** no cenário REAL dele, sem trocar o fundo. Segura um objeto do tema na mão, como se fosse microfone. Aproximação rápida com borrão quando ele muda de ideia.
- **Letra sobre o rosto:** na altura do peito, alinhada à esquerda, em 3 pesos na mesma frase: fina para as palavras de ligação, grossa e grande para a palavra-chave, serifa itálica para o tom. Cada palavra nasce de uma barra branca que abre e vira texto. A frase vai se montando em 2 ou 3 linhas.
- **Tela dividida:** cartão claro em cima (lista marcando, calendário enchendo, tela real do app), ele embaixo. O cartão cresce, endireita e vira a tela preta: é a passagem para o mundo 3D.
- **Mundo preto:** letra grossa, condensada, inclinada e em maiúsculas, em marfim, com a palavra que importa em dourado aceso; entra e sai com borrão horizontal. Objetos 3D com luz de recorte, sempre em movimento. Nada some: a peça vira partículas e as partículas viram a próxima peça. Números de painel digital mudando. Grade fina no chão. Última frase enche a tela e inverte para fundo claro num piscar.
- **Cores:** as nossas (marinho quase preto, marfim, dourado aceso). Nada do verde neon dele nem laranja.
- **Som:** cada entrada de letra, impacto e partícula com seu efeito.
- **Continua valendo da série "Vai assinar?":** história, humor, verdade, legenda e reprovados (abaixo). A escolha é visual; a legenda no tempo da palavra e só corte simples entre falas continuam.
- **Entrada do personagem (aprovada no #3):** no nome dele (uns 0,4 s), corte seco de 1 s para o mundo preto: a pessoa recortada em foto livre, contorno e luz dourados por trás, nome gigante inclinado no peito, batida e som do tema; volta para o rosto na frase seguinte. Foto só com licença conferida na página do autor (o Flickr serve quando o Wikimedia limita) e crédito na legenda, com "Sem vínculo com o ator ou com o filme". Pôster e cena de filme não entram, mesmo que ele peça ou que o site diga "grátis": oferecer a foto livre na hora.
- **O que muda a cada episódio:** personagem, objeto 3D do tema, som do tema e as 3 palavras do contrato. **O que fica:** estrutura, letras, partículas, cores, 25 a 30 s, 60 quadros. Partir de `marketing/vai-assinar/montagem-03/`.
- **Gravação:** nas partes do mundo preto só entra a voz, então ele pode ler; no começo, no problema e no final ele olha para a câmera. O bruto do #3 em 720p serviu.
- **Algo para levar (25/12, estudo do Reel do @wilmacedo.ai e dos nossos 14):** o dele tinha 2.495 salvamentos; os nossos 14 somam 53. Todo episódio entrega uma coisa pronta para usar (mensagem para copiar, lista, pergunta para fazer), avisada na fala e colocada na legenda. Também dizer cedo que é uma série e, no fim da legenda, qual é o próximo episódio e o motivo para seguir. Legenda sem prometer o que o vídeo não mostra.
- **Primeiros 3 segundos:** 46% passaram direto no Reel do pai (o melhor), 52% no #1 e 56% no #2. Meta: ficar abaixo de 46%. Conflito na primeira frase e nome do episódio na tela antes de 3 s.
- **Avaliar com número:** comparar curtidas, retenção e salvamentos com o #1 (Academia) antes de mudar de novo.

## 1a-2. Formato anterior: "Vai assinar?" #1 e #2 (22 a 24/12); as regras de história e humor continuam valendo
Reel "Academia" (22/12, à noite): quase 100 curtidas e 3.100 visualizações na primeira noite, segundo ele. Código em `marketing/filme-academia/montagem/` (tl2.py = tempos, monta3.py = imagem, som3.py = som, junta3.sh = render) e objetos prontos em `marketing/filme-academia/objetos/png3d/` (webp transparente, 25 quadros de giro; converter para png em `~/b3d/obj/`).
- **História:** situação que todo mundo viveu, contada em 3 tempos, piada visual, virada ("tava escrito, você que não viu"), 3 palavras para procurar no contrato, final que emenda no começo. ~27 s.
- **Imagem:** Pedro na câmera com a parede escurecida; título grande em degradê ATRÁS da cabeça; objetos 3D flutuando sobre o que ele fala, nunca na frente do rosto; tela dividida (objeto em cima, ele num cartão arredondado embaixo); páginas claras e uma escura; contrato com marca-texto; cartão real do app. Troca a cada 1 ou 2 s, só corte simples, 60 quadros.
- **Assunto forte + pitada de humor (pedido do Pedro em 23/12, vale para Reel, carrossel e legenda):** abrir com uma referência que todo brasileiro conhece e virar para o contrato ("O Seu Madruga devia 14 meses de aluguel. Você não é o Seu Madruga."). 1 piada no gancho, 1 no meio no máximo, e a mesma piada invertida no final. A lei continua certa e com fonte; não rir de quem foi prejudicado; piada não vira conselho errado. Personagem com dono: só o nome na fala, com objetos nossos na tela.
- **Convidado famoso:** um personagem que vira piada e VOLTA (Rocky comemora, cai no sofá, levanta). Só foto livre (Wikimedia, CC BY ou domínio público, com crédito na legenda); cena de filme não.
- **Legenda:** 1 a 3 palavras, Inter Display Bold, no tempo da fala. **Fala:** velocidade 0,94 (1,06 ele achou rápido).
- **Reprovado:** recortar o Pedro dentro de cenário 3D; áudio de WhatsApp colado (mesmo com eco); fala regravada em outra sala. Fala que faltar vira texto na tela. Gravar tudo de uma vez, incluindo o final.
- Roteiros da série em `marketing/vai-assinar/`.

## 1b. Formato "painéis" (aprovado em 20/12: "ficou bem melhor")
Padrão para Reel com o Pedro falando e uma história em etapas. Modelo pronto: `marketing/hyperframes/reel-critica-2/` (index.html + tempo.js + render.js + sfx.py).
- Metade de baixo: o Pedro (recorte 1080×900 do take vertical). Metade de cima: um fundo marinho contínuo com 4 painéis numerados ("01 …" em dourado + título em marfim), ligados por linhas douradas que brilham.
- A câmera anda de um painel ao outro (desfoque de movimento curto). Começa com os 4 painéis vazios e termina com os 4 cheios juntos.
- Cada painel enche no momento da palavra (tempos do Whisper com `word_timestamps`): print real do app, mensagem com nome desfocado e trecho grifado, árvore de pastas, balança ligada a itens, carimbo.
- Legenda: uma palavra por vez, branca, Source Serif 4, entre os painéis e o rosto.
- Fala que faltou gravar vira 2–3 s de texto na tela (Cormorant dourado + Source Serif marfim) enquanto o painel anima.
- Antes de pedir regravação, procurar no Drive "1 - Brutos" se ele já gravou (em 20/12 ele já tinha gravado tudo na véspera).

## 2. Baixar os brutos
- Pasta "1 - Brutos": `1G_0V0XSEMpmyRWLCPgagB7U5UGKySDHr`. Listar: `curl -sL "https://drive.google.com/embeddedfolderview?id=PASTA"` e extrair `id="entry-..."` + `flip-entry-title">NOME<`.
- Baixar: `https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t`, cada um numa pasta nova do scratchpad. Arquivo com 0 byte = upload falhou: avise o Pedro.
- Brutos e fotos pessoais NUNCA vão para o repositório (é público).
- Faça folhas de contato (`ffmpeg -vf "fps=2,scale=-1:200,tile=..."`) e olhe antes de escolher.

## 3. Cortar
- Só a cena acontecendo: corte a preparação no começo e o fim parado de cada vídeo. **Não corte as pausas dentro da mesma fala** (pedido do Pedro em 14/12: "não precisa cortar nada, a não ser de um vídeo pro outro"); corte ruído ou erro só se ele pedir. Cortes simples, sem transição entre falas.
- Espinha: `marketing/ferramentas/espinha.py` (segue a espinha pelo molde dela e preenche com a pele ao redor). Conferir numa folha de recortes antes de renderizar.
- Pele: ele gosta de uma suavizada leve no rosto: `python3 -I marketing/ferramentas/pele.py quadros saida` (força 0.7, só no rosto, mantém textura). Nada de efeito "plástico".
- Ritmo: no Reel do advogado (14/12) ele pediu a fala 5% mais lenta (`setpts=PTS/0.95`, `atempo=0.95`) e a imagem 5% mais afastada (vidstab `optzoom=0:zoom=5.6:crop=keep`). Palavrão: esconder na legenda ("p***a").
- Descarte takes constrangedores (ex.: abaixando de costas) e qualquer coisa que exponha terceiros.
- Dados de terceiros (nomes, fotos, mensagens): desfocar (`gblur` forte, sigma ≥ 19, e conferir em tamanho real que não dá para ler), a não ser que a pessoa tenha autorizado expressamente.

## 4. Estabilizar (o Pedro odeia tremido)
- Formato: `scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1`.
- Padrão: vidstab em 2 passadas, `vidstabdetect=shakiness=10:accuracy=15:stepsize=4` e `vidstabtransform=smoothing=90:optzoom=1:zoom=2:interpol=bicubic,unsharp=5:5:0.5`. Acompanha bem de leve, sem "ir atrás do rosto".
- Cena difícil (pessoa se mexendo na frente): `python3 -I marketing/ferramentas/estabilizar.py entrada saida 0` (trava pelo fundo; junte o áudio depois). Em tela clara sem textura ele pode errar: aí use vidstab e/ou escolha um trecho sem tranco.
- `tripod=1` do vidstab piorou cenas com gente se mexendo: evite.
- MEÇA o tremido que sobrou (vidstabdetect + `vidstabtransform=relative=1:debug=1`, ler `global_motions.trf`): média < 1 px por quadro é firme. Diga os números ao Pedro.
- Nunca acelerar cena tremida (aumenta o tremido). Abertura: cortes rápidos em velocidade normal.
- Não escurecer o dia para fingir noite (reprovado).

## 5. Áudio
- Voz: só `highpass=f=80`, e na saída `loudnorm=I=-13:TP=-1.5`. Nada além disso (15/12: compressor deixou "gritada, de palco"; o redutor de respiração `marketing/ferramentas/respira.py` deixou "engolida". Aprovado foi o tratamento mínimo da v3). Tomadas de outro dia: só ganho fixo para igualar o volume.
- Música só própria (`marketing/anuncio-tela/musica.py`), leve e contínua. Música de terceiros só pela biblioteca do Instagram, no celular dele.
- Voz sintética (ElevenLabs) → avisar para marcar o rótulo de IA no post.

- Ruído/respiração: só se ele pedir, e mostrar antes/depois. Abaixar pausas tende a "engolir" o fim das palavras.
- Velocidade: fala 0,95 e pronto. Mais lento que isso (testado 0,95×0,98 em 14/12) deixou a voz arrastada.
- Nunca congelar a imagem no fim (14/12: "você me travou do nada"). Quando a fala acaba, a tela preta entra logo depois.

## 6. Legendas
- Source Serif 4, peso 600, branca, ~64 px (título de abertura ~116 px, peso 700, no centro), frases curtas inteiras, entram/saem em 0,12 s.
- Sombra curta só (`0 2px 3px rgba(0,0,0,.5)`). SEM aura, SEM itálico, SEM dourado em fundo claro, SEM relógio, SEM laranja.
- Posição padrão ~y 1370 de 1920; se o fundo ali for claro, desça para a parte escura ou escureça só o trecho (ex.: `drawbox ... black@0.45` na abertura).
- Render: HTML transparente + Playwright (`screenshot({omitBackground:true})`, 30 fps), script temporário em `tests/` e apagado no fim; depois `overlay` no ffmpeg.
- Só verdade nas legendas: nada de número, cliente ou "com IA" inventado.

## 7. Entregar
- Saída: `libx264 -crf 12 -preset slow`, `aac 256k`, `+faststart`. Só a versão em qualidade máxima.
- Antes de enviar, olhe quadros-chave em tamanho real (legibilidade, desfoque, nada constrangedor).
- Envie com SendUserFile e diga em lista curta: o que mudou, o que falta e o que depende dele (ex.: regravar uma cena, autorização de alguém).
- Aprendeu algo novo sobre o gosto dele? Atualize a seção 10 do `GUIA-DA-MARCA.md` e esta skill.

## Aprovado em 19/12: estilo da ref 1 (Reel "30 dias" remontado)
- O Pedro achou "bem melhor, mais suave, mais profissional". Receita em `marketing/hyperframes/reel-30dias-ref1/LEIA.md`.
- Fluxo: medir a referência com a `clonar-estilo` (pack do Matheus Gobbi, fora do repositório) → base com zoom e cor casados → recorte da pessoa → camadas no HyperFrames (palavra atrás da cabeça, cartões marinho/marfim) → `comparar.py` contra a referência.
- Nunca desacelerar a fala (0,95 repetia quadro e dava "travadinha"); cortar pausas na velocidade 1.
