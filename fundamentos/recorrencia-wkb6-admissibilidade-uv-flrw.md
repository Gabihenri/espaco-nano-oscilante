# Recorrência WKB de sexta ordem e teste ultravioleta

## Objetivo

Estender a preparação adiabática do fundo de referência \(a(\eta)=\eta^2\), \(m=1\), da quarta para a sexta ordem e comparar as duas prescrições por coeficientes de Bogoliubov. O propósito é medir a melhoria da cauda UV, sem confundir uma truncagem finita com um estado Hadamard exato.

## Equação de Riccati e recorrência

Para
\[
v_k''+\left(k^2+m^2a^2-\frac{a''}{a}\right)v_k=0,
\]
a ansatz \(v_k=(2W_k)^{-1/2}\exp(-i\int W_kd\eta)\) conduz a
\[
W_k^2=k^2+m^2a^2-\frac{a''}{a}
-\frac{W_k''}{2W_k}+\frac34\left(\frac{W_k'}{W_k}\right)^2.
\]
Defina \(\omega_k^2=k^2+m^2a^2\) e organize as derivadas por uma contagem formal:
\[
W_k=\omega_k+W_k^{(2)}+W_k^{(4)}+W_k^{(6)}+\cdots.
\]
A extração direta dos coeficientes da equação de Riccati fornece, escrevendo \(u=W^{(2)}\), \(v=W^{(4)}\), \(w=W^{(6)}\):
\[
C_2=\frac{a''}{a}+\frac{\omega''}{2\omega}
-\frac{3(\omega')^2}{4\omega^2},\qquad
u=-\frac{C_2}{2\omega},
\]
\[
C_4=u^2+\frac{u''}{2\omega}
-\frac{\omega''u}{2\omega^2}
-\frac{3\omega'u'}{2\omega^2}
+\frac{3(\omega')^2u}{2\omega^3},\qquad
v=-\frac{C_4}{2\omega}.
\]
A ordem seis é
\[
\begin{aligned}
C_6={}&2uv+\frac{v''}{2\omega}
-\frac{u''u}{2\omega^2}
+\frac{\omega''}{2}\left(\frac{u^2}{\omega^3}-\frac{v}{\omega^2}\right)\\
&-\frac34\left[
\frac{(u')^2+2\omega'v'}{\omega^2}
-\frac{4\omega'u'u}{\omega^3}
+(\omega')^2\left(\frac{3u^2}{\omega^4}-\frac{2v}{\omega^3}\right)
\right],\\
w={}&-\frac{C_6}{2\omega}.
\end{aligned}
\]
O código verifica simbolicamente que \(C_{2n}+2\omega W^{(2n)}=0\) para \(n=1,2,3\), sem solicitar uma expansão genérica de uma expressão racional extensa. A primeira implementação por série simbólica genérica não terminou no tempo operacional; foi substituída pela coleta explícita dos coeficientes.

Os dados iniciais são
\[
v_k=(2W_k)^{-1/2},\qquad
v_k'=\left(-iW_k-\frac{W_k'}{2W_k}\right)v_k,
\]
com \(W^{[4]}=\omega+W^{(2)}+W^{(4)}\) e \(W^{[6]}=W^{[4]}+W^{(6)}\).

## Protocolo numérico

Fundo \(a(\eta)=\eta^2\), massa \(m=1\), instante inicial \(\eta_0=1\). Malha logarítmica de 257 pontos em \(8\le k\le2048\). A decomposição é
\[
v_k^{[6]}=\alpha_kv_k^{[4]}+\beta_kv_k^{[4]*},
\quad |\alpha_k|^2-|\beta_k|^2=1.
\]
O diagnóstico de energia de excitação em três dimensões é
\[
I(K)=\int^K dk\,k^3|\beta_k|^2.
\]

## Resultados

As duas execuções otimizadas iniciais passaram. Os resultados foram:
- frequência mínima WKB4: \(7.937366634231\);
- frequência mínima WKB6: \(7.937336056781\);
- erro máximo da identidade de Bogoliubov: \(8.882\times10^{-16}\);
- erros de Wronskiano WKB4/WKB6: \(4.441\times10^{-16}\) e \(2.220\times10^{-16}\);
- ajuste para \(k\ge64\): \(|\beta_{4,6}|\propto k^{-8.489158}\).

| Corte \(K\) | \(I(K)\) |
|---:|---:|
| 32 | \(2.107070730646\times10^{-9}\) |
| 64 | \(2.107104688460\times10^{-9}\) |
| 128 | \(2.107104820265\times10^{-9}\) |
| 256 | \(2.107104820779\times10^{-9}\) |
| 512 | \(2.107104820781\times10^{-9}\) |
| 1024 | \(2.107104820781\times10^{-9}\) |
| 2048 | \(2.107104820781\times10^{-9}\) |

A cauda observada é mais rápida que a comparação WKB2/WKB4 anterior (ajuste \(k^{-4.000137}\)). A integral de excitação converge rapidamente na janela testada.

## Limites

1. O expoente é um ajuste em intervalo finito, não uma demonstração assintótica.
2. Convergência de \(\int dk\,k^3|\beta|^2\) é mais fraca que a condição de Hadamard.
3. WKB6 é uma truncagem finita; não foi provado que o estado seja Hadamard exato.
4. O resultado depende do fundo e da preparação escolhida. Não estabelece um estado físico único.
5. Não calcula retroação, não demonstra energia escura e não deriva o estado do mecanismo nano-oscilante.

## Reprodutibilidade

Verificador: verificadores/recorrencia_wkb6_uv_flrw.py. Workflow: .github/workflows/recorrencia-wkb6-uv-flrw.yml.

Execuções aprovadas da versão otimizada: [49640395503](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49640395503) e [49640389999](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49640389999). A revisão com asserções simbólicas explícitas também foi aprovada: [49640590965](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49640590965).
