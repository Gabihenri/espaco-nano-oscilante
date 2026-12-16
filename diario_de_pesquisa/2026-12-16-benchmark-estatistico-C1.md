# Diário — benchmark estatístico da conjectura C1

**Data:** 16/12/2026  
**Trilha:** investigação física transversal, independente das Etapas 308, 178 e 179.

## Objetivo

Testar a parte estatística mais simples da conjectura C1: se (N) direções independentes são isotropicamente distribuídas, a parte sem traço do tensor direcional normalizado decai em RMS como (N^{-1/2}).

## Definição

[
T_{ij}=sum_{a=1}^{N}n_{a i}n_{a j},qquad
Pi_{ij}=T_{ij}-rac{N}{3}delta_{ij},qquad
R_N=rac{|Pi|_F}{N}.
]
Sob isotropia e independência, (mathbb E[R_N^2]=2/(3N)). O expoente (-1/2) é, portanto, esperado pelo teorema central do limite neste modelo-proxy.

## Método

- NumPy, gerador PCG64 com semente 20261216.
- 3000 réplicas para cada (N=3,6,12,24,48,96,192,384).
- Direções uniformes geradas pela normalização de gaussianas tridimensionais.
- Controle anisotrópico com gaussianas de dispersão proporcional a ((1,1,2)).
- Métrica: RMS da norma de Frobenius da parte sem traço, normalizada pelo traço (N).

## Resultado exploratório local

Expoente log–log ajustado: (-0.49887790). Erro relativo em relação a (sqrt{2/(3N)}) inferior a 0,6% para os oito tamanhos. Controle enviesado: RMS aproximado (0.2495) em (N=96) e (0.2408) em (N=384), consistente com piso anisotrópico não nulo.

O script `verificadores/ensemble_isotropizacao_C1.py` contém a geração, cálculo e asserções. A CI específica deverá reproduzir o teste após o push.

## Interpretação

- **DEMONSTRADO analiticamente no proxy:** a lei quadrática média (2/(3N)) decorre de independência e isotropia.
- **REPRODUZIDO numericamente localmente:** a inclinação observada é próxima de (-1/2).
- **NÃO demonstrado para o Espaço Nano-Oscilante:** modos físicos de campo escalar podem ter pesos, correlações, fases, restrições e resposta métrica não capturados pelo proxy.
- **CONJECTURA física continua aberta:** a tensão anisotrópica efetiva do sistema completo pode ou não obedecer à mesma lei.

## Limitações e refutação

A conjectura física será enfraquecida/refutada se a covariância angular/temporal dos modos não for de curto alcance, se os pesos espectrais tiverem caudas dominantes, ou se o tensor efetivo acoplado apresentar expoente distinto ou piso residual. A simulação atual não inclui expansão, massa, interação, backreaction nem gauge.

## Decisão

Este benchmark não promove C1 a resultado físico demonstrado. Ele isola uma expectativa estatística de referência e fornece um controle anisotrópico. A próxima etapa deve derivar o tensor de tensão de modos escalares explícitos e medir as correlações antes de qualquer acoplamento gravitacional.
