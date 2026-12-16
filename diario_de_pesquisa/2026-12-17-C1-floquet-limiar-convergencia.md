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


## Auditoria da CI — execução 49774201236

Job `153340390728`: **completed / success**.

| \(\gamma\) | 256 passos | 512 passos | 1024 passos | Spread |
|---:|---:|---:|---:|---:|
| 0.010 | 0.04040108 | 0.04040108 | 0.04040108 | 0 |
| 0.025 | 0.10040131 | 0.10039902 | 0.10039902 | 0.00000229 |
| 0.050 | 0.20039062 | 0.20038719 | 0.20038605 | 0.00000458 |

Os valores convergiram muito mais fortemente que o limite de spread 0.0015 estabelecido no teste. O erro máximo do determinante da monodromia transformada foi \(1.266\times10^{-14}\).

Com 512 passos, os limiares são 0.04040108, 0.10039902 e 0.20038719, próximos das previsões de primeira ordem 0.04, 0.10 e 0.20. O pequeno excesso é coerente com o critério operacional \(\mu_q>10^{-4}\), além das correções do modelo e da busca em frequência.

**Conclusão numérica:** o limiar amortecido está convergido em relação às três resoluções temporais testadas para os parâmetros escolhidos. Isso fortalece a confiabilidade numérica do oscilador de teste, sem estabelecer uma fronteira universal nem uma previsão para o modelo cosmológico.
