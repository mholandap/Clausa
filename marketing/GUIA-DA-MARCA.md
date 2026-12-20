# Clausa — guia da marca e de edição

Referência para qualquer pessoa (ou sessão do Claude) que for criar conteúdo, vídeo ou tela do Clausa.

## 1. Quem fala
- **Perfil @pedrom.holanda (Instagram) e LinkedIn do Pedro:** perfil de **fundador**. Quem fala é o Pedro, em primeira pessoa, construindo o Clausa em público. O Clausa aparece como "o que eu estou construindo", não como autor.
- **Perfil @clausa (futuro):** voz da marca: produto, novidades, dicas em tom institucional, anúncios pagos.
- **Mistura de conteúdo no perfil do fundador:** ~metade dicas de contrato, ~um terço bastidores, o resto produto.

## 2. Regras que nunca mudam
1. **Só o que é verdade.** Hoje o teste grátis funciona por **regras**, não por IA. Não escrever "com IA" até a IA estar no ar. Sem números, clientes ou depoimentos inventados.
2. **A decisão é sempre do advogado/da pessoa.** O Clausa aponta, não substitui.
3. **Conteúdo jurídico correto.** Se citar lei, citar o artigo (ex.: art. 413 do Código Civil para redução de multa).
4. **Privacidade:** nunca mostrar nome, rosto ou voz de terceiros (ex.: advogado numa chamada) sem autorização.
5. **Música e imagens só com licença para uso comercial.** As trilhas atuais são sintetizadas do zero.
6. **Voz sintética (ElevenLabs etc.):** marcar "conteúdo gerado por IA" no Instagram. Plano grátis do ElevenLabs não permite uso comercial.
7. **Publicação:** posts novos só saem com o **aval do Pedro**. Mudanças no site/app podem ser publicadas direto (e depois relatadas).

## 3. Cores (paleta "marinho e dourado", desde 09/12/2026)

Escolhida pelo Pedro em 09/12: mais nobre e sóbria, com cara de escritório tradicional. Substitui o grafite + laranja.

| Uso | Nome | Hex |
|---|---|---|
| Fundo principal (escuro) | Marinho profundo | `#0A1322` |
| Painéis | Marinho | `#0C1626` |
| Cartões | Marinho claro | `#111D31` / `#16243B` |
| Bordas | Linha | `#22314A` |
| Texto principal | Marfim | `#EEE9DF` |
| Texto secundário | Cinza azulado | `#9AA3B2` |
| **Destaque / marca** | **Dourado Clausa** | **`#C9B183`** |
| Botões / dourado profundo | Selo | `#B9A27A` |
| Dourado sobre fundo branco (relatórios, proposta) | Dourado escuro | `#8C6F3E` |
| Risco alto | Vermelho | `#F0625A` |
| Atenção | Amarelo | `#E0B65C` |
| Sem alerta | Verde | `#5FB58C` |

Tema claro do site: fundo `#F4F1EA`, texto `#0E1A2E`, dourado `#8C6F3E`.

**Texto sobre dourado:** marinho `#0A1322`, nunca branco.
Nada de brilho laranja; o fundo pode ter um degradê muito suave de marinho (`#0A1322` → `#16253D`).

## 4. Tipografia (todas gratuitas, Google Fonts, licença OFL)
- **Títulos e nome da marca:** **Cormorant Garamond** (600/700; itálico 500/600 para a segunda linha de destaque), números alinhados (`font-variant-numeric: lining-nums`).
- **Interface e texto:** **Inter** (400–600) e **Inter Tight** (700) em títulos pequenos de cartões e botões.
- **Rótulos pequenos:** Inter 600 em caixa alta com espaçamento largo (.2–.34em), em dourado.
- **Imagens do site:** capturas reais do app (`img/`), em moldura de navegador e celular. Nada de banco de imagens genérico.
- Combinação proibida continua: serifa + **laranja** + brilho escuro (lembra o Claude). Serifa + dourado + marinho é a identidade nova.
- Links: https://fonts.google.com/specimen/Cormorant+Garamond · https://fonts.google.com/specimen/Inter

## 5. Logo
- Símbolo: **balança** com haste fina, bolinha no topo, travessão reto com as pontas descendo, pratos em arco raso e base curta. Traço **dourado** `#C9B183`, pontas arredondadas.
- Ícone de app: o símbolo dourado sobre marinho (`#0A1322`, com um leve clarão `#16253D` no centro). É o `favicon.png` e os ícones em `img/icones/`.
- Nome escrito: **Clausa** em Cormorant Garamond 600 (C maiúsculo, resto minúsculo).
- Não esticar, não trocar a cor do símbolo, não pôr sombra.
- Peças de referência da paleta nova: capa do LinkedIn e imagem dos relatórios (09/12).

## 6. Estilo dos vídeos
- **Formato:** 1080×1920, 9:16. Reels de 15–35 s. Volume em −14 LUFS.
- **Gancho nos primeiros 2 s:** um problema real em uma frase.
- **Legendas:** caixa grafite translúcida (`rgba(11,11,12,.72)`, cantos 22px), Inter Tight 900, palavra-chave em bloco laranja; palavras entram uma a uma. Ficam na **parte de baixo** (não cobrir rosto), respeitando ~340px livres no rodapé (interface do Instagram) e ~250px no topo.
- **Hora na tela (série de bastidores):** pílula grafite com ponto laranja + `17:20`.
- **Barra de progresso** laranja fina no topo.
- **Tratamento de cor (ffmpeg):**
  `hqdn3d=1.5:1.5:6:6, eq=contrast=1.08:saturation=1.10:gamma=1.06, colorbalance=rs=-0.02:bs=0.02:rh=0.035:bh=-0.03, unsharp=5:5:0.55, vignette=PI/5`
  → menos ruído, contraste e cor um pouco mais vivos, calor leve na pele, nitidez e vinheta suaves.
- **Planos 3:4:** imagem inteira centralizada + fundo desfocado (não esticar).
- **Trilha:** lo-fi suave (~88 BPM), whoosh leve nos cortes, som ambiente real quando houver.
- **Final:** chamada clara ("Segue pra acompanhar", "Teste grátis", endereço do site).

## 7. Séries
- **"Uma tarde/Um dia construindo o Clausa":** clipes reais do dia (café, trabalho, testes), hora na tela, tudo verdadeiro. Rosto opcional; ângulos de lado/por trás.
- **Dicas de contrato** (ex.: "3 palavras perigosas", carrossel "Renovação automática"): animação no visual da marca + locução.
- **Produto:** o app funcionando.

## 8. Como gravar (para o Pedro)
- Celular apoiado, **na vertical**, lente limpa, luz de frente ou de lado.
- Clipes de 10–15 s (eu corto); blocos longos em time-lapse.
- No WhatsApp, enviar **como documento** (sem compressão) — ou subir no Drive em `1 - Brutos/AAAA-MM-DD`.

## 9. Endereços
- Site: https://mholandap.github.io/Clausa/ (C maiúsculo)
- App: https://mholandap.github.io/Clausa/app.html
- Instagram: @pedrom.holanda · Metricool: marca 8184609 (fuso America/Sao_Paulo)
- Arquivos de vídeo e fontes de edição: `marketing/` neste repositório

## 10. Gosto do Pedro (filtro para qualquer peça nova)

Aprendido com as aprovações e reprovações dele. Antes de mostrar qualquer vídeo, conferir esta lista.

**Formato**
- Reels e vídeos para celular são feitos **direto na vertical (1080×1920)**, ocupando a tela inteira. Nunca encaixar um vídeo horizontal com fundo vazio em volta.
- Nada de espaço vazio sobrando na tela.

**Visual**
- Sem "cara de Claude": nada de título em serifa + laranja + brilho escuro. Desde 09/12 a marca é marinho + dourado + marfim, com títulos em Cormorant Garamond ("mais nobre e refinado").
- Sem estilo "papel bege". Preferiu a versão escura e limpa.
- Pessoa, cabelo e celular **sempre nítidos**: nada de desfocado, opaco ou transparente.
- Texto principal **centralizado** quando é a frase de abertura. Texto gigante no canto inferior esquerdo funciona nas cenas seguintes.
- Nada de closes que não acrescentam (ex.: close no símbolo da balança e no "§" foi reprovado). Caderno também foi cortado: só entra o que conta a história.

**Movimento**
- Nada "travado": câmera e elementos em movimento contínuo, fluido (60 fps quando possível).
- Gostou da linguagem do anúncio de referência do Nomad: texto gigante, tom sobre tom, celular passando na frente de palavras, palavras trocando sob o celular.

**Som**
- Música nem "de ninar" nem cheia de impactos e pausas nos cortes. Leve, animada e contínua, seguindo o curso natural.
- Voz sintética do Kokoro foi reprovada (estranha). ElevenLabs (Matheus) aprovada.

**Legendas** (atualizado em 13/12, vídeo "17 anos")
- Serifa reta, séria e profissional: Source Serif 4, peso 600, branca, frases curtas inteiras, entrada e saída rápidas (0,12 s).
- Reprovado: aura/brilho em volta, itálico "elegante", dourado em cima de fundo claro ou da camisa amarela (some), relógio na tela, laranja.
- Sombra só curta (0 2px 3px preto a 50%). Se o fundo for claro, descer a legenda para a parte escura ou escurecer a cena só no trecho do título.

**Câmera**
- Tremido incomoda muito. Gravar com o celular apoiado. Na edição: estabilizar pelo fundo (`marketing/ferramentas/estabilizar.py`), acompanhando bem de leve; nada de imagem "indo atrás do rosto".
- Nada de escurecer o dia para parecer noite (reprovado). Nada de take constrangedor (ex.: abaixando de costas).
- Vídeo só com imagens + texto, sem a voz dele, rende menos: os melhores posts têm ele falando para a câmera.
- Formato "painéis" (referência de 20/12): ele embaixo falando, em cima 4 painéis numerados ligados por linhas douradas, câmera andando entre eles, uma palavra por vez. Aprovado: "ficou bem melhor". Ver skill `/reel`, seção 1b.

**Como afinar**
- Referências que ele gostar vão para o Drive, pasta "0 - Referências". Estudar o padrão antes de criar.
