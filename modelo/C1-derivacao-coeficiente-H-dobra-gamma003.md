# Derivação simbólica do coeficiente H da dobra C1 (γ = 0,03)

Considere, com σ ∈ {−1,+1} e s=√δ,

\[
x_σ=Ω_σ-Ω_c=σCs+Ds²+σEs³+Gs⁴+σHs⁵+O(s⁶).
\]

A condição é F(εc+s², Ωc+xσ)=0. Todas as derivadas são avaliadas no ponto crítico e F_{ij}=∂_ε^i∂_Ω^jF.

Extraindo o coeficiente de s⁶ da série multivariável, obtém-se uma expressão independente do sinal do ramo:

\[
C F_{02}H+N_H=0,
\]

\[
\begin{aligned}
N_H={}&\frac{C^6}{720}F_{06}+\frac{C^4D}{24}F_{05}+\frac{C^4}{24}F_{14}
+\frac{C^3E}{6}F_{04}+\frac{C^2D^2}{4}F_{04}\\
&+\frac{C^2D}{2}F_{13}+\frac{C^2G}{2}F_{03}+\frac{C^2}{4}F_{22}
+CD E F_{03}+CE F_{12}\\
&+\frac{D^3}{6}F_{03}+\frac{D^2}{2}F_{12}+DG F_{02}
+\frac{D}{2}F_{21}+\frac{E^2}{2}F_{02}+G F_{11}+\frac16F_{30}.
\end{aligned}
\]

Assim, \(H=-N_H/(C F_{02})\).

**Correção metodológica:** a primeira fórmula omitia F30/6, proveniente da terceira derivada em ε, e atribuía indevidamente um fator σ ao coeficiente inteiro. A extração completa mostra que o coeficiente de s⁶ é independente de σ; portanto H é comum aos ramos, aparecendo como σHs⁵ em xσ. A primeira CI falhou nessa identidade; a fórmula corrigida será submetida a nova CI.

A fórmula exige derivadas até sexta ordem em Ω e derivadas mistas F14, F22, F21, além de F30. A derivação numérica independente por sensibilidades variacionais foi homologada na CI 49856680561: H = 0,06866250048427. Foram testadas 36 raízes (seis δ, dois ramos, três configurações DOP853); o erro relativo normalizado máximo da expansão de cinco termos foi 1,207288×10⁻⁸, contra 1,208524×10⁻⁶ com quatro termos, com ganho de aproximadamente 100,10× no erro absoluto máximo. A validação é numérica em malha finita; não demonstra analiticidade, raio rigoroso de convergência ou completude global.
