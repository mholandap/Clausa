# Testes automáticos

Rodam sozinhos no GitHub (aba **Actions → Testes**) a cada pull request e a cada mudança na `main`.

| Arquivo | O que confere |
|---|---|
| `app.test.js` | Abre o app num Chromium (Playwright): 26 apontamentos no contrato longo, base legal e regras do Código Civil, todos os trechos com cláusula/item, abreviações, resumo e checklist de LGPD, PDFs de exemplo, relatório Word, modo sigilo (nada vai para a nuvem), login e celular sem rolagem lateral. |
| `duas-etapas.sql` | Verificação em duas etapas no banco: quem ligou só tem os contratos lidos ou alterados por uma sessão que passou pelo código; quem não ligou continua só com a senha. |
| `rls-contracts.sql` | Tabela de contratos: cada pessoa só lê, altera, apaga e cria os próprios contratos; sem login, nada. |
| `limites.sql` | Limites contra abuso: contrato até 600 mil caracteres, título até 200, até 2.000 contratos por pessoa (editar continua liberado). |
| `auditoria.sql` | Log de auditoria: registra quem fez o quê e quando, **sem guardar conteúdo** de contrato, regras ou convite; cada um vê só o próprio histórico (o admin vê o do escritório); ninguém grava nem apaga o log pela internet; todas as tabelas públicas têm RLS. |
| `rls-escritorio.sql` | Regras de segurança da conta de equipe num PostgreSQL: quem é de fora não vê nada, membro não publica regras nem remove o admin, convite inválido é recusado, anônimo não executa as funções. |

Rodar no computador:
```bash
cd tests && npm install && npx playwright install chromium && npm test
psql -v ON_ERROR_STOP=1 -f tests/rls-escritorio.sql   # na raiz do repositório, num banco vazio
```
