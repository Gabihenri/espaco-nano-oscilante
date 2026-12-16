# C1 — correlação de fases no tensor de tensão escalar

**Escopo:** campo escalar canônico real em patch local/Minkowski; direções e amplitudes fixadas. Não é uma solução cosmológica acoplada.

## 1. Ensemble de fases

Considere
\[
\phi=\sum_{a=1}^N A_a\cos(\mathbf k_a\cdot\mathbf x-\omega_at+\theta_a),
\quad \mathbf k_a=k_a\mathbf n_a,
\]
e \(b_{ai}=A_ak_an_{ai}\), \(w_a=(A_ak_a)^2\). Definimos um ensemble com fase comum uniforme \(\chi\) e desvios independentes gaussianos:
\[
\psi_a=\chi+\delta_a,\qquad
\chi\sim U(0,2\pi),\quad \delta_a\sim\mathcal N(0,\sigma^2).
\]
Cada fase marginal é uniforme. A diferença de duas fases tem característica
\[
\mathbb E[\cos(\delta_a-\delta_b)]=e^{-\sigma^2}=\rho.
\]
Consequentemente,
\[
C_{ab}=\mathbb E[\sin\psi_a\sin\psi_b]
=\begin{cases}
1/2,&a=b,\\
\rho/2,&a\ne b.
\end{cases}
\]
O parâmetro \(\rho\in[0,1]\) mede a coerência comum: \(\rho\to0\) aproxima fases independentes; \(\rho=1\) é sincronização completa.

## 2. Tensor médio

Como \(\partial_i\phi=-\sum_a b_{ai}\sin\psi_a\), a média do tensor espacial de gradientes é
\[
G_{ij}=\langle\partial_i\phi\partial_j\phi\rangle
=\sum_{a,b}b_{ai}C_{ab}b_{bj}
=\boxed{B^TCB}.
\]
Sua parte sem traço é a tensão anisotrópica média. A métrica espacial proporcional a \(\delta_{ij}\), a energia cinética e o potencial não alteram essa parte sem traço no patch local.

Com \(C=\tfrac12[(1-\rho)I+\rho\mathbf1\mathbf1^T]\):
\[
G=\frac12(1-\rho)\sum_a w_a\mathbf n_a\mathbf n_a^T
+\frac12\rho\,\mathbf v\mathbf v^T,
\qquad
\mathbf v=\sum_a\sqrt{w_a}\,\mathbf n_a.
\]
O primeiro termo é o tensor incoerente ponderado; o segundo é a contribuição coerente de interferência. Para \(\rho=0\), recupera-se a média independente. Para \(\rho=1\), \(G=\tfrac12\mathbf v\mathbf v^T\) é de posto um e, se \(\mathbf v\ne0\), a razão \(\|G^{TF}\|_F/\operatorname{tr}G=\sqrt{2/3}\).

## 3. Resultado conceitual

A isotropia da distribuição de direções, por si só, não determina a tensão média quando as fases são correlacionadas. A interferência depende também da soma vetorial ponderada \(\mathbf v\) e da realização direcional. Mesmo para direções sorteadas isotropicamente, uma configuração finita pode ter \(\mathbf v\ne0\).

A independência de fases não é uma consequência automática de direções isotrópicas. Deve ser justificada pela dinâmica, pelo ensemble físico ou por uma média espaço-temporal apropriada. Ressonâncias entre frequências podem impedir que a média temporal elimine determinados termos cruzados.

## 4. Verificador

Script `verificadores/C1_fases_correlacionadas.py`; workflow `.github/workflows/C1-fases-correlacionadas.yml`.
- 24 modos, pesos \(w_a=0.82^a\), direções isotrópicas fixadas;
- cinco larguras de fase \(\sigma\in\{2,1,0.5,0.1,0\}\);
- 65536 amostras de fase por caso;
- compara o tensor amostrado com \(B^TCB\), tolerância relativa de 2,5%;
- verifica o limite coerente de posto um.

## 5. Estado epistemológico

**DERIVADO:** matriz de covariância de fases e expressão \(G=B^TCB\) para o ensemble especificado.

**TESTÁVEL:** convergência Monte Carlo para cada valor de \(\sigma\), na configuração finita escolhida.

**EM ABERTO:** se a dinâmica do Espaço Nano-Oscilante gera, preserva ou destrói coerência; como a expansão FLRW altera as fases; como a média física deve ser definida; como a resposta métrica modifica o ensemble.

Não se conclui que a sincronização descrita seja fisicamente realizada no modelo. Não se afirma backreaction ou isotropização cosmológica.
