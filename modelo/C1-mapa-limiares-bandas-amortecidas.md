# C1 — mapa discreto de limiares das bandas secundárias amortecidas

## Objetivo

Estimar, em uma grade explícita, o primeiro valor de amplitude \(\epsilon\) para o qual cada banda secundária amortecida apresenta expoente positivo acima do limiar operacional.

## Modelo

\[
\ddot q+2\gamma\dot q+[1+\epsilon\cos(\Omega t)]q=0,
\qquad \mu_q=\mu_y-\gamma.
\]

## Grade

- \(\gamma=0.01,0.02,0.03,0.04,0.05\).
- \(\epsilon=0.05,0.10,\ldots,0.50\).
- Ordens \(n=2,3,4\).
- 801 frequências por janela e 512 subpassos por período.
- Centro da janela \(2\sqrt{1-\gamma^2}/n\).
- Critério de instabilidade: \(\max_\Omega\mu_q>10^{-6}\).

O resultado \(\epsilon_{first}\) é o primeiro ponto instável na grade de amplitudes. Ele fornece apenas um intervalo entre o último ponto estável e o primeiro instável, não um limiar contínuo exato.

## Limitações

A maximização é restrita a janelas finitas de frequência. A malha de 801 pontos pode não resolver bandas estreitas de ordens altas perto do limiar. A próxima etapa deverá refinar por bisseção em amplitude e frequência, com convergência temporal, nos casos em que a grade detectar uma transição.

O modelo permanece um oscilador toy com modulação prescrita, sem derivação a partir da cosmologia do Espaço Nano-Oscilante.
