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


## Auditoria da CI — execução 49773942244

Job `153339508736`: **completed / success**.

| Amortecimento \(\gamma\) | Limiar na grade \(\epsilon\) | Previsão \(4\gamma\) | \(\mu_q\) no primeiro ponto instável |
|---:|---:|---:|---:|
| 0.010 | 0.050 | 0.040 | 0.00249937 |
| 0.025 | 0.110 | 0.100 | 0.00249475 |
| 0.050 | 0.210 | 0.200 | 0.00247835 |

O erro máximo do determinante da monodromia transformada foi \(1.088\times10^{-14}\). A execução passou todas as verificações.

**Interpretação:** o limiar identificado na grade cresce com \(\gamma\), e fica 0.01 acima da estimativa \(4\gamma\) nos três casos. Essa diferença é compatível com a resolução de amplitude de 0.01 e com o limiar positivo adotado \(\mu_q>10^{-4}\), mas ainda não é uma determinação precisa do limiar contínuo.

**Resultado restrito:** o amortecimento exige modulação mais intensa para produzir crescimento no oscilador linear prescrito. Ainda não há derivação de \(\epsilon\) ou \(\gamma\) a partir da dinâmica do Espaço Nano-Oscilante.
