# Cobertura adaptativa no espaço de amplitudes — Etapa 273

## Objetivo
Reduzir a dependência intervalar que limitou o critério de Gershgorin e a fatoração LDL nas Etapas 271–272, subdividindo as quatro amplitudes independentes, em vez de refinar somente o tempo.

## Método
Cada caixa temporal é combinada com o cubo de amplitudes [-s,s]^4. O algoritmo bisseta sucessivamente as quatro coordenadas em aritmética racional exata e avalia cada subcaixa com Arb. Uma caixa temporal só é considerada integralmente coberta se todas as folhas de amplitude forem certificadas por Gershgorin.

## Configuração executada
- Tempo [-1,1] em 16 células.
- Escalas s=8,12,16.
- Precisão Arb: 70 dígitos.
- Profundidade máxima: 8, com subdivisão cíclica das quatro amplitudes.

## Resultado da CI
Workflow: [Etapa 273 — execução 49702317667](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49702317667)

A execução terminou com sucesso; os cinco testes passaram. Saída numérica:

| Escala | Células temporais totalmente cobertas | Folhas certificadas | Folhas inconclusivas | Menor limite inferior positivo reportado |
|---:|---:|---:|---:|---:|
| s=8 | 16/16 | 53 | 0 | 0,0523475004 |
| s=12 | 11/16 | 416 | 320 | 0,0021466709 |
| s=16 | 7/16 | 478 | 1360 | 0,0044678702 |

A caixa conjunta t∈[-1,1], amplitudes [-8,8]^4 ficou integralmente coberta. O método adaptativo em quatro amplitudes ampliou a cobertura em relação à subdivisão exclusivamente temporal testada na Etapa 270. Para s=12 e s=16, a cobertura permanece parcial.

## Interpretação
Os limites positivos são certificados por Gershgorin com aritmética de bolas Arb, dentro do modelo e da Hessiana truncada implementados. Uma célula temporal só é declarada coberta quando todas as suas folhas de amplitude foram certificadas.

Folhas inconclusivas não demonstram autovalor negativo, indefinição ou instabilidade. Os resultados não provam estabilidade dinâmica completa, não validam a truncagem como teoria física completa e não se estendem a tempos ou amplitudes fora das caixas explicitamente cobertas.

## Limites de auditoria
A execução usa python-flint 0.9.0/Arb e a reconstrução simbólica herdada da Etapa 254. A independência do motor intervalar não equivale a uma derivação física independente. Permanecem auditáveis a tradução das expressões simbólicas para Arb, as hipóteses de enclosure e a validade física da truncagem.

## Estado
Etapa 273 homologada quanto à execução reprodutível e aos resultados acima, com CI aprovada. O resultado integral novo é a positividade certificada da Hessiana truncada na caixa temporal [-1,1] × [-8,8]^4, sob as hipóteses computacionais declaradas.
