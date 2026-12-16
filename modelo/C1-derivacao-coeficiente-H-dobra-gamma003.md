# Derivação simbólica do coeficiente H da dobra C1 (γ = 0,03)

Considere a expansão dos ramos, com σ ∈ {−1,+1} e s=√δ:

\[
x_σ=Ω_σ-Ω_c=σCs+Ds²+σEs³+Gs⁴+σHs⁵+O(s⁶).
\]

A condição é F(εc+s², Ωc+xσ)=0. Todas as derivadas abaixo são avaliadas no ponto crítico. Escreva F_{ij}=∂_ε^i∂_Ω^jF.

Extraindo o coeficiente de s⁶ da série multivariável e usando σ²=1, obtém-se uma equação independente do sinal do ramo:

\[
F_{02}CH+N_H=0,
\]

onde

\[
\begin{aligned}
N_H={}&\frac{C^6}{720}F_{06}
+\frac{C^4D}{24}F_{05}
+\frac{C^4}{24}F_{14}
+\frac{C^3E}{6}F_{04}
+\frac{C^2D^2}{4}F_{04}\\
&+\frac{C^2D}{2}F_{13}
+\frac{C^2G}{2}F_{03}
+\frac{C^2}{4}F_{22}
+CD E F_{03}
+CE F_{12}\\
&+\frac{D^3}{6}F_{03}
+\frac{D^2}{2}F_{12}
+DG F_{02}
+\frac{D}{2}F_{21}
+\frac{E^2}{2}F_{02}
+G F_{11}.
\end{aligned}
\]

Portanto,

\[
\boxed{H=-\frac{N_H}{C F_{02}}.}
\]

A fórmula requer derivadas até sexta ordem em Ω, incluindo F_{06}, e derivadas mistas F_{14}, F_{22}, F_{21}. A extração simbólica também verifica que H é o mesmo coeficiente nos dois ramos, aparecendo multiplicado por σ em xσ.

## Limites

Esta é uma identidade formal da série local. Não fornece o valor numérico de H, não demonstra que F seja analítica no domínio relevante, nem prova convergência ou raio rigoroso da expansão. A implementação variacional e a validação contra raízes diretas são etapas separadas.
