# Comparação das cinco fases em s=18, profundidade 9 — Etapa 295

## Configuração comum

s=18; profundidade máxima 9; t=[-1,1]; 16 macrocélulas; Arb com 70 dígitos; fases cíclicas 0 a 4; rotina `cover_phase` da Etapa 283.

## Resultados

| Fase | Chamadas | Cobertura | Certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 0 | 4306 | 16/16 | 731 | 0 | 0,001409286566269143899912985044078701162069188483536164815279786756818631 |
| 1 | 4330 | 16/16 | 735 | 0 | 0,001409286566269143899912985044078701162069188483536164815279786756818631 |
| 2 | 4648 | 16/16 | 788 | 0 | 0,002253190934058099679162571508255238905755225033301650542558121945846683 |
| 3 | 4372 | 16/16 | 742 | 0 | 0,001994006211831242026648963345527925145716051288902339099112469557100755 |
| 4 | 4246 | 16/16 | 721 | 0 | 0,001476477822544947969509923754887320369183624500678263265683867999276566 |

Todas as fases têm lista de raízes pendentes vazia e zero folhas inconclusivas. CI [49722175997](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49722175997), quatro testes aprovados.

## Leitura comparativa

A fase 4 minimizou o número de chamadas (4246). A fase 2 maximizou o menor limite inferior reportado (~0,00225319), com 4648 chamadas. A fase 4 economizou 126 chamadas frente à fase 3 (aprox. 2,88%). Critérios de custo e folga intervalar não são equivalentes, portanto não há dominância universal.

## Conclusão delimitada

As cinco fases alcançaram cobertura 16/16 em s=18 na profundidade 9, sob a rotina e as hipóteses codificadas. A cobertura integral não depende exclusivamente da fase 3 neste experimento. Não há demonstração de fase ótima geral, estabilidade física global, monotonicidade em escala ou validade automática para o modelo completo.

Próximo teste operacional: s=19 com fase 4 e profundidade 9, sem inferir antecipadamente o resultado.
