# Diário — limiar de ressonância com amortecimento

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet com dissipação.

## Questão

Qual amplitude de modulação periódica é necessária para superar um amortecimento linear?

## Modelo

\[
\ddot q+2\gamma\dot q+[\omega_0^2+\epsilon\cos(\Omega t)]q=0.
\]
A substituição \(q=e^{-\gamma t}y\) permite calcular a monodromia conservativa de \(y\), e recuperar o expoente da variável física por \(\mu_q=\mu_y-\gamma\).

A previsão fraca é \(\mu_{q,\max}\approx\epsilon/(4\omega_0)-\gamma\), com limiar \(\epsilon_c\approx4\gamma\omega_0\).

## Protocolo

Três taxas de amortecimento, varredura de amplitudes em passos de 0.01, 81 frequências de modulação e 512 subpassos por período. O limiar observado é definido por \(\mu_q>10^{-4}\).

## Estado epistemológico

**EM TESTE:** limiar crescente com amortecimento e comparação com a previsão perturbativa.

**LIMITAÇÃO:** a discretização em amplitude fornece apenas um intervalo de resolução 0.01. A modulação é externa e prescrita; não deriva do modelo cosmológico.

**EM ABERTO:** refinamento do limiar, convergência temporal e derivação física de \(\gamma\) e \(\epsilon\) no Espaço Nano-Oscilante.
