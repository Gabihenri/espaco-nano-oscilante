# Admissibilidade ultravioleta: comparação WKB2 e WKB4

**Data:** 15/12/2026

## Pergunta

Qual é o decaimento UV do coeficiente de Bogoliubov que relaciona as preparações WKB2 e WKB4 em tempo finito? A integral de energia de excitação converge numericamente?

## Protocolo

No fundo \(a(\eta)=\eta^2\), \(m=1\), \(\eta_0=1\), calcula-se a decomposição \(v^{[4]}=\alpha v^{[2]}+\beta v^{[2]*}\) usando os Wronskianos. A malha logarítmica cobre \(8\leq k\leq2048\), com ajuste de potência em \(k\geq64\). A integral de teste é \(I(K)=\int^K dk\,k^3|\beta_k|^2\).

A identidade \(|\alpha|^2-|\beta|^2=1\) e os Wronskianos são auditados. Resultados serão adicionados após CI.

## Cautela

Energia de excitação UV finita não equivale a condição Hadamard. A comparação de duas aproximações WKB de ordem finita não é uma prova da regularidade microlocal de qualquer estado.
