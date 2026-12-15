# Termo de Lie do shift na equação tensorial ADM — Etapa 204

**Escopo restrito:** contribuição quadrática escalar do termo \(\mathcal L_\beta E_{ij}\) na equação de evolução ADM. Não é a fonte geométrica total.

## 1. Convenções e expansão

Mantemos
\[
E_{ij}=\frac{1}{2N}(\dot h_{ij}-D_i\beta_j-D_j\beta_i),\qquad E_{ij}^{(0)}=a^2H\delta_{ij},
\]
com gauge espacialmente plana no setor escalar de primeira ordem,
\[
h_{ij}=a^2\delta_{ij},\quad N=1+\alpha_1,\quad
\beta_i=\partial_i\chi_1,\quad \beta^i=a^{-2}\partial_i\chi_1.
\]
Até primeira ordem,
\[
E_{ij}^{(1)}=-\partial_i\partial_j\chi_1-a^2H\alpha_1\delta_{ij}.
\]
A derivada de Lie de um tensor covariante de posto dois é
\[
(\mathcal L_\beta E)_{ij}
=\beta^k\partial_kE_{ij}
+E_{ik}\partial_j\beta^k+E_{kj}\partial_i\beta^k.
\]

## 2. Separação da contribuição quadrática

A parcela linear construída com \(E_{ij}^{(0)}\) é
\[
(\mathcal L_{\beta_1}E^{(0)})_{ij}
=H(\partial_i\partial_j+\partial_j\partial_i)\chi_1
=2H\partial_i\partial_j\chi_1.
\]
Para cada modo Fourier não nulo, sua projeção TT é zero, pois é um Hessiano longitudinal.

A parte quadrática escalar que resta é
\[
\boxed{
\begin{aligned}
\mathcal L^{(2)}_{\beta E,ij}={}&
\beta_1^k\partial_kE_{ij}^{(1)}
+E_{ik}^{(1)}\partial_j\beta_1^k
+E_{kj}^{(1)}\partial_i\beta_1^k.
\end{aligned}}
\]
Não se pode descartar esses produtos pelo argumento aplicado ao Hessiano linear: produtos de modos diferentes têm vetor de saída \(\mathbf k=\mathbf p+\mathbf q\), e em geral possuem componente TT.

Na convenção da equação da Etapa 202,
\[
(\partial_t-\mathcal L_\beta)E_{ij}=\text{demais blocos},
\]
ao isolar \(\partial_t E_{ij}\), este bloco entra no lado direito com sinal positivo. A conversão da equação para o operador tensorial normalizado exige ainda combinar os demais termos lineares em \(\gamma_{ij}^{(2)}\); esta etapa não recalibra esse operador.

## 3. Núcleo de Fourier

Para
\[
\chi(\mathbf x)=\sum_{\mathbf p}\chi_{\mathbf p}e^{i\mathbf p\cdot\mathbf x},
\quad
\alpha(\mathbf x)=\sum_{\mathbf p}\alpha_{\mathbf p}e^{i\mathbf p\cdot\mathbf x},
\]
defina
\[
\beta^k_{\mathbf p}=\frac{i p_k}{a^2}\chi_{\mathbf p},\qquad
E^{(1)}_{ij,\mathbf p}
=p_ip_j\chi_{\mathbf p}-a^2H\alpha_{\mathbf p}\delta_{ij}.
\]
Então o coeficiente ordenado do par \((\mathbf p,\mathbf q)\) é
\[
\begin{aligned}
\mathcal L_{\beta E,ij}(\mathbf p,\mathbf q)
={}&-\frac{\mathbf p\cdot\mathbf q}{a^2}
\chi_{\mathbf p}E^{(1)}_{ij,\mathbf q}\\
&-\frac{q_jq_k}{a^2}\chi_{\mathbf q}E^{(1)}_{ik,\mathbf p}
-\frac{q_iq_k}{a^2}\chi_{\mathbf q}E^{(1)}_{kj,\mathbf p}.
\end{aligned}
\]
Somar todos os pares ordenados com \(\mathbf p+\mathbf q=\mathbf k\) produz a convolução completa. O projetor TT é aplicado somente ao modo de saída:
\[
\mathcal T_{ij}(\mathbf k)
=\Lambda_{ij}{}^{lm}(\hat{\mathbf k})
\sum_{\mathbf p+\mathbf q=\mathbf k}
\mathcal L_{\beta E,lm}(\mathbf p,\mathbf q).
\]

## 4. Verificação e limites

O verificador implementa diretamente a expressão tensorial e testa simetria sob troca dos índices livres, transversalidade e traço nulo após projeção, anulação do termo linear Hessiano e um caso não colinear não nulo. Ele também compara a soma explícita da convolução com a avaliação em espaço real em uma caixa periódica discreta.

**Derivado:** o bloco quadrático de Lie do shift e seu núcleo de convolução, com sinal de inserção identificado na forma \(\partial_t E=\mathcal L_\beta E+\cdots\).

**Não demonstrado:** a fonte geométrica total, a equivalência com \(A-\dot B\), ou a validade das restrições de segunda ordem. A contribuição não deve ser interpretada isoladamente como fonte física completa.
