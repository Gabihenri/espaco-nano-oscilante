# Refinamento comparativo das ordens candidatas — Etapa 277

## Motivação
A Etapa 276 não identificou uma ordem dominante em todas as métricas. As ordens 23401 e 34012 se destacaram em critérios diferentes. Esta etapa aprofunda somente essas duas candidatas, mantendo o domínio e a escala constantes.

## Protocolo
- Escala s=12.
- 16 macrocélulas temporais em [-1,1].
- Ordens 23401 e 34012.
- Profundidade máxima 6 (contra 4 na triagem).
- Backend Arb/python-flint 0.9.0; critério Gershgorin.
- Comparação das mesmas métricas: cobertura integral por macrocélula, folhas certificadas, inconclusivas e menor limite inferior entre folhas certificadas.

## Hipótese de trabalho
A ordem 34012 pode manter vantagem em cobertura e quantidade de folhas certificadas; a ordem 23401 pode manter limites inferiores locais mais altos. Isso é hipótese operacional, não resultado antecipado.

## Interpretação e limites
Não há escolha automática de ordem ótima. Folhas inconclusivas não provam instabilidade. O menor limite é local às folhas certificadas. O estudo refere-se exclusivamente à Hessiana truncada da Etapa 254, não à estabilidade dinâmica completa nem a pontos fora da cobertura certificada.
