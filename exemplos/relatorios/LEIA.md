# Relatórios de exemplo por área

Contratos **fictícios** (partes, CNPJs e CPFs inventados) analisados pelo próprio app, com as regras padrão, sem IA. Servem para mostrar o Clausa a advogados sem pedir que eles testem.

| Área | Contrato | Relatório |
|---|---|---|
| Imobiliário | `contrato-imobiliario.txt` (locação comercial) | `clausa-exemplo-imobiliario.pdf` (16 pontos) |
| Empresarial | `contrato-empresarial.txt` (distribuição com exclusividade) | `clausa-exemplo-empresarial.pdf` (20 pontos) |
| Direito digital / LGPD | `contrato-tecnologia-lgpd.txt` (SaaS para clínica) | `clausa-exemplo-tecnologia-lgpd.pdf` (20 pontos) |
| Cível / consumidor | `contrato-servicos-consumidor.txt` (curso on-line) | `clausa-exemplo-servicos-consumidor.pdf` (17 pontos) |

Links públicos: `https://mholandap.github.io/Clausa/exemplos/relatorios/clausa-exemplo-<área>.pdf`

Gerar de novo (depois de mudar as regras): `cd tests && npm install && node ../exemplos/relatorios/gera.js`
