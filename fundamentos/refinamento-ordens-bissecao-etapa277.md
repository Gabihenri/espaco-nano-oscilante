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

## Resultado homologado
CI [49708173124](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49708173124), job 153121860018, concluída com sucesso. Os quatro testes passaram; os valores abaixo foram extraídos dos logs do job.

| Ordem | Macrocélulas cobertas | Folhas certificadas | Folhas inconclusivas | Menor limite inferior |
|---|---:|---:|---:|---:|
| 23401 | 10/16 | 90 | 384 | 0.0247036192289352123 |
| 34012 | 11/16 | 296 | 136 | 0.00022074526837590036 |

## Interpretação
A ordem 34012 melhora a cobertura em uma macrocélula e produz mais folhas certificadas, além de reduzir o número de folhas inconclusivas. Entretanto, a ordem 23401 mantém um menor limite inferior cerca de duas ordens de grandeza maior entre as folhas que conseguiu certificar. Portanto, não há dominância total: 34012 favorece cobertura/volume de certificação; 23401 favorece o limite local das folhas aceitas.

Em relação à triagem de profundidade 4, 34012 passa de 10/16 para 11/16 macrocélulas cobertas; 23401 permanece em 10/16. O refinamento mais profundo não elimina a incompletude do domínio.

## Interpretação e limites
O menor limite é local às folhas certificadas, não é o menor autovalor global exato. Folhas inconclusivas não provam instabilidade. O estudo refere-se exclusivamente à Hessiana truncada da Etapa 254, não à estabilidade dinâmica completa nem a pontos fora da cobertura certificada. Não há escolha automática de ordem ótima.
