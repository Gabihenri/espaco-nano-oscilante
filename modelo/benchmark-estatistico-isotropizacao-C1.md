# Benchmark estatístico C1 — isotropização de direções independentes

**Estado:** benchmark analítico-estatístico de um tensor de direções; não é uma solução de campo nem uma previsão cosmológica.  
**Conjectura relacionada:** C1, registrada em `padroes-escalas-conjecturas-fisicas-2026-12-16.md`.

## 1. Objeto testado

Considere (N) modos com direções unitárias independentes e isotropicamente distribuídas, (mathbf n_ain S^2), e pesos iguais. Defina o tensor direcional
[
T_{ij}=sum_{a=1}^{N}n_{a i}n_{a j},qquad
Pi_{ij}=T_{ij}-rac{N}{3}delta_{ij},
]
e a razão adimensional
[
R_N=rac{|Pi|_F}{operatorname{tr}T}
=rac{|Pi|_F}{N}.
]

Para distribuição uniforme na esfera,
[
mathbb E[n_i n_j]=rac13delta_{ij}.
]
Como (|nn^T-I/3|_F^2=2/3) e os modos são independentes, segue exatamente
[
mathbb E[R_N^2]=rac{2}{3N},qquad
R_{N,mathrm{RMS}}=sqrt{rac{2}{3}}N^{-1/2}.
]
Portanto, o expoente (-1/2) é consequência do teorema central do limite para este proxy independente; não é, isoladamente, uma nova lei física.

## 2. Simulação reproduzível

Script: `verificadores/ensemble_isotropizacao_C1.py`.  
Semente: 20261216. Réplicas por tamanho: 3000. Tamanhos: (N=3,6,12,24,48,96,192,384).  
As direções isotrópicas são geradas normalizando vetores gaussianos tridimensionais independentes. A norma de Frobenius da parte sem traço é dividida por (N).

Um controle usa distribuição angular enviesada, gerada por gaussianas com dispersões proporcionais a ((1,1,2)), para verificar que a anisotropia sistemática não desaparece como (N^{-1/2}).

## 3. Resultado numérico de referência

Execução local reproduzível com NumPy:
| N | RMS simulado | RMS teórico | erro relativo |
|---:|---:|---:|---:|
| 3 | 0.468777867 | 0.471404521 | 0.5572% |
| 6 | 0.332455256 | 0.333333333 | 0.2634% |
| 12 | 0.237064739 | 0.235702260 | 0.5781% |
| 24 | 0.165791475 | 0.166666667 | 0.5251% |
| 48 | 0.118441900 | 0.117851130 | 0.5013% |
| 96 | 0.083012412 | 0.083333333 | 0.3851% |
| 192 | 0.058902152 | 0.058925565 | 0.0397% |
| 384 | 0.041867272 | 0.041666667 | 0.4814% |

Ajuste log–log: expoente (-0.49887790). O erro relativo ficou abaixo de 0,6% em todos os tamanhos nesta semente.

O controle anisotrópico, com a mesma semente e 3000 réplicas, produziu RMS aproximado (0.2495) em (N=96) e (0.2408) em (N=384): o resíduo tende a um piso não nulo, em vez de decair como (N^{-1/2}).

Os valores são um benchmark de implementação e devem ser reproduzidos pela CI; não substituem cálculo de incerteza estatística ou solução física.

## 4. O que está demonstrado e o que não está

- **DEMONSTRADO analiticamente neste proxy:** (mathbb E[R_N^2]=2/(3N)), sob independência, isotropia e pesos iguais.
- **REPRODUZIDO numericamente localmente:** o expoente log–log é próximo de (-1/2) para os parâmetros fixados.
- **CONJECTURAL para o Espaço Nano-Oscilante:** que a fonte física efetiva possa ser reduzida a uma soma de contribuições direcionais aproximadamente independentes.
- **EM ABERTO:** correlações de fase, pesos espectrais, dispersão, expansão FLRW, restrições gravitacionais, gauge e retroação podem alterar o expoente ou gerar um piso anisotrópico.

## 5. Critérios de refutação física

A extrapolação C1 para o sistema físico falha se, após controlar o espectro e as correlações:
1. o expoente assintótico diferir de (-1/2);
2. surgir piso anisotrópico mesmo para direções independentes isotrópicas por acoplamentos que não desaparecem com (N);
3. o tensor efetivo não puder ser representado por soma de contribuições com variância finita e correlações suficientemente curtas.

## 6. Próximo passo

Substituir o tensor direcional proxy pelo tensor de tensão obtido de modos de campo escalar com amplitudes e fases explícitas, calcular a covariância angular e temporal, e só então acoplar a fonte às equações lineares de Einstein. A extrapolação cosmológica permanece bloqueada até essa derivação.
