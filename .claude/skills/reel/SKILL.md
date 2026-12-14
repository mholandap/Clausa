---
name: reel
description: Edita ou cria um Reel/vídeo vertical do Clausa ou do perfil do Pedro no padrão que ele aprova (1080×1920, cortes simples, sem silêncio, voz limpa, legendas em serifa reta, câmera estabilizada). Use quando o Pedro pedir para editar vídeo, montar Reel, cortar brutos do Drive, pôr legenda ou estabilizar.
---

# /reel: vídeo no padrão do Pedro

Responda sempre em português do Brasil, simples. Antes de tudo, leia a seção 10 de `marketing/GUIA-DA-MARCA.md` (gosto do Pedro) e as regras do `CLAUDE.md`.

## 1. Entender antes de editar
- Qual a história em 1 frase? Qual o gancho dos primeiros 2 segundos? Tem a voz dele? (Vídeo sem a voz dele rende menos: os melhores posts foram ele falando para a câmera.)
- Referências: olhe a pasta do Drive "0 - Referências" (`1Z3R6faQYulOxUd5hLZnkYVdgJV9ORtot`) e os vídeos passados em `marketing/hyperframes/`. Siga a referência à risca.
- Se o material bruto for fraco (tudo na mão, tremido, sem fala), diga isso ANTES de gastar horas, e sugira regravar com o celular apoiado.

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
- Voz: só `highpass=f=80`; na saída final, `acompressor=threshold=-24dB:ratio=3:attack=10:release=150:makeup=2,loudnorm=I=-11:TP=-1:LRA=7` (14/12: em -14 LUFS ele achou o áudio baixo). **Não usar `afftdn` nem `agate`** (14/12: o redutor de ruído tirava ~7 dB dos agudos de 3 a 12 kHz e deixava a voz "abafada esquisita"; o portão cortava o fim das palavras). O celular dele já grava limpo. Só usar redução de ruído se houver chiado de verdade, bem leve (nr ≤ 6), e comparar o espectro antes/depois.
- Música só própria (`marketing/anuncio-tela/musica.py`), leve e contínua. Música de terceiros só pela biblioteca do Instagram, no celular dele.
- Voz sintética (ElevenLabs) → avisar para marcar o rótulo de IA no post.

- Ruído: nunca filtrar a voz. Para tirar ruído, abaixar só as pausas (sem fala, guardando 60 ms antes e 250 ms depois de cada som) uns 15 dB. Tomadas gravadas em outro dia vêm mais baixas: igualar o volume (o Pedro prefere o final um pouco mais alto).
- Velocidade aprovada (14/12): fala 0,95 e depois tudo mais 2% (`VEL=0.98` no render.js + `atempo=0.98`).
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
