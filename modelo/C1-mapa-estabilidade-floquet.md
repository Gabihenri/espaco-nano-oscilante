# C1 — mapa de estabilidade de Floquet no plano (epsilon, gamma)

## Modelo

\[
\ddot q+2\gamma\dot q+
[\omega_0^2+\epsilon\cos(\Omega t)]q=0,
\quad \omega_0=1.
\]
Com \(q=e^{-\gamma t}y\), o expoente físico é \(\mu_q=\mu_y-\gamma\).

## Mapa operacional

Para cada par \((\epsilon,\gamma)\), o verificador maximiza \(\mu_q\) em 41 frequências dentro de uma janela de largura total 0.36, centrada em \(2\sqrt{\omega_0^2-\gamma^2}\). A classificação é:
- estável: \(\max_\Omega\mu_q<-10^{-4}\);
- marginal: \(|\max_\Omega\mu_q|\le10^{-4}\);
- instável: \(\max_\Omega\mu_q>10^{-4}\).

Grade: \(\epsilon=0,0.01,\ldots,0.32\), \(\gamma=0,0.01,\ldots,0.06\), 256 subpassos por período.

## Comparação perturbativa

A estimativa para a primeira banda é \(\epsilon_c\approx4\gamma\omega_0\). O mapa testa a tendência e compara o primeiro ponto instável da grade com essa aproximação. Como a grade de amplitude é 0.01, o limiar retornado é quantizado; a janela de frequência também limita a busca.

## Limites

O mapa é uma exploração numérica do oscilador linear com coeficientes prescritos. Não inclui acoplamento de modos, evolução cosmológica autoconsistente, retroação nem uma derivação dos parâmetros \(\epsilon\) e \(\gamma\) a partir do Espaço Nano-Oscilante. Uma CI aprovada valida apenas os testes implementados.
