# Cobertura adaptativa no espaço de amplitudes — Etapa 273

## Objetivo
Reduzir a dependência intervalar que limitou o critério de Gershgorin e a fatoração LDL nas Etapas 271–272, subdividindo as quatro amplitudes independentes, em vez de refinar somente o tempo.

## Método
Cada caixa temporal é combinada com o cubo de amplitudes [-s,s]^4. O algoritmo bisseta sucessivamente as quatro coordenadas em aritmética racional exata e avalia cada subcaixa com Arb. Uma caixa temporal só é considerada integralmente coberta se todas as folhas de amplitude forem certificadas por Gershgorin.

## Escopo experimental
Tempo [-1,1] em 16 células; escalas s=8,12,16; precisão Arb 70 dígitos; profundidade máxima 8, com subdivisão cíclica das quatro amplitudes.

## Estado
Aguardando CI e inspeção dos logs. Nenhuma cobertura é declarada antes da execução.

## Limites
Folhas inconclusivas não demonstram autovalor negativo. A certificação se refere à Hessiana truncada implementada, não à estabilidade dinâmica completa.
