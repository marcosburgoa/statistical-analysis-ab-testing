# Aprendizados: statistical-analysis-ab-testing

Cinco lições para fixar depois de ler o projeto. O porquê técnico de cada escolha está em `docs/specs/decisoes.md`.

1. **Decida as regras antes de olhar o resultado.** Hipótese, métrica, tamanho de amostra e regra de decisão foram fixados antes. Isso impede escolher a conclusão que mais agrada.
2. **"Inconclusivo" é um resultado válido.** A diferença foi de +0,53 ponto percentual, com faixa de −0,17 a +1,24, que inclui zero. A resposta honesta é ampliar o teste.
3. **Espiar o resultado antes da hora infla o erro.** Olhar 10 vezes elevou o falso positivo a 18,2%, contra os 5% esperados.
4. **Valide o método, não só o resultado.** Testes A/A, poder e cobertura dos intervalos mostraram que o método funciona como prometido (falso positivo de 4,1%, poder de 80,1%).
5. **Confira o experimento antes de analisar.** Tamanhos dos grupos fora do esperado (SRM) indicam um problema de coleta que invalida qualquer conclusão.

Termos desconhecidos? Procure em [`GLOSSARIO.md`](GLOSSARIO.md).
