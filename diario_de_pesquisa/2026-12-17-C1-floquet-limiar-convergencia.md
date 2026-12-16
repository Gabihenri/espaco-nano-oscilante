# Diário — convergência do limiar de Floquet amortecido

**Data:** 17/12/2026  
**Trilha:** C1 — refinamento numérico.

## Pergunta

Os limiares observados anteriormente dependem significativamente do passo temporal?

## Método

Bisseção em \(\epsilon\), usando o critério \(\max_\Omega\mu_q>10^{-4}\), com maximização em uma pequena janela de frequências ao redor da ressonância primária. Repetir com 256, 512 e 1024 subpassos por período para três taxas de amortecimento.

## Critérios

- determinante da monodromia transformada próximo de 1;
- spread dos limiares entre resoluções inferior a 0.0015;
- limiar crescente com \(\gamma\);
- comparação, sem impor igualdade, com \(4\gamma\omega_0\).

## Limitações

A janela de frequência é discreta e estreita; a bisseção define um limiar numérico condicionado ao limiar de crescimento escolhido. O sistema é um oscilador linear com modulação prescrita, não uma dedução do modelo cosmológico.

**Estado:** em teste até auditoria dos logs da CI.
