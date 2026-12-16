# Comparação das cinco fases na escala s=8 — Etapa 286

## Configuração

- Escala: s=8.
- Tempo: [-1,1].
- Partição: 16 macrocélulas.
- Profundidade máxima: 5.
- Precisão: Arb, 70 dígitos.
- Algoritmo: seleção adaptativa cíclica, escore maximin, desempate e cache da Etapa 283.

## Resultados certificados pelo verificador

| Fase | Chamadas | Cobertura | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 0 | 142 | 16/16 | 37 | 0 | 0,03510742397940234 |
| 1 | 118 | 16/16 | 33 | 0 | 0,01688747846251848 |
| 2 | 154 | 16/16 | 39 | 0 | 0,05591868044828222 |
| 3 | 154 | 16/16 | 39 | 0 | 0,05651801562093423 |
| 4 | 142 | 16/16 | 37 | 0 | 0,03510742397940234 |

Fonte: log do job `phase-scale8-audit` da [CI 49717261959](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49717261959).

## Interpretação operacional

A fase 1 minimiza o número de chamadas (118), mas também apresenta a menor folga mínima entre as cinco fases. A fase 3 maximiza a folga mínima (aproximadamente 0,05651802), ao custo de 154 chamadas. A fase 2 fica próxima da fase 3 em folga, também com 154 chamadas. Fases 0 e 4 coincidem nos indicadores exibidos nesta execução.

Portanto, a fase preferível depende do objetivo: economia computacional favorece fase 1; maximização da folga mínima favorece fase 3.

## Comparação entre escalas

Na Etapa 285 (s=12), as cinco fases também cobriram 16/16 macrocélulas sem inconclusivas na profundidade 5. A fase 1 minimizou chamadas em ambas as escalas. A fase com maior folga mínima, porém, foi fase 1/2 em s=12 e fase 3 em s=8. A estabilidade da cobertura nos dois pontos testados não implica dominância universal de uma fase nem prova de cobertura para escalas intermediárias ou maiores.

## Escopo e limitações

A certificação refere-se exclusivamente ao objeto matemático, domínio, partição, escala e profundidade efetivamente processados pelo verificador. Não demonstra positividade temporal global de um modelo não truncado, nem permite extrapolação para fora do domínio examinado.

## Reprodutibilidade

- Verificador: `verificadores/etapa286_fases_escala8.py`.
- Workflow: `.github/workflows/etapa286.yml`.
- CI: [49717261959](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49717261959), sucesso, quatro testes aprovados.
