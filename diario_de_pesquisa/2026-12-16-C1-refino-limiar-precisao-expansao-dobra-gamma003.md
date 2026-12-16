# Refinamento do limiar de precisão da expansão local da dobra C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** homologado pela CI 49834103052 (job 153549692361).

## Motivação

A extensão homologada até \(\delta=10^{-4}\) mostrou erro relativo corrigido máximo de \(8,37\times10^{-5}\) em \(5\times10^{-5}\) e \(1,68\times10^{-4}\) em \(10^{-4}\). Portanto, a faixa de cruzamento do critério operacional \(E_2=10^{-4}\) está entre esses valores.

## Protocolo

- Cinco amplitudes: \(\delta=5,5;5,75;6,0;6,25;6,5\times10^{-5}\).
- Dois ramos, três configurações DOP853 e raízes diretas de \(F=0\).
- Cálculo do erro relativo \(E_2=|\Omega_{\rm raiz}-\Omega_{\rm dois\ termos}|/(C\sqrt\delta)\).
- Comparação com a aproximação de um termo, dispersão entre configurações e identidade de Liouville.

O verificador é diagnóstico: não força aprovação do limite \(10^{-4}\), mas registra a tendência para localizar o cruzamento operacional.

## Limites

O cruzamento do erro em uma malha discreta é dependente da métrica adotada, do intervalo de amplitudes e do modelo C1. Não define um raio de convergência matemático nem uma validade global.

## Resultados homologados

A CI verificou 30 raízes (cinco amplitudes, dois ramos e três configurações).

| δ | Maior erro relativo entre os dois ramos |
|---:|---:|
| 5,5×10⁻⁵ | 9,209693×10⁻⁵ |
| 5,75×10⁻⁵ | 9,629715×10⁻⁵ |
| 6,0×10⁻⁵ | 1,004983×10⁻⁴ |
| 6,25×10⁻⁵ | 1,047003×10⁻⁴ |
| 6,5×10⁻⁵ | 1,089032×10⁻⁴ |

Outros controles:
- Ganho máximo da correção de dois termos: fator 117,3229.
- Dispersão máxima das raízes entre configurações: 2,776×10⁻¹⁴.
- Erro máximo de Liouville: 3,997×10⁻¹⁵.
- Resíduos de F nas raízes: ordem 10⁻¹⁵.

O ramo esquerdo controla o maior erro. Em δ = 5,75×10⁻⁵, ambos os ramos satisfazem E₂ ≤ 10⁻⁴. Em δ = 6,0×10⁻⁵, o ramo esquerdo ultrapassa ligeiramente o limite (1,004983×10⁻⁴), enquanto o direito ainda fica abaixo (9,915557×10⁻⁵). Em δ = 6,25×10⁻⁵, ambos ultrapassam o limite. Assim, para a exigência simultânea nos dois ramos, o cruzamento operacional está entre 5,75×10⁻⁵ e 6,0×10⁻⁵.
