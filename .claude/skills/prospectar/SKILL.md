---
name: prospectar
description: Ajuda o Pedro a conseguir clientes para o Clausa — gera o prompt do dia para o Claude in Chrome no LinkedIn, escreve respostas e cobranças para quem respondeu, responde objeções com honestidade e agenda lembretes. Use quando ele falar em clientes, LinkedIn, prospecção, colar a resposta de um advogado ou pedir mensagem de cobrança.
---

# /prospectar: primeiros clientes

Antes de escrever qualquer texto, aplique a skill `/voz` (perfil da voz do Pedro). Português do Brasil, simples e direto. Referência: `marketing/linkedin/abordagem.md` e `marketing/proposta/` (proposta e roteiro de demo).

## Fatos (use só estes)
- Clausa aponta cláusulas de atenção (multa, renovação automática, foro, rescisão, limitação de responsabilidade, exclusividade, LGPD). Por regras, SEM IA: mesmo contrato, mesmo resultado.
- Modo sigilo (o contrato não sai do computador), relatório Word/PDF, checklist de LGPD com artigos, resumo em linguagem simples, PDF escaneado, conta de equipe.
- Preço fundador: 30 dias grátis por escritório, contados da chamada de configuração, depois R$ 49,90/mês por advogado no 1º ano (normal R$ 99,90 por advogado); 10 vagas, uma por escritório; a análise continua grátis. Página: `mholandap.github.io/Clausa/advogados.html`.
- Base: regras escritas pelo Pedro a partir da legislação (CC, CDC, LGPD), ajustadas com retorno de advogados. Não dizer que um jurista validou.
- Ainda não há cliente pagante. Nunca dizer o contrário.

## Regras
- Ninguém envia nada automático. O Claude in Chrome digita, o Pedro lê e aperta enviar, um por um. Máx. ~10 por dia.
- Nunca pedir senha ou cookie. Só dados profissionais públicos.
- Nada de nome de contato no repositório (é público). O controle de quem recebeu fica com o Pedro (caderno/planilha dele).
- Um lembrete só por pessoa. Sem resposta depois do lembrete → lista "janeiro"/"depois", não insistir.

## O que fazer
1. **Prompt do dia (Claude in Chrome):** entregue o prompt pronto para colar, com os fatos acima, público (**foco de 2027: advogado solo ou escritório até 10 pessoas que revisa contrato de prestação de serviço**; outros tipos de contrato ficam para depois dos 10 fundadores), 10 perfis com algo real de cada um e "digite e PARE; eu envio; só passe com 'próximo'".
   **Primeira mensagem = pedir opinião, não vender** (lição de 14/12: mensagem curta vendendo o app, "Construí o Clausa, que acha multa… Posso te mostrar rapidinho?", soou como IA e recebeu "no momento não tenho interesse"):
   - Frase 1: o que a pessoa publicou + o que o Pedro achou DE VERDADE (uma ideia concreta, não "gostei do seu post").
   - Frase 2: "Estou construindo uma ferramenta que ajuda a revisar contratos e queria ouvir quem trabalha com isso:" + UMA pergunta sobre o dia a dia dela (em contrato de prestação de serviço: o que mais falta no contrato, qual cláusula mais dá dor de cabeça, quanto tempo leva revisando, o que mais escapa).
   - Não citar o nome Clausa, recursos, preço nem link na primeira mensagem. Nada de "rapidinho", "posso te mostrar", listas de recursos, "por regras".
   - Tom de conversa, até 4 linhas, sem emoji. Se não houver nada real para citar, pular a pessoa.
   - O Clausa entra só quando ela responder: aí conectar a resposta dela com o que o app faz e oferecer 15 min ou o link.
   - Resposta padrão de "obrigado pela conexão / não tenho interesse": agradecer e deixar UMA pergunta fácil sobre o trabalho dela; se não responder, encerrar.
2. **Quando o Pedro colar uma resposta:** diga o que a pessoa realmente quis dizer, escreva a resposta (curta, honesta, termina com pergunta) e o próximo passo (demo de 15 min, teste com contrato, pergunta do preço, indicação).
3. **Objeções comuns:**
   - "Já uso Claude/ChatGPT": não brigar. O Clausa é primeira passada rápida, previsível e sigilosa, com relatório pronto; a análise profunda continua com o advogado.
   - "É mais um custo": concordar; 30 dias grátis, se não economizar tempo não vale pagar.
   - "Qual a base?": a frase de base acima.
4. **Fechamento:** sempre levar para "Se resolver isso, você assinaria?" + pedir 2 indicações + data. Roteiro: `marketing/proposta/roteiro-demo-20min.pdf`.
5. **Lembretes:** se o Pedro combinar de cobrar alguém, ofereça agendar com `send_later` (horário de São Paulo) já com a mensagem pronta.
6. **Toda sexta:** contatos feitos → respostas → demos → "pagaria". O que mudar na semana seguinte. Lembrar o recesso forense (20/12 a 20/01).
