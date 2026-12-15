# Recorrência WKB de sexta ordem e teste ultravioleta

## Objetivo

Estender a preparação adiabática do fundo de referência \(a(\eta)=\eta^2\), \(m=1\), da quarta para a sexta ordem e comparar as duas prescrições por coeficientes de Bogoliubov. O propósito é medir a melhoria da cauda UV, sem confundir uma truncagem finita com um estado Hadamard exato.

## Equação de Riccati

Para
\[
v_k''+\left(k^2+m^2a^2-\frac{a''}{a}\right)v_k=0,
\]
a ansatz \(v_k=(2W_k)^{-1/2}\exp(-i\int W_kd\eta)\) conduz a
\[
W_k^2=k^2+m^2a^2-\frac{a''}{a}
-\frac{W_k''}{2W_k}+\frac34\left(\frac{W_k'}{W_k}\right)^2.
\]

Introduzimos um parâmetro formal \(\lambda\) que conta cada derivada temporal:
\[
W_k=\omega_k+\lambda^2W_k^{(2)}
+\lambda^4W_k^{(4)}+\lambda^6W_k^{(6)}+\cdots,
\quad \omega_k^2=k^2+m^2a^2.
\]
Substituindo na equação de Riccati e igualando o coeficiente de \(\lambda^6\), obtém-se a recorrência
\[
W_k^{(6)}=-\frac{[\lambda^6]\mathcal R(
\omega+\lambda^2W^{(2)}+\lambda^4W^{(4)})}{2\omega_k},
\]
onde
\[
\mathcal R(W)=W^2-(\omega^2-\lambda^2a''/a)
+\frac{\lambda^2 D^2W}{2W}
-\frac{3\lambda^2(DW)^2}{4W^2},
\]
e \(D\) denota derivada em \(\eta\) sem o fator formal \(\lambda\). O verificador gera a expressão simbólica completa e confirma que os coeficientes de ordens \(0,2,4,6\) do resíduo se anulam após incluir \(W^{(6)}\). Essa forma algorítmica evita transcrição manual de uma expressão longa.

Os dados iniciais são
\[
v_k=(2W_k)^{-1/2},\qquad
v_k'=\left(-iW_k-\frac{W_k'}{2W_k}\right)v_k,
\]
com \(W^{[4]}=\omega+W^{(2)}+W^{(4)}\) e \(W^{[6]}=W^{[4]}+W^{(6)}\).

## Comparação UV

A decomposição é
\[
v_k^{[6]}=\alpha_kv_k^{[4]}+\beta_kv_k^{[4]*},
\quad |\alpha_k|^2-|\beta_k|^2=1.
\]
O diagnóstico energético em três dimensões é
\[
I(K)=\int^K dk\,k^3|\beta_k|^2.
\]
O cálculo usa \(a=\eta^2\), \(m=1\), \(\eta_0=1\), malha logarítmica \(8\le k\le2048\) e ajuste de potência para \(k\ge64\).

## Limites

A lei de potência é ajustada em intervalo finito e não constitui prova assintótica. Convergência de \(I(K)\) é mais fraca que a condição Hadamard. Uma preparação WKB de ordem finita, mesmo sexta, não é declarada Hadamard exata. O estudo não calcula retroação, não escolhe um estado físico único e não liga a preparação ao mecanismo nano-oscilante.
