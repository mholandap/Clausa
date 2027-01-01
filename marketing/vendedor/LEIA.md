# Vendedor diário do Clausa (liberado pelo Pedro em 17/12/2026)

Roda todo dia às 7h47 (horário de Brasília) como tarefa agendada, na conversa principal do Pedro (desde 01/01/2027; em sessão nova ela ficava sem Gmail e Metricool). Posts novos são feitos pela rotina de domingo (`marketing/rotina-semanal/LEIA.md`), não aqui. O Pedro liberou três coisas em 17/12:
1. **Calendário aprovado em lote:** tudo o que está em `marketing/calendario/21dez-03jan.md` pode ser produzido, agendado e publicado sem pedir "pode publicar" de novo.
2. **E-mail:** pode ENVIAR respostas a quem escreveu primeiro sobre o Clausa (não só rascunho).
3. **Esta tarefa diária**, com notificação no celular.

Fora disso, as regras do `CLAUDE.md` continuam valendo.

## Passos de cada dia
Escreva tudo com a skill `/voz`. Use os números exatos que encontrar; se não deu para medir, diga que não deu.

### 1. E-mail
O Gmail conectado é o **e-mail pessoal do Pedro**.
- **Leia** as últimas 24 h e veja se há algo sobre o Clausa: cadastro, formulário do site, dúvida, resposta de advogado, aviso do Supabase ou do GitHub.
- **Pode enviar resposta só quando todas valerem:**
  - a pessoa escreveu primeiro;
  - o assunto é o Clausa;
  - é uma pessoa de verdade (não sistema nem newsletter);
  - a resposta só tem o que é verdade hoje.
- **O que a resposta faz:** ajuda a pessoa a testar e propõe o próximo passo. Exemplos: "testa com um contrato seu em mholandap.github.io/Clausa/teste.html" e "quer 15 min para eu te mostrar?".
- **Limite:** no máximo 5 envios por dia.
- **Nunca:**
  - mexer em e-mail pessoal (escola, banco, família, estágio, compras);
  - encaminhar e-mail;
  - anexar arquivo;
  - pedir ou aceitar senha;
  - dar parecer jurídico sobre um caso (o Clausa aponta, quem decide é o advogado);
  - prometer recurso, data ou preço que não estejam publicados (preço: plano fundador com 30 dias grátis por escritório, contados da chamada de configuração, depois R$ 49,90/mês por advogado no 1º ano, normal R$ 99,90 por advogado; a análise continua grátis);
  - dizer que o Clausa usa IA.
- **Só deixa RASCUNHO e avisa o Pedro quando for:** reclamação, pagamento, contrato ou dado de cliente, imprensa, parceria, escritório querendo piloto, ou qualquer dúvida.

### 2. Instagram (Metricool, marca 8184609, America/Sao_Paulo)
- **Posts de ontem:** visualizações, curtidas, comentários, salvamentos e compartilhamentos.
- **Agenda:** confira os próximos 7 dias. Post com ERROR é reagendado para o mesmo dia, no próximo horário livre, com a mesma mídia.
- **O que pode publicar:** só o que está no calendário aprovado.
  - **Carrossel do calendário que vence em até 4 dias e ainda não foi agendado:** produzir no padrão do projeto, sem esperar pelo Pedro.
    - Formato: HTML 1080×1350, fontes conferidas na lei (Planalto via agente web-fetch), marca marinho/dourado/marfim.
    - Fluxo: branch → PR → merge.
    - Agendar com mídia em `raw.githubusercontent.com/mholandap/Clausa/main/...`.
    - Conferir que ficou PENDING.
    - Registrar na agenda do `CLAUDE.md`.
  - **Reel com o rosto do Pedro:** só se os brutos estiverem no Drive, na pasta "1 - Brutos". Editar com a skill `/reel` e agendar. Mandar o link na notificação, para ele poder cancelar.
  - **Sem os brutos:** lembrar o Pedro do que gravar e até quando.
  - **Música de terceiros:** o post fica com o Pedro, que posta pelo celular.
- **Nada fora do calendário.** Ideia nova vira sugestão na notificação.

### 3. LinkedIn
O Metricool não tem LinkedIn conectado. Nos dias de LinkedIn do calendário:
- deixar texto e imagem prontos em `marketing/linkedin/<nome>/`;
- avisar o Pedro, que posta.

Abordagem a desconhecidos continua só pela skill `/prospectar`, com o Pedro revisando e enviando.

### 4. Site
- Pegue as visitas de ontem no Cloudflare Web Analytics.
  - Fonte: GraphQL `rumPageloadEventsAdaptiveGroups`, conta `e1f5d460e65738de6167158d53383c1f`, token no ambiente.
  - Destaque `/Clausa/teste.html` e `/Clausa/advogados.html`.
- Veja se os testes da `main` estão verdes no GitHub.

### 5. Notificação no celular (curta)
- O que eu fiz (e-mails enviados, posts agendados).
- Números de ontem.
- O que o Pedro precisa fazer hoje (1 a 3 itens).
- Rascunhos esperando por ele.

## Nunca
- Publicar fora do calendário aprovado.
- Mandar mensagem fria (LinkedIn, DM, e-mail para quem não escreveu).
- Apagar post, e-mail ou arquivo.
- Mostrar dados de terceiros no repositório (ele é público).
- Inventar número, cliente ou depoimento.
