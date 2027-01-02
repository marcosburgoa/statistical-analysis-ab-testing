# statistical-analysis-ab-testing

Como planejar, executar e analisar um **teste A/B** para decidir com rigor estatístico: *a campanha de reativação deve ser lançada para todos os clientes Em risco?*

> **Dados simulados.** O experimento é hipotético, gerado por código com semente fixa. Os números de cenário (25.662 clientes elegíveis, ticket médio) vêm dos projetos [`retail-sales-eda`](https://github.com/marcosburgoa/retail-sales-eda) e [`customer-analytics-sql`](https://github.com/marcosburgoa/customer-analytics-sql); a taxa base de reativação (4%) e o efeito da campanha (+1 ponto percentual) são **premissas declaradas**, não medidas. Não há dados de clientes reais.

## Por onde começar

1. Leia [`docs/RESUMO.md`](docs/RESUMO.md): meia página com a pergunta, o método e o resultado.
2. Abra `reports/relatorio.html` no navegador (não abra no editor de texto).
3. Leia `notebooks/` na ordem 00, 01, 02, 03. Eles são o caminho de aprendizado: mostram o raciocínio passo a passo.
4. Ficou em dúvida com um termo? Procure em [`docs/GLOSSARIO.md`](docs/GLOSSARIO.md).
5. Só depois, se quiser ver como foi feito por dentro, abra `src/` e `main.py`.

## O que o projeto mostra

1. **Plano antes dos dados:** hipóteses, métrica principal, métrica de proteção, tamanho de amostra e regra de decisão (`notebooks/00`).
2. **Saúde do experimento:** teste de razão de amostras (SRM) e equilíbrio dos grupos, com um caso de erro plantado (`notebooks/01`).
3. **Análise:** teste de proporções com intervalo de confiança (Newcombe e Wald), receita por cliente (Welch, Mann-Whitney e bootstrap), cancelamentos e decisão (`notebooks/02`).
4. **Validação do método por simulação:** testes A/A (falso positivo), poder empírico, o efeito de espiar o resultado e a variação do resultado entre repetições (`notebooks/03`).
5. **Relatório para executivos:** [`reports/relatorio.html`](reports/relatorio.html), arquivo único e offline, em linguagem simples.

## Resultado principal (semente 42)

| | Controle | Campanha |
|---|---|---|
| Reativação em 90 dias | 4,24% | 4,77% |
| Diferença | +0,53 p.p. (faixa de 95%: −0,17 a +1,24) | |
| Cancelamento de inscrição | 0,87% | 1,36% (+0,49 p.p., limite de 0,5) |

Como ler: p.p. = pontos percentuais. A "faixa de 95%" mostra onde a diferença verdadeira provavelmente está; se ela inclui 0, os dados não separam a campanha do acaso. Termos explicados em [`docs/GLOSSARIO.md`](docs/GLOSSARIO.md).

**Decisão pela regra pré-definida: inconclusivo, ampliar o teste.** A faixa provável inclui zero e também o efeito mínimo de +1 ponto, então os dados não decidem. Esse desfecho é esperado em parte das vezes: repetindo o teste 200 vezes, a regra leva a "lançar" em 73% delas, e a 27% restantes é o preço de um poder de 80% com amostra fixa. O resultado desta semente foi mantido como saiu, sem escolher uma semente mais favorável.

Validação do método (2.000 repetições): falso positivo em testes A/A de 4,1% (esperado 5%), poder empírico de 80,1% (esperado 80%), intervalos de confiança que acertam o efeito verdadeiro em 94,5% das vezes e falso positivo de 18,2% quando se espia o resultado 10 vezes.

## Como reproduzir

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py        # executa os 4 notebooks e gera reports/relatorio.html
python -m pytest      # funções estatísticas, critérios de aceite e privacidade
```

Tudo é simulado com semente fixa (`src/utils.py`): o resultado é o mesmo a cada execução.

## Estrutura

```
notebooks/   00 planejamento · 01 experimento e saúde · 02 análise · 03 validação por simulação
src/         estatistica.py (funções testadas) · simular.py · analise.py · gerar_relatorio.py · utils.py
tests/       funções estatísticas contra valores conhecidos e contra scipy/statsmodels
reports/     relatorio.html e data/*.json (números que alimentam o relatório)
docs/specs/  requisitos, design, tarefas e decisões
main.py
```

## Desenvolvimento orientado a especificação

Os requisitos, o design e as tarefas em `docs/specs/` foram escritos e aprovados antes do código; as decisões tomadas durante a execução estão em `docs/specs/decisoes.md`.

## Para fixar

- Cinco lições do projeto: [`docs/APRENDIZADOS.md`](docs/APRENDIZADOS.md).
- Testes para ler como exemplo (os nomes são frases): `tests/test_estatistica.py::test_tamanho_amostra_bate_com_statsmodels` e `tests/test_estatistica.py::test_aa_falso_positivo_perto_de_5_por_cento`.

## Privacidade

- A base bruta nunca entra no repositório; os dados são gerados por código ou ficam fora do Git.
- Regra de rotina nos cinco projetos: dados brutos e arquivos tratados nunca vão para o Git (o `.gitignore` é o mesmo em todos), e só tabelas agregadas, sem grupos pequenos, são publicadas.

## Limitações

- Dados simulados: o projeto demonstra o **método**, não mede o efeito de uma campanha real.
- A métrica é receita, não lucro; o custo da campanha não foi modelado.
- Só abordagem clássica (frequentista) e um único momento de análise; testes sequenciais, bayesianos e correção para múltiplos testes ficam como evolução.
