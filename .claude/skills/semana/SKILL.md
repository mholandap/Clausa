---
name: semana
description: Relatório semanal do Clausa (toda sexta ou quando o Pedro pedir "como estamos"): Instagram pelo Metricool, saúde do app/banco/CI, uso do app pela consulta do Supabase e metas do mês, com próximos passos. Use quando ele pedir números, balanço, relatório da semana ou status geral.
---

# /semana: como o Clausa está

Português do Brasil, curto. Nunca invente número: o que não deu para medir, diga que não deu.

## Coletar
1. **Instagram (Metricool, marca `8184609`, fuso `America/Sao_Paulo`):** seguidores (ganhos/perdidos), alcance/visualizações dos 7 dias, posts, Reels e stories da semana (conte TODOS os formatos) e o melhor deles. Agendados da próxima semana: confira que estão PENDING, sem ERROR.
2. **App no ar:** `curl` em `https://mholandap.github.io/Clausa/` e `/app.html` (200) e a `clausa-versao` publicada. Se der, teste rápido com Playwright no app publicado (colar `exemplos/relatorios/contrato-tecnologia-lgpd.txt`, conferir apontamentos e zero erros), bloqueando a rota `**/rpc/contar_analise**` para o teste não contar como uso.
3. **Banco (Supabase `vrmsbxdwuanfvkuyqqzv`, chave pública do `js/clausa-config.js`):** `auth/v1/health` = 200 e `rpc/manter_ativo` = 200.
4. **GitHub:** últimas execuções de "Testes" e "manter-banco-ativo" (`gh api repos/mholandap/Clausa/actions/runs`) e issues abertas ("Banco do Clausa fora do ar").
5. **Uso do app:** não temos acesso direto aos dados. Mande ao Pedro a consulta semanal (fim de `supabase/eventos-anonimos.sql`) e a dos passos (fim de `supabase/passos.sql`, que mostra onde as pessoas param) e peça o resultado. Lembre: análises sem login não dizem quantas pessoas foram.
6. **Visitas do site:** o Pedro vê em dash.cloudflare.com → Web Analytics (peça o número se ele quiser incluir).

## Comparar com as metas (ver "Plano de dezembro" no `CLAUDE.md`)
- 3 usuários ativos por semana (logados) e 1 piloto com data.
- 3 posts por semana (seg, qua, sex 10h).
- Decisão da IA: só com ≥3 usuários semanais ou alguém topando pagar.

## Entregar
- Resumo de 5 linhas no topo: o que melhorou, o que piorou, o que está quebrado.
- Tabela curta com os números e a fonte de cada um.
- 3 próximos passos concretos para a semana, com dono (Pedro ou Claude).
- Atualize a agenda e as pendências no `CLAUDE.md` se algo mudou (via PR, fluxo normal).
