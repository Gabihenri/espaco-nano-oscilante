# Etapa 103 — jato quadrático multivariado e robustez geométrica

## 1. Objetivo

Na etapa 102, variamos (c_L) e (p=c_1+c_2), mantendo fixos (c_T,q,\ell,Z) e a parte de (c_1) que não se cancela. Agora perturbamos simultaneamente
\[
c_L,\ c_T,\ c_1,\ c_2,\ q,\ \ell=\Lambda_{\rm EFT}^4,\ Z.
\]
A pergunta é se a supressão quadrática era consequência de coordenadas escolhidas ou da estrutura de fatoração do coeficiente singular.

## 2. Coeficiente exato

Escreva (a=c_L), (b=c_T). O coeficiente do polo frontal no canal (LL\to TL_t) é
\[
C_{\rm gen}=K(a,b,q,\ell,Z)(c_1+c_2)\mathcal B,
\]
onde
\[
K=-\frac{384bq^2(a^2-1)(a-b)}
{\ell^2Z^3a(a+b)^3},
\]
e
\[
\mathcal B=2c_1(a^2+1)+c_2(3-a^2).
\]
A fatoração é exata no domínio regular (0<a<b<1), com (q,\ell,Z\ne0).

## 3. Perturbação completa

Tomamos um ponto-base
\[
a_0=\frac1{\sqrt3},\quad
b=b_0,\quad c_1=h_0,\quad c_2=-h_0,
\]
e perturbações independentes
\[
\begin{aligned}
a&=a_0+\epsilon_a, & b&=b_0+\epsilon_b,\\
c_1&=h_0+\epsilon_1, & c_2&=-h_0+\epsilon_2,\\
q&=q_0+\epsilon_q, & \ell&=\ell_0+\epsilon_\ell,\\
Z&=Z_0+\epsilon_Z.
\end{aligned}
\]
Defina (p=\epsilon_1+\epsilon_2). A expansão do segundo fator é
\[
\mathcal B=
2\sqrt3h_0\epsilon_a+\frac83p+O(\epsilon^2).
\]
Como (c_1+c_2=p), o produto dos fatores excepcionais já é de grau dois. Consequentemente, as variações do prefator (K) só podem contribuir a partir do grau total três.

O resultado exato do jato de Taylor até grau total dois é
\[
\boxed{
C_{\rm gen}=
K_0\,p\left(
2\sqrt3h_0\epsilon_a+\frac83p
\right)+O(\|\epsilon\|^3),
}
\]
com
\[
\boxed{
K_0=
-\frac{2304\sqrt3b_0q_0^2(3b_0-\sqrt3)}
{\ell_0^2Z_0^3(3b_0+\sqrt3)^3}.
}
\]

**Conclusão central:** (epsilon_b,epsilon_q,epsilon_\ell,epsilon_Z) e a variação independente (epsilon_1) não aparecem no jato quadrático, exceto por (p=epsilon_1+epsilon_2). Elas modificam o coeficiente apenas a partir da ordem cúbica. A forma quadrática não é um artefato de manter esses parâmetros congelados.

## 4. Geometria das superfícies

As duas superfícies exatas são
\[
p=0,
\qquad
\mathcal B=0.
\]
O coeficiente é o produto dessas duas funções suaves multiplicado por um prefator não nulo no ponto-base regular. Assim, o cruzamento é uma interseção transversal das duas superfícies no espaço de parâmetros: genericamente, o produto começa na ordem dois.

A conclusão é mais forte que uma expansão em coordenadas específicas: qualquer mudança suave e não singular de coordenadas preserva a ordem de anulação do produto. Os coeficientes numéricos do jato mudam, mas a ausência de termos de primeira ordem não.

## 5. Exemplo

Para (b_0=4/5), (q_0=\ell_0=Z_0=h_0=1):
\[
K_0\approx-30.2259221.
\]
Logo
\[
C_{\rm gen}\approx
-30.2259221\,p
\left(3.4641016\epsilon_a+2.6666667p\right)
+O(\|\epsilon\|^3).
\]
É uma ilustração do modelo matemático EFT, não um ajuste a dados ou evidência de um mecanismo físico nano-oscilatório.

## 6. Classificação e limitações

- **Demonstrado algebricamente:** fatoração exata do coeficiente singular em duas funções excepcionais.
- **Demonstrado por expansão simbólica multivariada:** o jato de grau um é nulo; o jato de grau dois tem a forma acima, incluindo variações simultâneas de (c_T,c_1,c_2,q,\ell,Z).
- **Demonstrado:** a ordem de anulação quadrática é preservada por mudanças suaves e não singulares de coordenadas.
- **Não demonstrado:** regularidade da amplitude completa fora das superfícies, comportamento de todos os canais, loops, unitariedade, validade perturbativa ou estabilidade gravitacional completa.
- **Limite:** a conclusão diz respeito ao coeficiente de (1/s) em um canal de árvore. Fora das superfícies excepcionais, mesmo um coeficiente quadraticamente pequeno continua multiplicando (1/s).

