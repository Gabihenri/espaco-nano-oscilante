# Sensibilidade das ordens candidatas à profundidade — Etapa 278

## Pergunta
A vantagem relativa entre as ordens 23401 e 34012 observada na Etapa 277 persiste ao elevar a profundidade máxima de 6 para 7?

## Protocolo
- Escala s=12 e 16 macrocélulas temporais em [-1,1].
- Ordens 23401 e 34012.
- Profundidade máxima 7.
- Backend Arb/python-flint 0.9.0; critério Gershgorin.

## Resultado homologado
CI [49709274183](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49709274183), job 153125512581, concluída com sucesso; quatro testes passaram. Os resultados foram extraídos dos logs:

| Ordem | Macrocélulas cobertas | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---|---:|---:|---:|---:|
| 23401 | 11/16 | 586 | 272 | 0.00022074526837590036 |
| 34012 | 11/16 | 296 | 272 | 0.00022074526837590036 |

## Comparação com a Etapa 277
A ordem 23401 avançou de 10/16 para 11/16 macrocélulas cobertas e de 90 para 586 folhas certificadas. A ordem 34012 manteve 11/16 macrocélulas, 296 folhas certificadas e reduziu inconclusivas de 136 para 272? A contagem registrada na etapa 277 era 136; portanto, nesta profundidade há mais folhas não resolvidas no resultado agregado. Ambas agora apresentam o mesmo menor limite inferior reportado. A vantagem local que 23401 apresentava em profundidade 6 não persiste como diferença de limite em profundidade 7.

A contagem de folhas depende da árvore de subdivisão e não mede diretamente tempo de CPU. A cobertura macro é o critério de completude do domínio temporal; as folhas inconclusivas indicam apenas que o teste suficiente de Gershgorin não decidiu essas caixas.

## Interpretação
Sob este protocolo, 23401 passa a ser preferível em volume de folhas certificadas, com mesma cobertura macro e mesmo limite inferior que 34012. Isso não estabelece ordem ótima universal: a conclusão é específica à escala, domínio, profundidade, backend e critério usados.

## Limites
O menor limite inferior é local às folhas certificadas, não o mínimo espectral global exato. Folhas inconclusivas não provam instabilidade. A análise se refere exclusivamente à Hessiana truncada da Etapa 254, sem demonstrar estabilidade dinâmica completa.
