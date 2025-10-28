# Auto Report Bot 📊

Um pequeno robô em Python que lê dados de uma planilha Excel, gera métricas automáticas (total, média, ranking dos melhores resultados, tendência diária), cria um gráfico de evolução e exporta um relatório pronto para envio.

Perfeito para automatizar rotinas manuais de relatório em times de Suporte, Operações, Comercial e Atendimento.

---

## ✨ O que ele faz

* Lê um arquivo Excel (`dados_exemplo.xlsx`) com colunas:

  * `data`
  * `vendedor`
  * `valor`
* Calcula KPIs principais:

  * Soma total
  * Média por registro
  * Valor máximo e mínimo
  * Ranking de quem mais produziu/vendeu
* Calcula a tendência diária
* Gera um gráfico de evolução diária (`grafico_vendas.png`)
* Gera um relatório de texto pronto para ser enviado (`relatorio_resumo.txt`)

---

## 🧠 Exemplo de uso real

Esse tipo de automação resolve um problema muito comum: gerar “o relatório do dia” manualmente.
Com o Auto Report Bot, basta atualizar a planilha e rodar o script.

Isso economiza tempo e reduz erro humano.

---

## 🗂 Estrutura do projeto

```text
auto-report-bot/
├─ auto_report_bot.py      # Script principal
├─ dados_exemplo.xlsx      # Planilha de exemplo
├─ README.md               # Este arquivo :)
└─ output/
   ├─ relatorio_resumo.txt # Relatório gerado automaticamente
   └─ grafico_vendas.png   # Gráfico gerado automaticamente
```

---

## ▶ Como rodar

1. Clone ou baixe este repositório.

2. Instale as dependências:

   ```bash
   pip install pandas matplotlib openpyxl
   ```

3. Rode o script:

   ```bash
   python auto_report_bot.py
   ```

4. Confira os resultados na pasta `output/`.

---

## 🔍 Tecnologias usadas

* Python 3
* pandas (manipulação de dados)
* matplotlib (gráfico)
* openpyxl (leitura de Excel)

---

## 🚀 Próximos passos (ideias de evolução)

* Exportar o relatório automaticamente em PDF
* Enviar o relatório por e-mail / Teams / Slack
* Rodar todo dia às 08:00 com agendamento de tarefa
* Suporte a múltiplas abas de planilha

---

## 💼 Sobre o projeto

Esse projeto foi criado com foco em automação de rotina e apoio à tomada de decisão rápida.
Mostra conhecimento prático em:

* Automação de processos
* Análise de dados
* Geração de indicadores
* Python aplicado a operações reais
