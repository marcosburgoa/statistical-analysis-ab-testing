# Glossário para quem está começando

Cada termo tem uma frase e um exemplo, sem fórmula. Os mesmos termos valem para os cinco projetos do portfólio; a coluna **Onde** diz em qual projeto ele aparece.

Projetos: **EDA** = retail-sales-eda · **SQL** = customer-analytics-sql · **A/B** = statistical-analysis-ab-testing · **Preço** = house-price-prediction · **Churn** = customer-churn-prediction

## Dados e limpeza

| Termo | O que é | Exemplo | Onde |
|---|---|---|---|
| Valor ausente | Campo vazio. Não é zero: é "não sabemos". | Cliente sem idade registrada. | todos |
| Duplicata | Mesma linha repetida por erro. | A mesma compra gravada duas vezes. | EDA, SQL, Churn |
| Outlier (valor extremo) | Valor muito fora do comum. Pode ser erro ou pode ser real. | Uma compra 50 vezes maior que a média. | EDA, Preço |
| Dado agregado | Número que resume muitas pessoas (média, total). Não identifica ninguém. | "Clientes da classe A compram 3 vezes ao ano." | todos |
| Grupo pequeno (menos de 30) | Grupo pequeno demais para mostrar sem risco de identificar alguém ou de enganar. Fica escondido. | Um perfil com 12 clientes não aparece na tabela. | todos |
| Dado simulado ou sintético | Gerado por código, não coletado. Serve para treinar com a resposta conhecida. | Os 12 mil imóveis do projeto de preços. | A/B, Preço, Churn |
| Semente (*seed*) | Número que fixa o sorteio do computador. Com a mesma semente, o resultado se repete. | `semente = 42` | A/B, Preço, Churn |

## Segmentar e resumir

| Termo | O que é | Exemplo | Onde |
|---|---|---|---|
| RFM | Três perguntas sobre cada cliente: quando comprou por último (Recência), quantas vezes (Frequência) e quanto gastou (Valor). | Quem comprou ontem, muitas vezes e gastou muito é "Campeão". | SQL |
| Quintil | Divisão em 5 partes iguais, da menor para a maior. | Os 20% que mais gastam ganham nota 5. | SQL |
| Pareto | Poucos itens respondem por boa parte do total. | 10% dos clientes geram 36% da receita. | EDA, SQL |
| Ticket médio | Valor médio por compra. | R$ 156 na loja física. | EDA, SQL, A/B |
| Associação x causa | Duas coisas andam juntas, mas uma não prova que causa a outra. | Quem tem o programa de fidelidade gasta mais, mas talvez já gastasse mais antes. | todos |

## Experimento (teste A/B)

| Termo | O que é | Exemplo | Onde |
|---|---|---|---|
| Teste A/B | Comparar dois grupos sorteados: um recebe a novidade, outro não. | Campanha contra nada. | A/B |
| Grupo de controle | O grupo que não recebe a novidade. É a base de comparação. | Clientes que ficaram sem campanha. | A/B, SQL |
| p-valor | Quão surpreendente seria o resultado se a novidade não tivesse efeito. Quanto menor, mais surpreendente. | p = 0,03: só 3% das vezes veríamos isso por acaso. | A/B |
| Intervalo de confiança | Faixa provável para o efeito verdadeiro. | "Entre −0,2 e +1,2 ponto percentual." Se inclui zero, não dá para afirmar efeito. | A/B |
| Poder estatístico | Chance de o teste enxergar um efeito que existe. | Poder de 80%: em 8 de 10 testes o efeito real aparece. | A/B |
| Teste A/A | Testar dois grupos iguais, só para ver se o método não "inventa" diferença. | Deve dar falso positivo em cerca de 5% das vezes. | A/B |
| SRM (razão de amostras) | Alerta de que os grupos saíram com tamanhos diferentes do planejado. | Esperava 50/50, saiu 54/46: algo no sorteio falhou. | A/B |
| Espiar o resultado (*peeking*) | Olhar o teste várias vezes e parar quando "deu certo". Aumenta falso positivo. | Sobe de 5% para 18% de falsos positivos. | A/B |
| Bootstrap | Repetir a análise sorteando de novo os próprios dados, para ver a variação. | 1.000 reamostragens dão a faixa do resultado. | A/B, Churn |
| Newcombe, Welch, Mann-Whitney | Nomes de métodos estatísticos: faixa para proporções (Newcombe), comparação de médias (Welch) e comparação por ordem, sem supor formato (Mann-Whitney). | Você não precisa decorar; o notebook explica quando cada um serve. | A/B |

## Modelos

| Termo | O que é | Exemplo | Onde |
|---|---|---|---|
| Regressão | Modelo que prevê um número. | O preço de um imóvel. | Preço |
| Classificação | Modelo que prevê uma categoria ou um sim/não. | O cliente vai sair? | Churn |
| Regressão linear e logística | A linear prevê número; a logística prevê probabilidade de sim/não. Ambas são simples e fáceis de explicar. | Ponto de partida antes de modelos mais complexos. | Preço, Churn |
| Gradient Boosting | Muitas árvores de decisão pequenas, cada uma corrigindo o erro da anterior. Costuma ser mais preciso. | Modelo principal de preços e de churn. | Preço, Churn |
| Hiperparâmetro | Ajuste do modelo que você escolhe antes de treinar. | Quantas árvores usar. | Preço, Churn |
| Treino, validação, teste | Treino ensina; validação escolhe ajustes; teste dá a nota final e só é aberto uma vez. | Como prova final que o modelo nunca viu. | Preço, Churn |
| Validação cruzada | Repetir treino e avaliação em partes diferentes dos dados, para ter uma nota mais confiável. | 5 rodadas, cada uma guardando um quinto para avaliar. | Preço |
| Vazamento (*leakage*) | O modelo "espia" a resposta ou o futuro sem perceber. Dá nota alta e falha na vida real. | Usar a data da saída do cliente para prever a saída. | Preço, Churn |
| Janela temporal | Treinar no passado e testar no futuro, em vez de embaralhar as linhas. | Treino de out a mai, teste em ago e set. | Churn |
| Sobreajuste (*overfitting*) | O modelo decora os dados de treino e vai mal em dados novos. | Nota 100% no treino e 60% no teste. | Preço, Churn |

## Medir o modelo

| Termo | O que é | Exemplo | Onde |
|---|---|---|---|
| Erro percentual mediano | Quanto o modelo erra, em %, no caso típico. | 9,5%: o preço previsto foge 9,5% do real. | Preço |
| Taxa-base | A proporção geral de "sim" nos dados. É o palpite mais simples. | 1% dos clientes saem por mês. | Churn |
| Classe rara | Quando o "sim" é raro. Acertar 99% dizendo "ninguém sai" não vale nada. | Churn de 1%. | Churn |
| AUC-PR | Nota da lista de maior risco. Quanto maior, melhor. Compare sempre com a taxa-base. | 0,227 contra 0,0096 da taxa-base é 23 vezes melhor. | Churn |
| AUC-ROC | Chance de o modelo dar nota maior a quem saiu do que a quem ficou. 0,5 é sorte; 1,0 é perfeito. | 0,83. | Churn |
| Captura (recall) no topo | Que parte dos "sim" está entre os 10% de maior risco. | 56% das saídas estão nos 10% de maior risco. | Churn |
| Lift | Quantas vezes o grupo de risco supera a média. | Lift 5,6: taxa 5,6 vezes maior que a média. | Churn |
| Calibração | As probabilidades batem com a realidade. | Dos que recebem "5% de risco", uns 5 em 100 saem. | Churn |
| Brier | Erro médio das probabilidades. Quanto menor, melhor. | 0,0083. | Churn |
| Faixa provável (conformal) | Em vez de um número, uma faixa que cobre o valor real na frequência prometida. | Faixa de 80% que contém o preço real em cerca de 80% dos imóveis. | Preço |
| Regressão quantílica | Modelo que prevê direto um limite inferior e um superior. | Comparação com a faixa conformal. | Preço |
| Importância por permutação | Embaralha uma informação e mede quanto o modelo piora. Quanto mais piora, mais a informação importava. | Localização pesou 42%. | Preço, Churn |

## Decisão

| Termo | O que é | Exemplo | Onde |
|---|---|---|---|
| Valor esperado | Ganho médio de uma decisão, somando chances e valores. | Risco x chance de a oferta funcionar x valor do cliente, menos o custo da oferta. | Churn |
| Premissa | Suposição declarada que não foi medida. | "A oferta funciona em 20% dos casos." | A/B, Preço, Churn |
| Churn | Cliente que deixa de usar o serviço. | Cancelamento ou portabilidade. | Churn |
