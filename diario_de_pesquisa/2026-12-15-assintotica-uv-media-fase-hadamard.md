# Assíntota ultravioleta da média de fase Hadamard

**Data:** 15/12/2026

## Pergunta

A média de fase dos estados Hadamard excitados aproxima-se de radiação no limite de grande escala espectral kc?

## Derivação

Para modos \(k\gg ma,\mathcal H\), \(|v_k|^2\simeq1/(2k)\) e \(|q_k|^2\simeq k/2\). A média de fase produz
\[
\Delta\rho\simeq\frac{b^2}{2\pi^2a^4}
\int_0^\infty k^3e^{-2(k/k_c)^2}dk
=\frac{b^2k_c^4}{16\pi^2a^4},
\qquad w_\Delta\simeq\frac13.
\]
É uma assíntota, não uma igualdade exata em kc finito.

## Resultados

Em eta=1.2:
| kc | Δrho | Δp | wΔ | razão para UV líder |
|---:|---:|---:|---:|---:|
| 4 | 5.2324040e−3 | 4.7339847e−4 | .09047 | 1.38781 |
| 8 | 6.8062587e−2 | 2.1378263e−2 | .31410 | 1.12828 |
| 12 | 3.2056942e−1 | 1.0727562e−1 | .33464 | 1.04970 |

Em eta=2.0:
| kc | Δrho | Δp | wΔ | razão para UV líder |
|---:|---:|---:|---:|---:|
| 4 | 1.2696097e−4 | 3.1495125e−5 | .24807 | 2.00489 |
| 8 | 1.2853587e−3 | 3.1740611e−4 | .24694 | 1.26860 |
| 12 | 5.7430481e−3 | 1.6193623e−3 | .28197 | 1.11964 |

A tendência é consistente com radiação de alta frequência, com aproximação mais lenta em eta=2.

## Validação

CI run 49646068046 aprovada.
- Wronskiano máximo: 1.037e−11.
- Refinamento de dk: 1.551e−10.
- Variação do corte K=60->72: 3.447e−10.

## Limites

A contribuição cresce como \(k_c^4/a^4\) no limite UV, portanto dilui como radiação, não como constante cosmológica. O fundo é prescrito, os parâmetros são impostos e não há retroação semiclassica. kc não foi convertido em comprimento nanométrico físico nem derivado de uma ação do setor nano-oscilante.
