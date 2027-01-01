# Tarefas: statistical-analysis-ab-testing

## Fase 0: preparação
- [x] **T0.1** Estrutura de pastas, `.gitignore`, `requirements.txt` (`numpy`, `pandas`, `scipy`, `statsmodels`, `plotly`, `jupyter`, `pytest`). *Pronto quando:* `pytest` roda.
- [x] **T0.2** `src/utils.py` (semente, caminhos, tema dos gráficos).

## Fase 1: estatística e simulação
- [x] **T1.1** `src/estatistica.py`: tamanho de amostra, teste z de proporções, intervalos (Wald e Wilson), h de Cohen, SRM. *Pronto quando:* testes contra valores conhecidos passam.
- [x] **T1.2** `src/simular.py`: experimento com semente fixa e variante com problema de proporção plantado. *Pronto quando:* mesmos dados a cada execução.

## Fase 2: notebooks
- [x] **T2.1** `00_planejamento.ipynb`: plano pré-registrado, tabela e curva de tamanho de amostra.
- [x] **T2.2** `01_experimento_e_saude.ipynb`: simulação, SRM e equilíbrio dos grupos; caso com SRM violado.
- [x] **T2.3** `02_analise_resultados.ipynb`: primária, secundária, proteção, decisão e receita incremental.
- [x] **T2.4** `03_validacao_simulacao.ipynb`: A/A, poder empírico e espiar o resultado (Monte Carlo).

## Fase 3: relatório e fechamento
- [x] **T3.1** `src/gerar_relatorio.py` e `reports/relatorio.html`; conferir no navegador.
- [x] **T3.2** `main.py`, testes e README em português.
- [ ] **T3.3** Conferir critérios de aceite; commit e PR (publicação via Chrome, com confirmação).

## Decisões
- Premissas do cenário e regra de decisão aprovadas como propostas; ver `decisoes.md`.
