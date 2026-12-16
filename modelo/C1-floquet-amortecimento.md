# C1 — limiar de Floquet na presença de amortecimento

## 1. Equação e transformação

Estuda-se o oscilador prescrito:
\[
\ddot q+2\gamma\dot q+
[\omega_0^2+\epsilon\cos(\Omega t)]q=0.
\]
Com \(q=e^{-\gamma t}y\):
\[
\ddot y+[\omega_0^2-\gamma^2+\epsilon\cos(\Omega t)]y=0.
\]
Se \(\mu_y\) é o expoente de Floquet do sistema transformado, o expoente físico da variável original é
\[
\boxed{\mu_q=\mu_y-\gamma}.
\]
A instabilidade exige \(\mu_q>0\); no verificador usa-se margem operacional \(\mu_q>10^{-4}\).

## 2. Previsão de primeira ordem

Perto da ressonância primária e para amortecimento e modulação fracos:
\[
\mu_{q,\max}\approx\frac{\epsilon}{4\omega_0}-\gamma.
\]
Assim, o limiar esperado é:
\[
\epsilon_c\approx4\gamma\omega_0.
\]
A frequência central desloca-se aproximadamente para \(2\sqrt{\omega_0^2-\gamma^2}\) após a transformação, com correções dependentes da amplitude.

## 3. Protocolo numérico

- \(\omega_0=1\);
- \(\gamma\in\{0.01,0.025,0.05\}\);
- varredura \(\epsilon=0.01,0.02,\ldots,0.24\);
- 81 frequências \(\Omega\) em [1.72, 2.28];
- 512 subpassos por período;
- limiar \(\mu_q>10^{-4}\);
- monodromia transformada verificada com determinante unitário.

A resolução do limiar em \(\epsilon\) é 0.01; portanto, o valor identificado é um limiar de grade, não uma fronteira contínua exata.

## 4. Limites epistemológicos

Este cálculo testa o balanço entre ganho paramétrico e amortecimento num oscilador linear com modulação externa prescrita. Não demonstra que o Espaço Nano-Oscilante gere essa modulação, nem determina um coeficiente físico de amortecimento cosmológico. A transformação é exata para a equação dada; a aproximação \(\epsilon_c\approx4\gamma\omega_0\) é perturbativa.
