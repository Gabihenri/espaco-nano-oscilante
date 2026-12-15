# Produtos quadráticos da curvatura extrínseca — Etapa 205

**Escopo:** bloco \(-NEE_{ij}+2NE_{ik}E^k{}_j\) da equação espacial ADM, isolado e projetado em TT. Não constitui a fonte geométrica completa.

## 1. Variável mista e expansão

No gauge espacialmente plano escalar de primeira ordem, escreva
\[
E_i{}^j=H\delta_i{}^j+X_i{}^j,\qquad
X_i{}^j=-a^{-2}\partial_i\partial^j\chi_1-H\alpha_1\delta_i{}^j.
\]
Com a convenção Fourier \(e^{i\mathbf p\cdot\mathbf x}\),
\[
X_{i}{}^{j}(\mathbf p)=
\left(\frac{p_i p_j}{a^2}\chi_{\mathbf p}
-H\alpha_{\mathbf p}\delta_{ij}\right).
\]
A expansão escalar é \(E=3H+\operatorname{tr}X\). O bloco misto da equação ADM é
\[
\mathscr B_i{}^j=N[-E E_i{}^j+2E_i{}^kE_k{}^j],
\qquad N=1+\alpha_1+O(2).
\]
Até segunda ordem:
\[
\mathscr B_i{}^j=
\underbrace{[-3H^2\delta_i{}^j+H X_i{}^j
-H(\operatorname{tr}X)\delta_i{}^j]}_{\text{ordens 0 e 1}}
+\underbrace{[-(\operatorname{tr}X)X_i{}^j
+2X_i{}^kX_k{}^j
+\alpha_1 H X_i{}^j
-\alpha_1 H(\operatorname{tr}X)\delta_i{}^j]}_{\text{ordem 2}}
+O(3).
\]
O último termo proporcional a \(\delta_i{}^j\) não contribui à projeção TT. O bloco linear \(H X_i{}^j\) tem Hessiano mais termo de traço, ambos anulados por TT para \(\mathbf k\ne0\).

Portanto, para o tensor com índices espaciais inferiores, usando \(E_{ij}=a^2 E_i{}^k\delta_{kj}\) no fundo plano:
\[
\boxed{
\Lambda_{ij}{}^{lm}\mathscr B_{lm}^{(2)}
=a^2\Lambda_{ij}{}^{lm}
\left[
2(X^2)_{lm}-(\operatorname{tr}X)X_{lm}
+H\alpha_1X_{lm}
\right].
}
\]
O fator \(a^2\) converte o bloco misto em covariante. A expressão é avaliada por convolução: \(X^2\) e \((\operatorname{tr}X)X\) são produtos de campos no mesmo instante. O projetor usa o vetor de saída \(\mathbf k=\mathbf p+\mathbf q\).

## 2. Núcleo de convolução

Defina \(X(\mathbf p)\) pela expressão acima. O coeficiente ordenado de \(\mathbf p,\mathbf q\) é
\[
\mathscr K_{ij}(\mathbf p,\mathbf q)
=2X_i{}^m(\mathbf p)X_{mj}(\mathbf q)
-\operatorname{tr}X(\mathbf p)X_{ij}(\mathbf q)
+H\alpha_{\mathbf p}X_{ij}(\mathbf q).
\]
A soma sobre todos os pares ordenados \(\mathbf p+\mathbf q=\mathbf k\) inclui automaticamente a simetrização total do produto. A saída TT é
\[
\mathscr B_{ij,\mathrm{TT}}^{(2)}(\mathbf k)
=a^2\Lambda_{ij}{}^{lm}(\hat{\mathbf k})
\sum_{\mathbf p+\mathbf q=\mathbf k}\mathscr K_{lm}(\mathbf p,\mathbf q).
\]
A parcela \(-\alpha H\,\operatorname{tr}X\,\delta_{ij}\) foi omitida porque é proporcional à identidade antes da projeção.

## 3. Verificações

O verificador calcula o produto quadrático em espaço real numa caixa periódica e compara seu coeficiente FFT com a convolução explícita. Também testa simetria, transversalidade e traço nulo após TT, o limite \(\alpha=\chi=0\), o anulamento TT do bloco linear e o caso não colinear.

**Derivado:** expansão algébrica do bloco \(-NEE_{ij}+2NE_{ik}E^k{}_j\) até ordem quadrática, na convenção ADM da Etapa 202.

**Verificado:** identidade entre convolução e produto espectral em uma configuração periódica e propriedades do projetor.

**Ainda aberto:** restrições de segunda ordem, os demais blocos \(D_iD_jN\), \(R_{ij}^{(3)}\), Lie e matéria em conjunto, e igualdade com a fonte \(A-\dot B\) da Etapa 201. O fator de conversão para a equação tensorial canônica só será fixado após reunir e linearizar todos os blocos.
