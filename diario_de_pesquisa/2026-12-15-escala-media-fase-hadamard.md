# Dependência da média de fase Hadamard na escala característica

**Data:** 15/12/2026

## Pergunta

Como a diferença média do tensor energia-momento muda quando variamos a escala característica kc do perfil gaussiano de Bogoliubov?

## Protocolo

Referência Hadamard construída por evolução em FLRW suave, campo escalar livre massivo minimamente acoplado, m=1, b=.1, f_k=exp[-(k/kc)^2]. Foram testados kc=.5,1,2,4,8 em eta=1.2,1.5,2.0. Integração K=32, dk=.025, com controles K=24 e dk=.05.

## Resultado resumido

Em eta=1.2:
| kc | Δrho | Δp | wΔ |
|---:|---:|---:|---:|
| .5 | 5.32881e−6 | −2.02351e−6 | −.3797 |
| 1 | 4.46120e−5 | −1.32607e−5 | −.2972 |
| 2 | 4.33001e−4 | −6.10417e−5 | −.1410 |
| 4 | 5.23240e−3 | +4.73398e−4 | +.0905 |
| 8 | 6.80626e−2 | +2.13783e−2 | +.3141 |

Em eta=1.5:
| kc | Δrho | Δp | wΔ |
|---:|---:|---:|---:|
| .5 | 2.82584e−6 | −1.51390e−6 | −.5357 |
| 1 | 2.09764e−5 | −9.38206e−6 | −.4473 |
| 2 | 1.52029e−4 | −2.95530e−5 | −.1944 |
| 4 | 1.13555e−3 | +2.28527e−4 | +.2012 |
| 8 | 1.17175e−2 | +3.51136e−3 | +.2997 |

Em eta=2.0:
| kc | Δrho | Δp | wΔ |
|---:|---:|---:|---:|
| .5 | 5.74738e−7 | +4.25947e−7 | +.7411 |
| 1 | 3.68459e−6 | +2.88285e−6 | +.7824 |
| 2 | 1.93335e−5 | +1.27101e−5 | +.6574 |
| 4 | 1.26961e−4 | +3.14951e−5 | +.2481 |
| 8 | 1.28536e−3 | +3.17406e−4 | +.2469 |

## Validação

CI aprovada run 49645478139.
- Wronskiano máximo: 3.759e−13.
- Conservação relativa máxima: 4.426e−16.
- Corte K24->32: 3.035e−7.
- Malha dk .05->.025: 1.936e−10.

## Conclusão e limites

A resposta cresce com kc, mas wΔ muda com kc e com o tempo; não há comportamento de constante cosmológica. kc é apenas uma escala de filtro em unidades conformes do modelo, não um comprimento nanométrico em SI. O fundo permanece prescrito, sem retroação, e os parâmetros não são derivados de uma ação nano-oscilante.
