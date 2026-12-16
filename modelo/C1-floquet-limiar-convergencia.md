# C1 — convergência do limiar de Floquet amortecido

## Objetivo

Refinar o limiar de modulação que vence o amortecimento, reduzindo a dependência do resultado em relação ao número de subpassos por período.

## Definição

Para
\[
\ddot q+2\gamma\dot q+[\omega_0^2+\epsilon\cos(\Omega t)]q=0,
\]
usa-se \(q=e^{-\gamma t}y\), de modo que \(\mu_q=\mu_y-\gamma\). Define-se o limiar operacional como o menor \(\epsilon\) para o qual
\[
\max_{\Omega}\mu_q>10^{-4}.
\]
A maximização numérica ocorre em 11 frequências próximas de \(2\sqrt{\omega_0^2-\gamma^2}\). Bisseção em amplitude fornece o limiar.

## Protocolo de convergência

- \(\gamma=0.01,0.025,0.05\);
- bisseção com 18 iterações;
- 11 frequências em torno da ressonância primária;
- 256, 512 e 1024 subpassos por período;
- determinante da monodromia transformada comparado com 1;
- comparação com \(\epsilon_c\approx4\gamma\omega_0\).

A largura da janela em frequência e a resolução do limiar são escolhas numéricas; o resultado não é uma fronteira matemática exata. A convergência exigida entre os três passos é spread menor que 0.0015.

## Estado epistemológico

O cálculo é um refinamento numérico do oscilador amortecido com modulação externa prescrita. Mesmo uma convergência positiva valida apenas este problema de Floquet. Não identifica mecanismos de amortecimento ou modulação no Espaço Nano-Oscilante.
