# Comparação das cinco fases na escala s=16 — Etapa 287

## Configuração auditada

- Escala: s=16.
- Tempo: [-1,1].
- Partição inicial: 16 macrocélulas.
- Profundidade máxima: 5.
- Precisão: Arb, 70 dígitos.
- Algoritmo: seleção adaptativa cíclica, escore maximin, desempate e cache das Etapas 283–286.

## Resultados

| Fase | Chamadas | Cobertura | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 0 | 1612 | 9/16 | 162 | 120 | 0,01066911401600847 |
| 1 | 1564 | 8/16 | 142 | 132 | 0,003432642997393533 |
| 2 | 1540 | 9/16 | 142 | 128 | 0,005988173632624005 |
| 3 | 1510 | 9/16 | 141 | 124 | 0,003432642997393533 |
| 4 | 1588 | 9/16 | 146 | 132 | 0,003432642997393533 |

Fonte: log do job `phase-scale16-audit` da [CI 49717446764](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49717446764).

## Resultado metodológico

Nenhuma fase certificou a partição completa na profundidade 5. Fases 0, 2, 3 e 4 cobriram 9/16 macrocélulas; fase 1 cobriu 8/16. A fase 3 minimizou as chamadas (1510), enquanto a fase 0 teve a maior folga mínima entre as folhas certificadas. Não há dominância uniforme.

As folhas inconclusivas não constituem evidência de autovalor não positivo: significam apenas que o procedimento de enclosure/subdivisão não conseguiu certificá-las até a profundidade definida.

## Comparação de escalas

| Escala | Cobertura das fases | Inconclusivas |
|---:|---|---:|
| s=8 | Todas: 16/16 | 0 |
| s=12 | Todas: 16/16 | 0 |
| s=16 | 8/16 a 9/16 | 120 a 132 |

A cobertura integral observada em s=8 e s=12 não se estende automaticamente a s=16. A estratégia e a profundidade atuais apresentam uma limitação operacional nessa escala.

## Próxima investigação

Comparar, em s=16, profundidades 6 e eventualmente 7 para as fases com melhor desempenho, ou testar uma subdivisão adaptativa diferente. Cada aumento de profundidade deve ser tratado como novo experimento, com custos e resultados próprios. O objetivo é reduzir inconclusivas, não presumir que elas escondem instabilidade ou que serão necessariamente certificadas.

## Escopo

Os resultados valem apenas para o objeto intervalar, domínio, escala e truncagem efetivamente auditados. Não demonstram positividade temporal global do modelo físico completo nem permitem extrapolação para fora do domínio.

## Reprodutibilidade

- Verificador: `verificadores/etapa287_fases_escala16.py`.
- Workflow: `.github/workflows/etapa287.yml`.
- CI: [49717446764](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49717446764), sucesso, quatro testes aprovados.
