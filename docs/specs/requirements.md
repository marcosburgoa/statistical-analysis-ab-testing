# Requisitos: statistical-analysis-ab-testing

## 1. Contexto e objetivo

Mostrar, de ponta a ponta, **como planejar, executar e analisar um teste A/B** para apoiar uma decisão de negócio, com rigor estatístico e explicação para quem não é da área.

- **Caso de negócio:** nos projetos anteriores (`retail-sales-eda` e `customer-analytics-sql`) chegou-se à mesma recomendação: reativar os clientes do grupo **Em risco** com uma campanha **medida por grupo de controle**. Este projeto mostra como fazer essa medição: *a mensagem de reativação aumenta de fato as compras, e vale lançá-la para todos?*
- **Pergunta de negócio:** devemos lançar a campanha de reativação para todos os clientes Em risco?
- **Público:** executivo de negócio, com pouca profundidade em dados. Quem avalia o portfólio também deve encontrar o método correto e o código claro.
- **Empresa real:** nenhum nome de empresa aparece no projeto. O projeto usa **dados simulados**, sem nenhum dado real de cliente.

## 2. Dados: experimento simulado

- Os dados são **gerados por código**, com semente fixa, e descrevem um experimento hipotético. Como o efeito verdadeiro é conhecido, dá para conferir se o método o encontra e mostrar poder e erros estatísticos.
- Os parâmetros do cenário (tamanho da base Em risco, ticket médio) vêm de **números agregados já publicados** nos projetos 1 e 2. Os demais (taxa base de reativação, efeito da campanha) são **premissas declaradas**, não medidas.
- Nenhum arquivo de cliente real é usado, e nada precisa ficar fora do Git.

## 3. Escopo

**Dentro:** planejamento (hipóteses, métrica, tamanho de amostra e poder), verificação do experimento (divisão correta entre grupos), teste de proporções, intervalo de confiança, tamanho do efeito, análise de receita por cliente, métrica de proteção, decisão de negócio e armadilhas comuns (espiar resultado antes da hora, amostra pequena).

**Fora:** testes bayesianos, correção formal para múltiplos testes, testes sequenciais formais e modelos causais com dados observacionais (ficam como evolução).

## 4. Requisitos funcionais

| ID | Requisito |
|---|---|
| RF-1 | Definir o plano do teste **antes** de ver os dados: hipótese nula e alternativa, métrica primária, métricas secundária e de proteção, nível de significância (α = 5%), poder (80%) e efeito mínimo relevante para o negócio. |
| RF-2 | Calcular o **tamanho de amostra** necessário e mostrar como ele muda com o efeito e o poder; confirmar que cabe na base disponível (25.662 clientes). |
| RF-3 | Simular o experimento: atribuição aleatória a controle e tratamento, com comportamento de compra (reativou ou não, valor gasto) e cancelamentos de inscrição. |
| RF-4 | Verificar a **saúde do experimento**: proporção entre grupos (teste de razão de amostras) e equilíbrio das características dos grupos antes do teste. |
| RF-5 | Analisar a métrica primária (taxa de reativação em 90 dias): diferença, **intervalo de confiança**, valor-p e tamanho do efeito (diferença absoluta e relativa). |
| RF-6 | Analisar a métrica secundária (receita por cliente em 90 dias, distribuição assimétrica): teste adequado, intervalo de confiança e comparação com uma alternativa robusta. |
| RF-7 | Analisar a métrica de proteção (cancelamento de inscrição) e decidir com uma **regra de decisão escrita antes do teste**. |
| RF-8 | Validar o método por simulação: (a) testes A/A, para a taxa de falso positivo ficar perto de 5%; (b) poder empírico, perto de 80%; (c) o efeito de **espiar o resultado** várias vezes antes do fim do teste. |
| RF-9 | Traduzir o resultado em decisão: lançar, não lançar ou ampliar o teste, com estimativa de receita incremental e suas incertezas. |
| RF-10 | Gerar um relatório HTML único e offline para executivos, e notebooks com todo o método e o código visíveis. |

## 5. Requisitos não funcionais

- **RNF-1 Reprodutibilidade:** semente fixa; `python main.py` recria os dados, executa os notebooks e gera o relatório com o mesmo resultado a cada vez.
- **RNF-2 Transparência:** todas as premissas do cenário são listadas e identificadas como premissas; o relatório diz que os dados são simulados.
- **RNF-3 Linguagem:** repositório, textos e relatórios em português; explicações sem jargão (valor-p, intervalo de confiança e poder explicados em uma frase).
- **RNF-4 Correção estatística:** pressupostos de cada teste verificados e registrados; nenhuma conclusão de "causa" sem a atribuição aleatória que a sustenta.
- **RNF-5 Privacidade:** por usar apenas dados simulados, não há dado pessoal; o nome de empresas reais não aparece.
- **RNF-6 Tamanho:** cada arquivo publicado com menos de 25 MB.

## 6. Critérios de aceite

1. `python main.py` roda do início ao fim e gera o relatório.
2. O tamanho de amostra calculado é confirmado por simulação: o poder empírico fica entre 77% e 83%.
3. Nos testes A/A, a taxa de falso positivo fica entre 4% e 6%.
4. O relatório responde "devo lançar?" com número, intervalo de confiança e limitação.
5. Os testes automatizados passam (funções estatísticas contra valores conhecidos).
6. O README permite reproduzir o projeto sem ajuda.

## 7. Decisões já tomadas

- Dados: **experimento simulado**, com cenário ligado aos projetos 1 e 2.
- Método: **teste A/B completo**, com abordagem clássica (frequentista).
- Entrega: **notebooks e relatório HTML** para executivos.

## 8. Perguntas em aberto

- **Premissas do cenário:** taxa base de reativação em 90 dias (proposta: 4%) e efeito esperado da campanha (proposta: +1 ponto percentual, de 4% para 5%). São premissas; o relatório mostra o que muda se forem diferentes.
- **Regra de decisão:** proposta de lançar se o limite inferior do intervalo de confiança da taxa de reativação for maior que zero **e** o cancelamento de inscrição não subir mais que 0,5 ponto percentual.
