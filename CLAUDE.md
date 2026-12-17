# Clausa: onde paramos (leia antes de começar)

Projeto do Pedro (GitHub `mholandap`, Instagram pessoal `@pedrom.holanda`, perfil da marca `@clausa.app`, que se chamava @clausaia e foi renomeado em 03/12 porque o Clausa não usa IA). Pessoal é o principal; a marca entra como colaboradora (Collab) nos Reels. Clausa = app que aponta cláusulas de atenção em contratos. Hoje funciona **por regras, sem IA**.
- Site: https://mholandap.github.io/Clausa/ · App: `app.html` · Login: Supabase (`js/clausa-config.js`).
- Responder sempre em português do Brasil, linguagem simples.

## Regras combinadas com o Pedro
- **Site/app/repositório:** pode alterar sem perguntar. Fluxo: branch de trabalho → PR → merge em `main` (GitHub Pages publica) → contar o que mudou.
- **Posts novos em rede social:** só com o "pode publicar" dele, com horário. Agendados já aprovados saem sozinhos.
- **Só verdade nos posts:** nada de "com IA" até a IA existir; nada de números, clientes ou depoimentos inventados. Conteúdo jurídico com fonte (ver `marketing/avisos/LEIA.md`).
- **Nunca** pedir/aceitar senha ou cookie de Instagram/LinkedIn. LinkedIn só com o Claude in Chrome na máquina dele, com ele revisando e enviando (roteiro em `marketing/linkedin/abordagem.md`). Nada de envio em massa.
- Não mudar compartilhamento de arquivos no Drive: ele mesmo coloca "Qualquer pessoa com o link".
- Voz sintética (ElevenLabs/Matheus) → marcar `isAiGenerated` no Instagram. Música só própria (`marketing/anuncio-tela/musica.py`).
- Não mostrar dados de terceiros (nomes, perfis, mensagens) sem desfocar.
- **Marca (09/12):** paleta marinho `#0A1322` + dourado `#C9B183` + marfim `#EEE9DF`, títulos em Cormorant Garamond (seções 3 a 5 do guia). Nada de laranja em peças novas.
- **Gosto do Pedro:** ler a seção 10 de `marketing/GUIA-DA-MARCA.md` antes de criar qualquer peça (vertical 1080×1920 para Reels, sem vazio, nada desfocado/opaco, sem "cara de Claude", música leve e contínua).

## Ferramentas
- **Skills do projeto (13/12):** `/reel` (vídeo no padrão dele), `/post` (Instagram com as regras), `/prospectar` (clientes no LinkedIn), `/semana` (relatório de sexta). Ficam em `.claude/skills/`; ao aprender algo novo do gosto dele, atualizar a skill.
- B-roll: servidor MCP **broll** (`.mcp.json`, edigeh/broll-mcp fixado no commit d8fda0a) busca, mostra e recorta vídeos de domínio público do archive.org e guarda a procedência de cada trecho (`get_provenance`). Conferir a licença de cada clipe antes de usar.
- Vídeo com efeitos: **HyperFrames** (`marketing/hyperframes/`, HTML + GSAP) é o padrão desde 30/11; Remotion (`marketing/remotion/`) também instalado. Gosto do Pedro: seguir a referência dele à risca, só cortes simples (sem transições entre falas), cortar silêncios e ruídos, palavras em destaque grandes e ficando ~2 s, voz limpa e nítida. Vídeos brutos e fotos pessoais nunca no repositório. Ao entregar vídeo, mandar só a versão em qualidade máxima (nada de versão "leve" para conferir).
- Metricool: marca `8184609`, fuso `America/Sao_Paulo`. Mídia via URL pública `raw.githubusercontent.com/mholandap/Clausa/main/...`.
- Drive: pastas "Clausa — Vídeos" → `0 - Referências`, `1 - Brutos`, `Marca`. Baixar com `drive.usercontent.google.com/download?id=...&export=download&confirm=t` depois que ele compartilhar.
- Vídeo: `marketing/anuncio-tela/render.js` (quadro a quadro, `LARG=1080 ALT=1920` para vertical), ffmpeg, Whisper (`marketing/ferramentas/transcrever.py`), máquina de vídeo em `marketing/maquina/`.
- Visitas do site: Cloudflare Web Analytics (sem cookies, conta do Pedro, token no fim das páginas públicas; fora do `app.html`). Ver no painel: dash.cloudflare.com → Web Analytics.
- Banco: tarefa `.github/workflows/manter-banco-ativo.yml` roda todo dia (grava em `batimento` via `supabase/manter-ativo.sql`, que o Pedro precisa rodar; testa também o login) e abre um aviso no GitHub se falhar. O projeto pausou de 08/12 a 11/12 mesmo com leitura a cada 3 dias.
- App instalável (PWA): `manifest.webmanifest`, `sw.js`, `js/instalar.js`. **Ao mudar `app.html`, atualize `<meta name="clausa-versao">` (AAAAMMDDhhmm):** é ela que faz o app avisar "Tem uma versão nova" no celular.

## Agenda do Instagram (atualizado em 30/11/2026)
- Ter 24/11 18h: anúncio vertical "Dia 2 construindo o Clausa" (`marketing/anuncio-tela/anuncio-vertical.mp4`).
- Qua 25/11 10h05: Reel "5 avisos que não valem nada", narrado (`marketing/avisos/avisos-narrado.mp4`). Publicado.
- Qui 26/11 ~10h30: Reel "Bom dia, Jarvis" (`marketing/jarvis/reel/bom-dia-jarvis.mp4`), postado pelo Pedro no celular com música da biblioteca do Instagram (Sweet Child O' Mine) e rótulo de IA. Música de terceiros só pela biblioteca do app, nunca embutida no arquivo; Metricool não consegue pôr música (conta sem Página do Facebook).
- Sex 27/11 10h: Reel "3 palavras".
- Sáb 28/11 10h: vídeo de demonstração do app (`marketing/demo-app/demo-clausa.mp4`, sem música), postado pelo Pedro. Legenda sugerida na conversa de 27/11 (avisa que o contrato é fictício).
- Seg 30/11 10h05: carrossel "Checklist de LGPD" (`marketing/carrossel-lgpd/`, 8 slides, artigos da LGPD como fonte). Aprovado pelo Pedro para 10h; saiu 10h05 porque às 10h o horário já tinha passado.
- Seg 30/11 ~21h: Reel "segurança" (as 3 perguntas de segurança, testes e correções), postado pelo Pedro no celular; passou de 200 curtidas na primeira noite e de 5.042 visualizações em 02/12 (melhor post até agora: rosto do Pedro + bastidores). Feito no HyperFrames (`marketing/hyperframes/reel-final/`) no estilo da referência dele, com cores do Clausa, corte de silêncios, efeitos sonoros próprios.
- Qua 02/12 10h: carrossel "Renovação automática".
- Sex 04/12 10h: Reel documentário "4.000 anos assinando sem ler" (narração ElevenLabs "Victor Power", só imagens de acervo; `marketing/hyperframes/documentario/narrado/`), postado pelo Pedro no celular com música da biblioteca do Instagram (Poderoso Chefão em harpa) e rótulo de IA. Legenda com fontes e crédito do Hamurábi (Mbzt, CC BY 3.0).
- Ter 08/12 21h (era seg 07/12 21h; o Pedro esqueceu e passou para terça): Reel "modo sigilo" (Pedro falando + telas do app; `marketing/hyperframes/reel-sigilo/`, versão v5), postado pelo Pedro. Voz real (sem rótulo de IA). Link da bio para `advogados.html`. Resultado em 09/12: 1.777 visualizações, 133 curtidas, 50 a 60 comentários, 16 compartilhamentos (melhor engajamento até agora).
- Rascunho (não sai): anúncio com voz do Matheus "Comecei a construir uma coisa".

## Escritórios (27/11)
- Possível piloto num escritório de ~30 advogados (contato: advogada conhecida do Pedro, vai falar com a chefe). Proposta de 1 página: `marketing/proposta/proposta-clausa-escritorios.pdf` (piloto grátis de 30 dias; sem preço definido ainda). Demo: `exemplos/contrato-servicos-ti-ficticio.pdf` (16 cláusulas, 26 apontamentos desde as regras v12).
- App: **modo sigilo** (contrato não vai para a nuvem; botão na barra lateral e no menu ⋯) e leitura de contratos longos (todos os trechos, "Cláusula X · item Y"). Regras v11 (09/12: exclusividade sem falso positivo em "titularidade exclusiva"). Regras v12 (15/12): "Base legal" com artigo de lei em cada regra onde há um de verdade (cartão, relatórios e lista de regras) e 7 regras novas do Código Civil (renúncia de direitos art. 424, benefício de ordem arts. 827-828, exceção do contrato não cumprido, arras, resolução automática art. 474, vícios ocultos, benfeitorias). Regras v13 (15/12, retorno de um advogado que testou com contrato social): fiança só como restrição ("somente poderá prestar fianças após aprovação") e renúncia ao cargo de administrador não alertam; texto da renúncia diz "só se for contrato de adesão"; aviso "Parece um contrato social" no resumo (as regras são para contratos comerciais). Regras v14 (16/12, revisão geral de falsos positivos): "sem multa", "uso exclusivo residencial", "tolerância não implicará renúncia", "índice de disponibilidade", "residente na comarca", "garantir", "carência de pagamento", "cessão de quotas", "renovação de licenças", "multas de trânsito" não alertam mais; "rescindir" passou a contar como rescisão. Teste em `tests/app.test.js`. **Regras do advogado (17/12):** em "Regras & modelos", seção "Suas regras" com "+ Nova regra" (o botão antigo não funcionava): palavras simples (acento não importa, `*` no fim aceita variações), "avisar quando o contrato NÃO tiver" (o que falta), "só em contratos que mencionem", "Testar no contrato aberto", etiqueta "Sua regra" no cartão, exportar/importar (.json); as regras do escritório agora somam com as pessoais em vez de apagá-las. O contrato da demo (`exemplos/relatorios/contrato-tecnologia-lgpd.txt`) continua 1 alto / 12 atenção / 6 sem alerta. Checklist de LGPD (10/12) reconhece finalidade e subcontratados sem a palavra exata. Roteiro de demo de 20 min: `marketing/proposta/roteiro-demo-20min.pdf`.
- 27/11 (tarde): relatório em **Word**, **PDF escaneado** (Tesseract no aparelho) e **conta de equipe** (`supabase/escritorio.sql`, falta o Pedro rodar). Checklist de lançamento com os passos do Pedro: `LANCAMENTO.md`. Login: `escritorio.sql` rodado em 27/11; "Confirm email" DESLIGADO no Supabase (o envio padrão só entrega para a equipe do projeto) até haver SMTP próprio; modelos de e-mail em `supabase/emails/`. Cuidado: `esc()` é a função de escapar HTML no app.html; não usar `esc` como nome de variável.

## Reunião de 15/12 (14h06 a 14h25)
- Advogada (autônoma e também na carreira pública) viu a demo, achou "válido e funcional" e topou testar o plano fundador. Próxima conversa: **ter 22/12, 14h**. Não pôr o nome dela no repositório (ele é público).
- Prometido para terça: **verificação em duas etapas** no login (pedido dela sobre invasão de conta). A verificação da OAB NÃO foi prometida com data.
- **Feito em 15/12:** verificação em duas etapas (TOTP do Supabase) no menu do app ("Verificação em duas etapas"); com ela ligada, `entrar.html` pede o código depois da senha e o `app.html` manda para lá quem só passou pela senha. No banco: `supabase/duas-etapas.sql` (políticas restritivas, testadas em `tests/duas-etapas.sql`) — rodado pelo Pedro no SQL Editor em 15/12. Perdeu o celular: apagar o fator em Authentication → Users.

## Validação (29/11)
- Um advogado que testou o app pediu resumo em linguagem simples e checklist de LGPD no relatório: feito em 29/11 (PR #87). Não citar quem testou em posts sem permissão.
- O escritório do piloto vai receber a proposta depois do recesso.
- Preços propostos e ideias de plano com IA: ver `LANCAMENTO.md`. Detalhes pessoais e de negócio ficam fora do repositório (ele é público).

## Plano de dezembro (aprovado em 30/11)
- Metas até 30/12: 3 usuários ativos por semana + 1 piloto com data marcada; 3 posts por semana (seg, qua e sex, às 10h); banco versionado e decisão da API.
- Sem 1 (30/11–06/12): Instagram religado e LGPD publicado (30/11 ~12h20); `contracts` versionado, auditoria, limites e senha forte (10+ com maiúscula, minúscula, número e símbolo) ligados no Supabase em 30/11; chamada com o advogado que deu feedback; Reel "Resumo em linguagem simples" na sexta.
- Preço fundador decidido pelo Pedro em 08/12: R$ 49,90/mês no 1º ano (preço normal R$ 99,90/mês; mudado de R$ 49/99 em 09/12), grátis até 31/01/2027; publicado em `advogados.html`.
- Sem 2 (07–13/12): métrica de uso sem conteúdo ("análise feita"; `supabase/eventos.sql` rodado pelo Pedro em 02/12, tabela confirmada e fechada para anônimos. Desde 11/12 o app conta também análises sem login pela função `contar_analise` (sem conteúdo, sem identificar a pessoa, até 5000 anônimas por dia): `supabase/eventos-anonimos.sql` rodado no SQL Editor em 11/12 (conferido: anon executa a função, mas não lê nem insere direto na tabela). Consulta semanal comentada no fim desse arquivo); oferta do plano fundador; **decisão sobre a IA na sex 11/12** (regra: ≥3 usuários semanais ou alguém topa pagar).
- Sem 3 (14–20/12): IA beta (Haiku, opcional, desligada no sigilo) se aprovada; domínio + Cloudflare + SMTP se comprado.
- Sem 4 (21–30/12, recesso forense): API (etapa B/C), modularizar `app.html`, CNPJ e conta de pagamento. Reunião do piloto em janeiro.
- Posts planejados: multa (3 coisas), modo sigilo, foro de eleição. Cada um só com o "pode publicar".

## Pendente
- **Jarvis (resumo diário automático):** tarefa agendada que lê o Gmail conectado (cadastros do site, alertas do Supabase, avisos de conta, respostas do LinkedIn), o Metricool (posts de ontem, agenda de hoje) e o status do banco, e manda notificação no celular. Nunca envia e-mail (só rascunho), nunca publica, nunca apaga. Pendente do Pedro: horário (sugestão 8h) e apontar o Formspree para o mesmo e-mail que está conectado.
- **Jarvis automático: PAUSADO em 26/11 a pedido do Pedro.** "Jarvis: resumo diário do Clausa" (7h50, `trig_01LZVjbPb3kPFKoJBSvNhK6W`) está desligado; o das 7h37 também. Religar só quando ele pedir (e aí adicionar Gmail e Metricool pelo claude.ai).
- **Jarvis ao vivo: GUARDADO (decisão do Pedro em 26/11).** Funciona e fica na nuvem, mas não está em uso; volta quando houver capital para o nível que ele quer ("uma IA de verdade, como o Jarvis do Homem de Ferro": conversa em tempo real, voz premium, ações). Caminhos já levantados: Gemini Live (voz nativa, ~1 s), voz do Gemini TTS ou ElevenLabs, Claude API. Não propor de novo sem ele pedir.
- **Jarvis ao vivo (R$ 0, ligado em 26/11):** `marketing/jarvis/ao-vivo.html` lê o último resumo da tabela `jarvis_resumos` (só o dono logado), fala com a voz do Edge (Antônio) e conversa via função do Supabase `jarvis-conversa` (Gemini grátis, segredo `GEMINI_API_KEY` no Supabase; projeto Google "Clausa IA"). O das 7h50 salva via `rpc/jarvis_salvar`; o token `x-jarvis-token` está guardado no ambiente Default (nunca no chat). SQL em `supabase/jarvis.sql`, função em `supabase/functions/jarvis-conversa/`. Gemini grátis: não mandar contrato de cliente. Pesquisa (v7): Gemini 2.5 deu 404 (aposentado); quem responde é `gemini-flash-lite-latest` com ferramentas próprias (Google Notícias RSS e cotação open.er-api.com). v8: 2.5 removidos, função "aquecida" ao abrir a tela, fala "Um instante, senhor" se demorar. Pedro cola o código pelo painel (Edge Functions → Code → Deploy).
- Tela do Jarvis: `marketing/jarvis/tela.html` (teclas: espaço começa, C continua, F tela cheia, H esconde relógio, D mostra o que o microfone ouviu). Lição: não processar demais a voz do Pedro; gravar no próprio ambiente.
- Reel com foto/print do Claude trabalhando no LinkedIn: legenda sóbria nas cores do Clausa; Pedro vai mandar inspiração e a foto no Drive. Desfocar dados de terceiros.
- Stories da semana (ideias: chamada para o post das 18h; enquete dos 5 avisos; "instale o app"; time-lapse). Figurinhas de link/enquete o Pedro adiciona à mão.
- Time-lapse da gravação que o Pedro fez de si mesmo em 24/11 (ele vai mandar).
- Play Store (≈ R$ 180) e versão com IA (≈ R$ 240–620/mês) ficam para quando houver dinheiro; custos em detalhe na conversa de 24/11.
- Decisões em aberto: voz clonada no ElevenLabs (plano pago), concorrentes no Metricool (exige Facebook ligado), frequência de posts (sugestão: 3 por semana).
