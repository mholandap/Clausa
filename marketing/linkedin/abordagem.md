# LinkedIn: roteiro de abordagem do Clausa

Para usar com o Claude in Chrome numa conversa **local** (no computador do Pedro, com o navegador dele já logado).
Regra de ouro: **o Claude encontra, lê e escreve; o Pedro revisa e aperta enviar.** Nada de envio automático em massa.

---

## 1. Para quem falar (em ordem de prioridade)

| Público | Por quê | O que pedir |
|---|---|---|
| **Advogados de escritórios pequenos** (1 a 10 pessoas), cível, consumidor, imobiliário, empresarial | Revisam contrato toda semana e sentem o tempo perdido | 15 min de conversa e feedback sobre o teste grátis |
| **Donos de pequenos negócios e autônomos** (agências, consultorias, prestadores de serviço) | Assinam contrato de cliente, fornecedor e aluguel sem advogado | Testar o app num contrato real e dizer o que faltou |
| **Estudantes de Direito do último ano** | Entendem o problema, ajudam a revisar o conteúdo e divulgam | Revisão de conteúdo e parceria em posts |

Comece pelas **~40 conexões que já chegaram sozinhas**: elas já demonstraram interesse.

---

## 2. Ritmo seguro

- **10 a 20 contatos por dia**, no máximo. Cada mensagem personalizada.
- Convites com nota: o plano grátis do LinkedIn limita a quantidade de notas por mês; priorize quem é mais quente.
- Nunca colar a mesma mensagem idêntica para várias pessoas seguidas.
- Sem raspar perfis para planilha (regras do LinkedIn e LGPD). Guarde só: nome, link do perfil, data do contato, resposta.

---

## 3. Modelos de mensagem

> **Atualizado em 14/12:** a primeira mensagem para advogado agora é **pedir opinião, sem vender** (ver o modelo "A0" logo abaixo). Mensagem curta apresentando o app e pedindo para "mostrar rapidinho" soou como IA e recebeu "não tenho interesse".

### A0. Primeira mensagem para advogado (padrão atual)

> Oi, [Nome]! Li seu post sobre [assunto] e [o que achou de verdade, em 1 frase concreta].
> Estou construindo uma ferramenta que ajuda a revisar contratos e queria ouvir quem trabalha com isso: [UMA pergunta sobre o dia a dia, ex.: "qual cláusula mais te dá dor de cabeça em contrato de crédito?"].

Sem nome do app, sem recursos, sem link, sem "posso te mostrar". O Clausa entra só quando a pessoa responder.

Sempre trocar o que está entre [colchetes] por algo **real** do perfil da pessoa. Se não houver nada específico para citar, não mande.

### A. Convite com nota (até 200 caracteres)

**Advogado:**
> Oi, [Nome]! Vi que você atua com [área] em [cidade]. Estou construindo uma ferramenta de revisão de contratos e adoraria a visão de quem vive isso no dia a dia. Posso te mandar?

**Pequeno empresário:**
> Oi, [Nome]! Vi seu trabalho na [empresa]. Estou criando um app que aponta cláusulas arriscadas antes de assinar. Topa testar e me dar sua opinião sincera?

**Estudante de Direito:**
> Oi, [Nome]! Também curto [assunto do perfil]. Estou criando um app de revisão de contratos e procuro quem estuda Direito pra trocar ideia. Bora conectar?

### B. Primeira mensagem (depois que aceitar)

**Advogado:**
> Obrigado por aceitar, [Nome]!
>
> Sou o Pedro e estou construindo o Clausa: você cola um contrato e ele aponta as cláusulas que merecem atenção (multa, renovação automática, foro, exclusividade…), com o motivo e uma sugestão. A decisão é sempre do advogado.
>
> Ainda está no começo e funciona por regras, sem IA. Por isso a opinião de quem revisa contrato de verdade vale muito.
>
> Topa testar com um contrato qualquer (pode ser fictício) e me dizer em 2 linhas o que achou? mholandap.github.io/Clausa
>
> Se preferir, marco 15 min de conversa no horário que for melhor pra você.

**Pequeno empresário:**
> Obrigado por aceitar, [Nome]!
>
> Sou o Pedro. Criei o Clausa pra resolver uma coisa que todo dono de negócio vive: assinar contrato de cliente, fornecedor ou aluguel sem ter certeza do que está ali.
>
> Você cola o texto e ele mostra o que merece atenção (multa alta, renovação automática, foro em outra cidade) e explica o porquê. É grátis e não precisa de cadastro: mholandap.github.io/Clausa
>
> Se testar com algum contrato seu, me conta o que faltou? Estou construindo com base nesse retorno.

**Estudante de Direito:**
> Valeu por aceitar, [Nome]!
>
> Sou o Pedro e estou construindo o Clausa, um app que aponta cláusulas de atenção em contratos. Estou publicando conteúdo sobre direito do consumidor e contratos no Instagram (@pedrom.holanda) e procuro alguém de Direito pra revisar os textos antes de sair.
>
> Teria interesse? Posso te dar os créditos nos posts, como colaborador.

### C. Lembrete (só uma vez, 5 a 7 dias depois, se não responder)

> Oi, [Nome]! Só passando pra ver se conseguiu dar uma olhada. Sem pressa nenhuma, e se não fizer sentido pra você, tudo bem também. 🙂

Se não responder ao lembrete, **encerra**. Não insistir.

---

## 4. Como responder quando a pessoa responde

- **Elogiou:** agradeça e peça um detalhe ("o que você usaria primeiro?").
- **Criticou:** agradeça de verdade, pergunte o que esperava ver e anote. Crítica é o melhor presente nessa fase.
- **Perguntou se usa IA:** "Ainda não. Hoje são regras escritas para cláusulas comuns em contratos brasileiros. A IA está nos próximos passos."
- **Perguntou preço:** "O teste é grátis. Os planos ainda estão sendo definidos com quem usa, e quem ajudar agora entra com condição especial." (Só prometa condição especial se você realmente for dar.)
- **Topou conversar:** marque 15 a 20 min. Pergunte mais do que fale: como revisa contrato hoje, quanto tempo leva, o que mais irrita.

---

## 5. Pedido pronto para colar na conversa local (Claude in Chrome)

> Abre o LinkedIn no meu Chrome. Quero encontrar **10 pessoas** para apresentar o Clausa hoje, do público [advogados de escritórios pequenos / pequenos empresários / estudantes de Direito] em [cidade ou "Brasil"].
>
> Para cada uma: leia o perfil, me diga em uma linha por que faz sentido falar com ela e escreva a mensagem usando os modelos do arquivo `marketing/linkedin/abordagem.md`, personalizada com algo real do perfil.
>
> **Não envie nada.** Me mostre a lista e as mensagens; eu reviso e envio uma por uma. Não salve dados dos perfis em planilha, só nome e link na nossa conversa.

Variação para as conexões que já existem:

> Abre minhas conexões recentes do LinkedIn e me mostra quem pode ter interesse no Clausa (advogados, donos de pequenos negócios, estudantes de Direito). Para cada um, escreva a primeira mensagem com base no perfil. Não envie nada; eu reviso.

---

## 6. Controle simples

Uma linha por contato, na sua própria planilha ou caderno:

| Data | Nome | Público | Mensagem | Respondeu? | Próximo passo |
|---|---|---|---|---|---|

Meta da primeira semana: **50 contatos personalizados → 10 conversas → 3 pessoas testando com contrato real.**
