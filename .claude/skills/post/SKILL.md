---
name: post
description: Cria um post do Instagram do Clausa/Pedro (carrossel, Reel ou imagem) seguindo as regras de verdade, fontes jurídicas e a marca, e agenda no Metricool só depois do "pode publicar" com horário. Use quando o Pedro pedir post, carrossel, legenda, ideia de conteúdo ou agendamento.
---

# /post: conteúdo do Instagram

Antes de escrever qualquer texto, aplique a skill `/voz` (perfil da voz do Pedro). Português do Brasil, simples. Leia antes: `CLAUDE.md` (regras e agenda), `marketing/GUIA-DA-MARCA.md` (seções 3 a 5 e 10) e `marketing/avisos/LEIA.md` (fontes jurídicas).

## Regras que não quebram
- **Só verdade.** Nada de "com IA" (o Clausa funciona por regras). Nada de número, cliente, depoimento ou parceria inventada.
- **Conteúdo jurídico com fonte:** artigo de lei, súmula ou link oficial na legenda. Se não achar a fonte, não afirme.
- Não citar quem testou o app nem mostrar dados de terceiros sem autorização e sem desfocar.
- **Publicar só com o "pode publicar" do Pedro E um horário.** Agendados já aprovados saem sozinhos.
- Marca: marinho `#0A1322`, dourado `#C9B183`, marfim `#EEE9DF`, títulos Cormorant Garamond, texto Inter. Nada de laranja.

## Passo a passo
1. **Ideia:** proponha 2 ou 3 ângulos com gancho forte nos 2 primeiros segundos/primeiro slide. O que já funcionou: o rosto do Pedro + bastidores reais + algo que o público sente na pele (ex.: "você aceitou esse contrato"). Agenda padrão: seg, qua e sex às 10h.
2. **Fontes:** levante as fontes ANTES de escrever. Cite o trecho exato.
3. **Rascunho:** slides/roteiro + legenda (gancho, conteúdo, chamada para a bio, fontes, aviso "não é aconselhamento jurídico" quando couber). Passe pela skill `marketing:brand-review` se ela estiver disponível.
4. **Peça visual:**
   - Carrossel: HTML 1080×1350 por slide, render com Playwright, PNGs em `marketing/<nome-do-post>/`.
   - Reel: use a skill `/reel`.
   - Confira cada slide em tamanho real (legível no celular, sem espaço vazio).
5. **Mostrar ao Pedro** e esperar o "pode publicar" + horário.
6. **Agendar no Metricool:** marca `8184609`, fuso `America/Sao_Paulo`. Mídia por URL pública `https://raw.githubusercontent.com/mholandap/Clausa/main/...` (faça merge na `main` antes). Depois confira com getScheduledPosts que ficou PENDING, sem erro.
   - Música de terceiros não dá pelo Metricool: o Pedro posta pelo celular.
   - Voz sintética → marcar `isAiGenerated`.
7. **Registrar** a data e o post na "Agenda do Instagram" do `CLAUDE.md`.

## Humor (pedido do Pedro em 23/12)
Assunto forte com uma pitada de humor: referência conhecida no gancho, virada para o contrato, lei certa com fonte. Regras completas na seção 1a da skill `/reel`.
