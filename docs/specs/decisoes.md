# Decisões tomadas durante a execução

1. **Semente 42 mantida, mesmo com resultado inconclusivo.** A semente foi fixada antes de ver os resultados. O teste saiu inconclusivo (+0,53 p.p., faixa de −0,17 a +1,24), o que acontece em cerca de 1 de cada 5 testes com poder de 80%. Trocar de semente para obter um "lançar" seria manipulação; o relatório usa o resultado como saiu e mostra, em 200 repetições, a distribuição das decisões (73% lançar, 14% inconclusivo, 12% não lançar por cancelamento, 2% sem efeito relevante).
2. **Intervalo de Newcombe como principal** para a diferença de proporções (taxas perto de 4%); Wald mostrado para comparação. Os dois ficam a menos de 0,1 ponto um do outro.
3. **Tamanho de amostra:** fórmula fechada (6.745 por grupo), conferida com `statsmodels` (diferença menor que 1%). Restam 12.172 clientes para o lançamento posterior.
4. **Cancelamento de inscrição** simulado com 1,0% no controle e 1,3% no tratamento. Nesta semente o aumento ficou em +0,49 p.p., colado no limite de 0,5: o relatório destaca que há aumento detectável e que merece acompanhamento.
5. **Bootstrap só como conferência** do teste de Welch para a receita, com 2.000 reamostragens.
6. **Receita incremental** = diferença de receita por cliente × clientes ainda não tratados, com o intervalo do teste de Welch. Inclui zero nesta semente, e o relatório mostra isso.
7. **Bayesiano, correção para múltiplos testes e testes sequenciais** ficaram fora do escopo, como combinado.
8. **Regra de decisão** como proposta na spec: lançar se o limite inferior do IC de reativação for > 0 e o aumento de cancelamento for ≤ 0,5 p.p.
9. **Testes automatizados** conferem os critérios de aceite: poder empírico entre 77% e 83%, falso positivo A/A entre 4% e 6%, SRM detecta o problema plantado, relatório marcado como simulado e sem termos proibidos.
