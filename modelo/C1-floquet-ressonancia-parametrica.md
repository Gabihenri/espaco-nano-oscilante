# C1 — ressonância paramétrica: primeiro teste de Floquet

**Escopo:** oscilador linear local com frequência modulada periodicamente. É um modelo-teste independente; a equação ainda não foi derivada das equações do Espaço Nano-Oscilante.

## 1. Equação

\[
\ddot q+\left[\omega_0^2+\epsilon\cos(\Omega t)\right]q=0.
\]
A equação é periódica com período \(T=2\pi/\Omega\). A matriz fundamental evolui ao longo de um período para a matriz de monodromia \(M(T)\). Seus autovalores \(\lambda_{1,2}\) são os multiplicadores de Floquet. Para sistema conservativo, \(\det M=1\). Há crescimento exponencial se algum multiplicador tiver módulo maior que um, com expoente
\[
\mu=\frac1T\log\max_j|\lambda_j|.
\]
No regime estável, \(\mu=0\) pela convenção do verificador.

## 2. Expectativa da primeira banda

A modulação paramétrica primária é esperada perto de
\[
\Omega\simeq2\omega_0.
\]
A largura e a posição exatas dependem da amplitude \(\epsilon\) e da parametrização. O teste numérico não presume a largura analítica: varre \(\Omega\) e calcula a monodromia.

## 3. Método numérico

O verificador usa propagadores exatos de oscilador com coeficiente congelado no ponto médio de cada subpasso. Cada propagador tem determinante unitário. A composição ao longo de um período aproxima a matriz de monodromia do sistema periódico.

Parâmetros do teste:
- \(\omega_0=1\), \(\epsilon=0.2\);
- 41 frequências de modulação uniformes entre 1.6 e 2.4;
- 4096 subpassos por período;
- controle não modulado \(\epsilon=0\) em três frequências;
- tolerância de determinante \(10^{-10}\).

O verificador identifica pontos com \(\mu>10^{-4}\) e exige que o pico esteja próximo de \(2\omega_0\).

## 4. Interpretação e limites

A banda de Floquet é uma propriedade matemática da equação de oscilador escolhida. Ela não demonstra que o campo escalar cosmológico obedeça a essa equação, nem que a expansão do universo forneça uma modulação periódica coerente. Também não calcula saturação não linear, transferência de energia para outros modos ou backreaction métrica.

## 5. Estado epistemológico

**DERIVADO:** critério de estabilidade pela monodromia para o sistema linear periódico.

**TESTADO NUMERICAMENTE:** localização da primeira banda para os parâmetros escolhidos e estabilidade do controle sem modulação.

**EM ABERTO:** derivação de \(\epsilon(t)\) e \(\Omega\) a partir do modelo físico, análise em FLRW, acoplamento entre modos e retroação.
