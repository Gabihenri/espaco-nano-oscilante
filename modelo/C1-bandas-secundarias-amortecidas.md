# C1 — bandas secundárias com amortecimento

## Transformação

Partimos de
\[
\ddot q+2\gamma\dot q+[1+\epsilon\cos(\Omega t)]q=0.
\]
Com \(q=e^{-\gamma t}y\), resulta
\[
\ddot y+[1-\gamma^2+\epsilon\cos(\Omega t)]y=0,
\qquad \mu_q=\mu_y-\gamma.
\]
Assim, a instabilidade física do oscilador amortecido exige \(\mu_y>\gamma\), não apenas \(\mu_y>0\).

## Protocolo

Amplitudes \(\epsilon=0.20,0.30\), amortecimentos \(\gamma=0.01,0.03,0.05\), ordens secundárias \(n=2,3,4\). As janelas são centradas em \(2\sqrt{1-\gamma^2}/n\), com 1601 frequências e 1024 subpassos por período. Limiar operacional \(\mu_q>10^{-6}\).

O determinante verificado é o da monodromia de \(y\), que deve ser unitário. Os intervalos instáveis são amostras de grade, não bordas exatas.

## Perguntas

1. Quais bandas secundárias sobrevivem ao amortecimento?
2. Como o limiar de amplitude depende de \(\gamma\) e da ordem?
3. A lei de limiar da primeira banda, aproximadamente \(\epsilon_c\sim4\gamma\), persiste nas bandas superiores?

A ausência de amostras acima do limiar significa apenas que a banda não foi detectada nessa janela, grade e resolução.

## Escopo

Este é um teste matemático de um oscilador amortecido com modulação externa prescrita. Não estabelece amortecimento, modulação nem ressonâncias no modelo físico Espaço Nano-Oscilante.
