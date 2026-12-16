# C1 — varredura adaptativa das bandas secundárias amortecidas

## Objetivo

Investigar combinações sem detecção na grade anterior, especialmente ordens 3 e 4, sem interpretar ausência de detecção como inexistência de banda.

## Protocolo

- Amortecimentos: \(\gamma=0.01,0.02,0.03,0.04,0.05\).
- Ordens: \(n=3,4\).
- Amplitudes: \(\epsilon=0.10,0.15,\ldots,0.80\).
- Malha espectral: 3201 frequências por janela.
- Integração: 1024 subpassos por período.
- Janelas centradas em \(2\sqrt{1-\gamma^2}/n\), com semi-larguras 0.10 (ordem 3) e 0.055 (ordem 4).
- Critério operacional: \(\max_\Omega\mu_q>10^{-6}\).
- Controle de determinante da monodromia transformada: erro máximo \(5\times10^{-10}\).

A rotina registra a primeira amplitude instável detectada e transições subsequentes na grade. A malha de amplitudes é uma busca exploratória, não um refinamento de limiar.

## Limitações

1. As janelas de frequência são finitas e centradas na ressonância nominal; bandas fora delas não são testadas.
2. A discretização de amplitude pode saltar uma banda estreita entre pontos.
3. A discretização espectral pode não resolver línguas extremamente estreitas, mesmo com 3201 pontos.
4. A integração de coeficientes congelados no ponto médio tem erro de discretização; o controle de determinante não mede sozinho o erro do expoente de Floquet.
5. O modelo continua sendo Mathieu amortecido com modulação prescrita, não uma equação derivada da hipótese cosmológica do Espaço Nano-Oscilante.

A interpretação de qualquer saída será restrita à região e às resoluções efetivamente examinadas.
