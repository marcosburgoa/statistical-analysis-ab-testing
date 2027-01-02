# Resumo: statistical-analysis-ab-testing

**Pergunta.** A campanha de reativação deve ser lançada para todos os clientes "Em risco"?

**Dados.** Experimento simulado por código, com semente fixa. Os tamanhos vêm dos projetos anteriores; a taxa base (4%) e o efeito (+1 ponto percentual) são premissas declaradas.

**Método, em três linhas.**
1. Planejar antes de olhar os dados: hipótese, métrica, tamanho de amostra e regra de decisão.
2. Checar a saúde do experimento (tamanhos dos grupos, equilíbrio) e analisar o resultado com intervalo de confiança.
3. Validar o próprio método por simulação (testes A/A, poder, efeito de espiar o resultado).

**Resultado.** Decisão pela regra combinada antes: **inconclusivo, ampliar o teste**. A diferença foi de +0,53 ponto percentual, com faixa de −0,17 a +1,24, que inclui zero. Em 200 repetições, a regra leva a "lançar" em 73% delas.

**Limites.** Dados simulados: mostra o método, não mede uma campanha real. Usa receita, não lucro.

**O que você aprende aqui.** Decidir com regras definidas antes, e por que "não deu para decidir" é um resultado válido.

**Leia primeiro:** `reports/relatorio.html`, depois os notebooks 00 a 03.
