# Hessiana interagente em truncagem comum QQQ + hQQ — Etapa 253

## 1. Objetivo e restrição de Fourier

A Etapa 252 forneceu a Hessiana livre para \(Q\) e \(h_g\). Esta etapa constrói uma truncagem de interação que contém simultaneamente:
- o vértice escalar \(QQQ\) da Etapa 196;
- o vértice tensor–escalar–escalar \(hQQ\) das Etapas 200 e 250.

Os dois vértices não vivem no mesmo suporte de Fourier se forem tratados como uma configuração de apenas dois modos escalares. O termo \(QQQ\) requer três rótulos escalares \((p,q,r)\) com
\[
\mathbf p+\mathbf q+\mathbf r=0.
\]
O termo \(hQQ\) pode usar os modos escalares \(p,q\) e o tensor \(h_r\), com
\[
\mathbf p+\mathbf q-\mathbf k_r=0
\]
na convenção em que o tensor absorve o momento oposto à soma dos dois escalares. A amplitude escalar \(Q_r\) e a amplitude tensorial \(h_r\) são variáveis independentes, embora compartilhem o módulo do momento.

Logo a base de velocidades desta truncagem é
\[
\mathbf v=(\dot Q_p,\dot Q_q,\dot Q_r,\dot h_r).
\]

## 2. Projeção da ação escalar cúbica

Partimos da densidade da Etapa 196, antes de integrações por partes adicionais:
\[
\begin{aligned}
\mathcal L_{QQQ}^{(3)}=a^3\Bigg\{&
\frac{6H^2\alpha^3+4H\alpha^2\nabla^2\chi/a^2
-\alpha[(\partial_i\partial_j\chi)^2-(\nabla^2\chi)^2]/a^4}{2\kappa}\\
&-\frac{\dot Q\,\partial_i\chi\,\partial_iQ}{a^2}
-\frac{\alpha}{2}\dot Q^2
+\frac{\alpha\dot{\bar\phi}}{a^2}\partial_i\chi\,\partial_iQ
+\alpha^2\dot{\bar\phi}\dot Q
-\frac12\alpha^3\dot{\bar\phi}^{\,2}\\
&-\frac{\alpha}{2a^2}(\partial Q)^2
-\frac12\alpha V_{\phi\phi}Q^2
-\frac16V_{\phi\phi\phi}Q^3
\Bigg\}.
\end{aligned}
\]
Para cada modo não homogêneo:
\[
\alpha_i=A_iQ_i,\qquad
\nabla^2\chi_i=U\dot Q_i+Z_iQ_i,
\]
\[
U=-\frac{\kappa a^2\dot{\bar\phi}}{2H},\qquad
Z_i=-\frac{\kappa a^2}{2H}(V_\phi+2VA_i),
\qquad
\chi_i=-\frac{\nabla^2\chi_i}{k_i^2}.
\]
Os produtos de gradientes são projetados usando
\[
\partial\chi_i\cdot\partial Q_j
=-(\mathbf k_i\cdot\mathbf k_j)\chi_iQ_j,
\]
e
\[
[(\partial_a\partial_b\chi)^2-(\nabla^2\chi)^2]_{ij}
=[(\mathbf k_i\cdot\mathbf k_j)^2-k_i^2k_j^2]\chi_i\chi_j.
\]
O verificador soma as seis permutações dos rótulos distintos \(p,q,r\), impondo as relações geométricas do triângulo de Fourier:
\[
\mathbf k_p\cdot\mathbf k_q=(k_r^2-k_p^2-k_q^2)/2,
\]
e ciclicamente. A soma é o coeficiente de uma tríade ordenada; a reconstrução para campos reais ainda deve acrescentar a convenção explícita de conjugação e evitar dupla contagem.

## 3. Bloco \(hQQ\)

Mantemos a estrutura restaurada:
\[
L_{hQQ}^{(3)}=h_rA_{pq}+B_{pq}\dot h_r.
\]
Com os dois slots ordenados, a Etapa 250 implica:
\[
\frac{\partial^2L_{hQQ}}{\partial\dot Q_p\partial\dot Q_q}
=h_r(g_{21}+g_{22})K_pK_q\dot{\bar\phi}^{\,2},
\]
\[
\frac{\partial^2L_{hQQ}}{\partial\dot Q_p\partial\dot h_r}
=b_2A_qQ_qK_p\dot{\bar\phi},
\qquad
\frac{\partial^2L_{hQQ}}{\partial\dot Q_q\partial\dot h_r}
=b_1A_pQ_pK_q\dot{\bar\phi}.
\]
A equação tensorial associada continua \(A_{pq}-\dot B_{pq}\). A amplitude \(Q_r\) não participa deste vértice particular.

## 4. Hessiana da truncagem

Seja \(W^{(2)}=\operatorname{diag}(w_p,w_q,w_r,w_h)\) o bloco quadrático livre com a normalização modal já fixada. A Hessiana interagente truncada é
\[
\boxed{
W_{\rm trunc}=W^{(2)}
+\frac{\partial^2L_{QQQ}^{(3)}}{\partial\mathbf v\,\partial\mathbf v^T}
+\frac{\partial^2L_{hQQ}^{(3)}}{\partial\mathbf v\,\partial\mathbf v^T}.
}
\]
A matriz é simétrica. O bloco \(QQQ\) ocupa somente o subespaço escalar \(3\times3\); o bloco \(hQQ\) ocupa os slots \((p,q,h)\) e não possui entradas com \(\dot Q_r\). A soma é estruturalmente consistente porque os dois termos foram projetados na mesma truncagem de quatro velocidades, mas seus coeficientes modais ainda dependem da normalização comum da caixa e dos modos reais.

## 5. O que esta etapa estabelece — e o que não estabelece

**Demonstrado simbolicamente:** projeção algébrica da densidade escalar cúbica para uma tríade ordenada com fechamento triangular; Hessiana escalar \(3\times3\) simétrica; Hessiana \(hQQ\) com os elementos mistos da Etapa 250; decomposição aditiva da Hessiana truncada em bloco livre, \(QQQ\) e \(hQQ\).

**Ainda não demonstrado:** determinante explicitamente avaliado em um fundo e triângulo numérico; positividade da Hessiana interagente; independência da escolha de gauge; equivalência após integrações por partes/fronteiras; soma de todas as polarizações e todos os modos conjugados; inclusão de \(Qhh\), \(hhh\) e demais interações necessárias a uma dinâmica conjunta completa.

**Importante:** uma Hessiana truncada singular ou não positiva, caso apareça em uma escolha de amplitudes, não basta para inferir um novo grau de liberdade ou instabilidade física. Lapse e shift são variáveis auxiliares já eliminadas pelas restrições lineares; o diagnóstico físico exige a ação reduzida completa, a mesma ordem perturbativa e controle das restrições.

## 6. Próximo passo técnico

A Etapa 254 deverá:
1. fixar uma tríade concreta não degenerada e a convenção de modos reais/conjugados;
2. substituir o fundo da Etapa 196 e os kernels lineares;
3. avaliar \(W_{\rm trunc}\), seus autovalores e determinante em uma varredura de amplitudes;
4. comparar a Hessiana com e sem os termos de fronteira explicitados;
5. manter o resultado como diagnóstico de truncagem, não como critério final de estabilidade cosmológica.

## 7. Reprodução

\`python verificadores/hessiana-interagente-triade-QQQ-hQQ-etapa253.py\`.
