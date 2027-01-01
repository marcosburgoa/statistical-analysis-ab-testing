# Design: statistical-analysis-ab-testing

## 1. Visão geral

```
src/simular.py   gera o experimento (dados simulados, semente fixa)
src/estatistica.py   funções do método (poder, testes, intervalos), testadas contra valores conhecidos
notebooks/00 → 01 → 02 → 03   planejamento, saúde do experimento, análise, validação por simulação
src/gerar_relatorio.py   reports/relatorio.html
```

O Python faz tudo: simulação, estatística e gráficos. Os números do relatório vêm dos notebooks, por arquivos JSON em `reports/data/`.

## 2. Cenário simulado

| Item | Valor | Origem |
|---|---|---|
| Clientes elegíveis (grupo Em risco) | 25.662 | Projeto 2 (número agregado publicado) |
| Ticket médio por compra | R$ 135 | Projeto 2 (ticket do grupo Em risco) |
| Taxa base de reativação em 90 dias | 4,0% | **Premissa** |
| Efeito verdadeiro da campanha | +1,0 ponto percentual (5,0%) | **Premissa** (valor conhecido, só para validar o método) |
| Receita por cliente reativado | Lognormal com média perto do ticket e compras de 1 a 3 | **Premissa** |
| Cancelamento de inscrição | 1,0% no controle; 1,3% no tratamento | **Premissa** |
| Atribuição | Aleatória 50/50, com semente fixa | Desenho do teste |

O experimento também inclui uma **verificação de saúde** com problema plantado em uma variante opcional (proporção 50/50 violada), para mostrar como o teste de razão de amostras (SRM) o detecta.

## 3. Métricas e plano pré-registrado

- **Primária:** taxa de reativação em 90 dias (proporção de clientes com ao menos uma compra).
- **Secundária:** receita por cliente em 90 dias (inclui zeros; distribuição muito assimétrica).
- **Proteção (guardrail):** taxa de cancelamento de inscrição nas mensagens.
- α = 5% bilateral; poder 80%; efeito mínimo relevante = +1 ponto percentual (+25% relativo).
- **Regra de decisão** escrita antes de olhar os resultados (ver `requirements.md`, seção 8).

## 4. Métodos

1. **Tamanho de amostra:** `statsmodels` (`NormalIndPower` com tamanho de efeito de Cohen h) e conferência pela fórmula fechada para duas proporções. Tabela e curva: n contra efeito e contra poder.
2. **Saúde do experimento:** teste qui-quadrado de razão de amostras (SRM) e diferença padronizada das características observáveis (valor histórico, recência) entre os grupos.
3. **Proporções:** teste z de duas proporções, diferença com intervalo de confiança (Wald e Wilson/Newcombe para conferir), risco relativo e tamanho do efeito (h de Cohen).
4. **Receita por cliente:** teste t de Welch e **Mann-Whitney** como conferência; intervalo de confiança da diferença por **bootstrap** como verificação (só como checagem do teste principal).
5. **Decisão:** receita incremental estimada = diferença de receita por cliente × clientes elegíveis, com intervalo.
6. **Validação por simulação (Monte Carlo):**
   - 2.000 testes A/A: taxa de falso positivo esperada perto de 5%.
   - 2.000 testes A/B com o efeito verdadeiro: poder esperado perto de 80%.
   - Espiar o resultado em 10 momentos e parar no primeiro "significativo": mostra a inflação do falso positivo (bem acima de 5%).

## 5. Estrutura do repositório

```
notebooks/
  00_planejamento.ipynb       hipóteses, métricas, tamanho de amostra e poder
  01_experimento_e_saude.ipynb    simulação, SRM e equilíbrio dos grupos
  02_analise_resultados.ipynb     primária, secundária, proteção e decisão
  03_validacao_simulacao.ipynb    A/A, poder empírico e efeito de espiar
src/
  simular.py   estatistica.py   gerar_relatorio.py   utils.py
tests/   testes das funções estatísticas contra valores conhecidos
reports/ relatorio.html e data/*.json
docs/    specs e decisões
main.py
```

## 6. Relatório para executivos

1. **Decisão:** uma frase ("lançar", "não lançar" ou "ampliar o teste") com o número principal.
2. **O que testamos e como** (em linguagem simples, com a premissa de dados simulados em destaque).
3. **Resultado:** diferença entre os grupos com faixa de incerteza, em gráfico.
4. **Quanto vale:** receita incremental estimada, com intervalo.
5. **Riscos:** métrica de proteção e limitações.
6. **Por que confiar no método:** resultados das simulações (falso positivo e poder), e o aviso sobre espiar resultados.
7. **Como refazer com dados reais.**

## 7. Riscos

| Risco | Mitigação |
|---|---|
| Parecer um estudo real por usar cenário ligado ao varejo | Aviso de "dados simulados" no topo do relatório e no README; premissas rotuladas |
| Resultado "bom demais" por conhecermos o efeito | Semente e plano fixados antes; validação por A/A e poder empírico |
| Conclusão sensível a uma semente | Relatório mostra a variação do resultado com várias sementes |
| Erros nas funções estatísticas | Testes contra valores publicados e contra `scipy`/`statsmodels` |
