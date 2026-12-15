# Convergência numérica da resposta geométrica FLRW

## Objetivo

Auditar se a separação de \(\Delta\rho\) e \(\Delta P\), obtida com dados físicos de Cauchy comuns em \(a(\eta)=\eta^p\), persiste ao variar o corte de momento, a resolução da quadratura e a tolerância da integração dos modos.

O estudo mantém a preparação WKB4 comum do experimento anterior. Não compara ordens adiabáticas distintas.

## Casos

| Caso | \(K_{\max}\) | \(\Delta k\) | rtol | atol |
|---|---:|---:|---:|---:|
| Referência | 20 | 0,05 | \(2\times10^{-11}\) | \(2\times10^{-13}\) |
| Corte maior | 30 | 0,05 | \(2\times10^{-11}\) | \(2\times10^{-13}\) |
| Malha fina | 20 | 0,025 | \(2\times10^{-11}\) | \(2\times10^{-13}\) |
| ODE menos estrita | 20 | 0,05 | \(2\times10^{-9}\) | \(2\times10^{-11}\) |

Para cada caso, os dois fundos \(p=2,2.5\), seis estados Bogoliubov e instantes \(\eta=1.2,1.5,2\) são comparados com a referência. O teste controla o Wronskiano e usa diferença absoluta máxima, pois erros relativos ficam mal condicionados perto dos zeros de \(\Delta\rho\) ou \(\Delta P\).

Critério de aceitação: diferença absoluta máxima de cada variante em relação à referência inferior a \(2\times10^{-6}\), em unidades do modelo.

## Interpretação e limites

O teste avalia truncamento UV numérico, discretização da integral e erro do integrador. Não testa a dependência da preparação em WKB2 versus WKB4; isso mudaria o estado inicial, não apenas a precisão numérica. Essa comparação exige um estudo separado e deve ser interpretada como sensibilidade ao protocolo de estado.

Mesmo com convergência, o estado inicial continua sendo WKB4 em tempo finito, o corte é finito e os fundos são prescritos. Não se demonstra Hadamard exato, tensor absoluto renormalizado, retroação semiclassica, compatibilidade observacional ou conexão com o setor nano-oscilante.
