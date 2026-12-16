# Sensibilidade das ordens candidatas à profundidade — Etapa 278

## Pergunta
A vantagem relativa observada entre as ordens 23401 e 34012 na Etapa 277 persiste quando o limite de profundidade aumenta de 6 para 7?

## Protocolo
- Escala s=12 e 16 macrocélulas temporais em [-1,1].
- Mesmas duas ordens da Etapa 277: 23401 e 34012.
- Profundidade máxima 7, mantendo Arb/python-flint 0.9.0 e o critério Gershgorin.
- Métricas: macrocélulas integralmente cobertas, folhas certificadas, inconclusivas e menor limite inferior entre folhas certificadas.

## Hipótese operacional
A ordem 34012 poderá preservar vantagem de cobertura, enquanto 23401 poderá preservar limites locais maiores. A execução deve decidir; não se presume monotonicidade das métricas agregadas.

## Resultado
Pendente da execução e inspeção dos logs da CI. Nenhum resultado é antecipado.

## Limites
A comparação é de custo/cobertura do procedimento intervalar aplicado à Hessiana truncada da Etapa 254. O menor limite inferior refere-se somente às folhas certificadas. Folhas inconclusivas não provam instabilidade; não se demonstra estabilidade dinâmica completa.
