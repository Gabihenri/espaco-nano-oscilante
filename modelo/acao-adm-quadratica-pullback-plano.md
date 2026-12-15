# Expansão quadrática da ação ADM na parametrização por pullback plano

**Etapa 38 — expansão de \(K^i{}_j\) e da ação gravitacional até segunda ordem.**

## 1. Definições

Usamos
\[
J=I+E,\qquad E_{ij}=\partial_i\partial_jE,\qquad
D_{ij}=\dot E_{ij},
\]
\[
h=a^2J^TJ,\quad N=1+\alpha,\quad N_i=\partial_i\beta.
\]
Defina ainda
\[
B_{ij}=\partial_i\partial_j\beta,\qquad
C_{ij}=\partial_i\partial_j\partial_kE\,\partial_k\beta,
\]
\[
T=\operatorname{Tr}E,\quad U=\operatorname{Tr}(E^2).
\]
Todas as perturbações \(E,\alpha,\beta\) são de primeira ordem; produtos explícitos de duas delas são de segunda ordem.

## 2. Expansão de \(K^i{}_j\)

A fórmula exata é
\[
K^i{}_j=\frac1N\left[
H\delta^i_j+\frac12(h^{-1}\dot h)^i{}_j
-(h^{-1})^{ik}D_kN_j
\right].
\]
As expansões necessárias são
\[
\frac12h^{-1}\dot h
=H I+D+\frac12(DE-3ED)+O(3),
\]
e
\[
h^{-1}D_iN_j
=a^{-2}[B-2EB-C]+O(3).
\]
Portanto escrevemos
\[
K=H I+X_1+X_2+O(3),
\]
com
\[
\boxed{X_1=D-a^{-2}B-H\alpha I}
\]
e
\[
\boxed{
X_2=\frac12(DE-3ED)+2a^{-2}EB+a^{-2}C
-\alpha(D-a^{-2}B)+H\alpha^2I.
}
\]
A ordem dos produtos matriciais foi mantida; em geral \(D\) e \(E\) não comutam.

## 3. Expansão do invariante extrínseco

Para \(K=HI+X_1+X_2\),
\[
K^i{}_jK^j{}_i-K^2
=-6H^2-4H\operatorname{Tr}X_1
+\operatorname{Tr}(X_1^2)-(\operatorname{Tr}X_1)^2
-4H\operatorname{Tr}X_2+O(3).
\]
A medida é
\[
N\sqrt h=a^3(1+m_1+m_2)+O(3),
\]
\[
m_1=\alpha+T,\qquad
m_2=\alpha T+\frac12(T^2-U).
\]
Assim, a contribuição quadrática da curvatura extrínseca é
\[
\boxed{
\begin{aligned}
S_{K}^{(2)}=\frac{M_{\rm Pl}^2}{2}
\int dt\,d^3x\,a^3\bigg\{&
\operatorname{Tr}(X_1^2)-(\operatorname{Tr}X_1)^2
-4H\operatorname{Tr}X_2\\
&-4H(\alpha+T)\operatorname{Tr}X_1
-6H^2m_2
\bigg\}.
\end{aligned}
}
\]
O termo cosmológico contribui
\[
\boxed{
S_\Lambda^{(2)}
=-M_{\rm Pl}^2\Lambda
\int dt\,d^3x\,a^3m_2.
}
\]
Como as fatias são exatamente planas na parametrização por pullback, \(S_{R^{(3)}}=0\) exatamente.

## 4. Ação total quadrática

Somando a expressão acima à ação material da etapa 36, a ação quadrática é
\[
S^{(2)}=S_K^{(2)}+S_\Lambda^{(2)}+S_{m,s}^{(2)},
\]
onde
\[
\begin{aligned}
S_{m,s}^{(2)}=\int a^3\bigg\{&
\left[-F_0+3bf+\frac{4c_2b^2}{\Lambda_{\rm EFT}^4}\right]U\\
&+\left[\frac12F_0-2bf+\frac{4c_1b^2}{\Lambda_{\rm EFT}^4}\right]T^2\\
&+(F_0-2bf)\alpha T-\frac{fb}{a^2}(\partial_i\beta)^2
\bigg\}dt\,d^3x.
\end{aligned}
\]
As equações de lapse e shift devem ser obtidas variando esta ação total, não reutilizando as restrições da parametrização anterior.

## 5. Verificações e ressalvas

- Fundo \(E=\alpha=\beta=0\): \(X_1=X_2=0\) e recupera-se \(K^i{}_j=H\delta^i_j\).
- A expressão preserva a ordem dos produtos não comutativos \(DE\) e \(ED\).
- A conexão contribui pelo termo \(C_{ij}\); omiti-lo altera termos quadráticos shift–cisalhamento.
- O resultado é uma expansão organizada em termos de matrizes e traços. Uma redução para cada modo de Fourier ainda requer integração por partes e condições de contorno explícitas.
- A expressão não demonstra estabilidade: ainda é necessário variar \(\alpha,\beta\), resolver as restrições e obter a ação reduzida para \(E\).

## 6. Próxima etapa

Passar a Fourier para \(k\ne0\), reduzir os traços e integrais espaciais, variar lapse e shift e verificar se o sistema auxiliar é não degenerado. Depois substituir as soluções na ação, sem dividir por coeficientes que possam se anular sem tratar separadamente os casos degenerados. O modo \(k=0\) permanece separado.
