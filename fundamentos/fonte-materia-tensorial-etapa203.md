# Fonte tensorial da matéria escalar: bloco TT — Etapa 203

**Modelo:** GR + escalar canônico minimamente acoplado; perturbação escalar de primeira ordem em gauge espacialmente plana. Esta etapa isola somente o bloco de tensão espacial da matéria na equação ADM da Etapa 202.

## 1. Tensão espacial do escalar

Para
\[
S_\phi=\int d^4x\sqrt{-g}\left[-\frac12g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi-V(\phi)\right],
\]
a tensão espacial medida pelo observador normal é
\[
S_{ij}=D_i\phi D_j\phi+
h_{ij}\left[\frac{(\dot\phi-\beta^k\partial_k\phi)^2}{2N^2}
-\frac12h^{kl}\partial_k\phi\partial_l\phi-V(\phi)\right].
\]
Escreva \(\phi=\bar\phi(t)+Q(t,\mathbf x)\) e
\(h_{ij}=a^2(\delta_{ij}+\gamma_{ij}^{(2)}+\cdots)\), sem tensor de primeira ordem. Então
\[
D_i\phi D_j\phi=\partial_iQ\,\partial_jQ+O(3).
\]
O segundo termo de \(S_{ij}\) é proporcional a \(h_{ij}\). Em ordem quadrática escalar, sua parte proporcional a \(\delta_{ij}\) é eliminada pelo projetor TT em cada modo não nulo. A parcela proporcional a \(\gamma_{ij}^{(2)}\) pertence ao operador linear tensorial, não à fonte quadrática escalar. Como \(D_i\bar\phi=0\), o fator lapse \(N=1+\alpha_1+\cdots\) não multiplica uma tensão anisotrópica de primeira ordem: sua primeira correção ao gradiente anisotrópico seria de ordem cúbica.

Logo, para \(\mathbf k\ne0\), a contribuição TT da tensão espacial quadrática é
\[
\boxed{\Lambda_{ij}{}^{lm}S_{lm}^{(2)}
=\Lambda_{ij}{}^{lm}\,[\partial_lQ\,\partial_mQ].}
\]
Esta conclusão é específica ao escalar canônico e à ausência de tensor de primeira ordem.

## 2. Núcleo de Fourier

Com a convenção \(Q(\mathbf x)=\sum_{\mathbf p}Q_{\mathbf p}e^{i\mathbf p\cdot\mathbf x}\),
\[
[\partial_lQ\,\partial_mQ]_{\mathbf k}
=-\sum_{\mathbf p+\mathbf q=\mathbf k}p_lq_mQ_{\mathbf p}Q_{\mathbf q}.
\]
Como a soma percorre pares ordenados, o núcleo equivalente explicitamente simétrico é
\[
-\frac12\sum_{\mathbf p+\mathbf q=\mathbf k}
(p_lq_m+q_lp_m)Q_{\mathbf p}Q_{\mathbf q}.
\]
Portanto
\[
\boxed{\Pi_{ij}^{(S)}(\mathbf k)
=-\frac12\Lambda_{ij}{}^{lm}(\hat{\mathbf k})
\sum_{\mathbf p+\mathbf q=\mathbf k}
(p_lq_m+q_lp_m)Q_{\mathbf p}Q_{\mathbf q}.}
\]
Não se deve projetar os modos pais separadamente: a direção do projetor é a do modo de saída \(\mathbf k=\mathbf p+\mathbf q\).

Na equação tensorial normalizada da Etapa 199, este bloco isolado fornece
\[
\ddot\gamma_{ij}+3H\dot\gamma_{ij}
+\frac{k^2}{a^2}\gamma_{ij}
=\frac{2\kappa}{a^2}\Lambda_{ij}{}^{lm}
[\partial_lQ\,\partial_mQ]_{\mathbf k}
+\text{demais blocos geométricos}.
\]
O coeficiente é fixado pela normalização da ação tensorial quadrática e reproduz o vértice direto já auditado; não é uma estimativa nova.

## 3. Relação com as etapas 200–202

A contribuição acima é o bloco anisotrópico direto da matéria. Ela não contém os termos matéria–shift nem os termos gravitacionais da ação \(hQQ\) da Etapa 200. Esses termos surgem da geometria ADM e da eliminação das restrições; não podem ser descartados com o argumento de que a tensão espacial é isotrópica.

A comparação completa com a derivada funcional \(A-\dot B\) da Etapa 201 continua em aberto. A presente etapa não afirma equivalência entre a equação geométrica completa e a ação cúbica.

## 4. Verificação reproduzível

O verificador usa o projetor TT tridimensional para testar:
- simetria e transversalidade do núcleo de saída;
- traço nulo;
- anulação para tríades colineares;
- resposta não nula para uma tríade não colinear de controle;
- invariância do resultado sob troca dos dois modos pais;
- recuperação algébrica do fator \(2\kappa/a^2\).

São testes do núcleo e da projeção, não uma validação da fonte ADM completa nem das restrições de segunda ordem.

## 5. Conclusão e limites

**Derivado:** a forma TT da tensão espacial quadrática do escalar canônico e seu núcleo de convolução em Fourier.

**Verificado:** propriedades algébricas do núcleo em tríades de controle.

**Ainda aberto:** expansão geométrica quadrática completa, restrições hamiltoniana e de momento em segunda ordem, igualdade modo a modo com \(A-\dot B\), setor vetorial e independência de gauge.

Não são calculados espectro observável, energia de ondas gravitacionais, backreaction ou conversão para escala nanométrica.
