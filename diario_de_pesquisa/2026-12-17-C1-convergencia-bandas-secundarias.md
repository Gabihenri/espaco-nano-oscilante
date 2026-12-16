# Diário — convergência das bandas secundárias

**Data:** 17/12/2026  
**Trilha:** C1 — ressonância paramétrica em modelo toy.

## Motivação

A quarta banda para \(\epsilon=0.20\) apareceu em apenas duas amostras na grade anterior. A largura não estava resolvida. Esta etapa separa o erro de discretização em frequência do erro associado ao passo temporal.

## Protocolo registrado

- Ordens 3 e 4; amplitudes 0.20 e 0.30.
- Refinamento de frequência: 801, 1601, 3201 pontos com 1024 subpassos.
- Refinamento temporal: 512, 1024, 2048 subpassos com 1601 frequências.
- Limiar operacional \(\mu>10^{-6}\).
- Verificação do determinante da monodromia contra 1.

## Resultados

A preencher exclusivamente a partir dos logs da execução CI. A estabilidade de uma banda será avaliada pela evolução do pico, da largura amostrada e do número de pontos ativos. A largura não será tratada como fronteira exata.

**Estado inicial:** aguardando CI.
