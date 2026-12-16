# Triagem limitada da ordem de bisseção — Etapa 276

## Motivação
A Etapa 275 manteve cinco ordens cíclicas, duas escalas e profundidade máxima 10, com execução prolongada sem conclusão observável. A Etapa 276 compara as ordens sob orçamento uniforme, sem substituir nem reinterpretar a execução da Etapa 275.

## Protocolo
- Escala: s=12.
- 16 macrocélulas temporais em [-1,1].
- Cinco rotações cíclicas da ordem (tempo, x, y, z, h).
- Profundidade máxima: 4.
- Backend Arb/python-flint 0.9.0 e critério Gershgorin.
- Limite teórico: até 31 nós por macrocélula; 496 nós por ordem, 2.480 nós nas cinco ordens.

## Resultados CI
Execução [49707033573](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49707033573), job `153118074468`, concluída com sucesso; quatro testes aprovados.

| Ordem | Macrocélulas cobertas | Folhas certificadas | Folhas inconclusivas | Menor limite inferior |
|---|---:|---:|---:|---:|
| 01234 | 10/16 | 37 | 96 | 0.004146460335078951 |
| 12340 | 8/16 | 24 | 120 | 0.004401727047125837 |
| 23401 | 8/16 | 26 | 128 | 0.033093797527287500 |
| 34012 | 10/16 | 48 | 96 | 0.024703619228935212 |
| 40123 | 8/16 | 20 | 120 | 0.004146460102248307 |

A ordem 34012 obteve, nesta triagem, maior número de folhas certificadas e empatou na maior cobertura de macrocélulas (10/16), com limite inferior mínimo 0.0247036. A ordem 23401 apresentou o maior menor-limite entre as folhas certificadas (0.0330938), mas cobriu apenas 8/16 macrocélulas e teve 128 folhas inconclusivas. Portanto, não há uma ordem dominante em todas as métricas. A ordem 34012 é candidata razoável para refinamento exploratório, não uma escolha matematicamente ótima.

## Interpretação
Uma folha só conta como certificada quando todos os limites inferiores intervalares de Gershgorin são estritamente positivos. Folhas inconclusivas não são evidência de instabilidade. O menor limite reportado é o menor limite inferior entre folhas aceitas, não o menor autovalor global exato. O orçamento limita a profundidade, mas a contagem reportada de folhas não deve ser confundida com o número máximo teórico de nós.

## Escopo e limitações
O experimento avalia apenas a Hessiana truncada herdada da Etapa 254, no domínio e nas escalas declarados. Não demonstra estabilidade dinâmica completa nem positividade fora da cobertura certificada. A triagem limitada não substitui a execução integral da Etapa 275.
