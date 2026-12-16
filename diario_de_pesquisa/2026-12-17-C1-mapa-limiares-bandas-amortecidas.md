# Diário — mapa discreto dos limiares amortecidos

**Data:** 17/12/2026  
**Trilha:** C1 — limiares de ressonância paramétrica.

## Motivação

A CI anterior mostrou que, em alguns pares de amplitude e amortecimento, as bandas secundárias desaparecem. Agora se procura quantificar a primeira amplitude instável para cada ordem e amortecimento, sem interpolar prematuramente uma lei contínua.

## Protocolo

- Amplitudes de 0.05 a 0.50 em passos de 0.05.
- Amortecimentos de 0.01 a 0.05 em passos de 0.01.
- Ordens 2, 3 e 4.
- 801 frequências por janela, 512 subpassos por período.
- Critério \(\max_\Omega\mu_q>10^{-6}\).
- Determinante da monodromia transformada com erro máximo permitido de \(5\times10^{-10}\).

O primeiro ponto instável da grade é um bracket grosseiro. Nenhum limiar contínuo será declarado sem refinamento.

**Estado:** aguardando CI e extração dos logs.
