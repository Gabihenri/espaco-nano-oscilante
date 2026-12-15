# Etapa 104 — fatoração angular exata da amplitude completa em um ponto ajustado

## 1. Escopo

A etapa 103 tratou do coeficiente do polo frontal em parâmetros gerais. Nesta etapa, avançamos para a amplitude física completa, incluindo contato quártico e trocas (s,t,u), com modos internos longitudinais e transversais, mantendo o índice externo aberto antes da projeção.

Escolhemos um ponto não degenerado da família ajustada:
\[
c_L=\frac1{\sqrt3},\quad c_T=b=\frac45,\quad
c_2=-c_1,\quad
g=\frac{c_1q^2}{\ell Z}=g_*(b),
\]
com (q=\ell=Z=1). Logo (c_1=g_*(4/5)).

Este ponto é um teste exato representativo, não uma demonstração para toda a superfície excepcional.

## 2. Resultado da reconstrução completa

Com (s=\sin\theta\), (c=\sqrt{1-s^2}), e a polarização transversal física (t=(-s,c,0)), a amplitude completa simplifica exatamente para
\[
\boxed{
\mathcal M_t(s)=
-\frac{256}{75}s^3\sqrt{1-s^2}
\frac{N(s^2)}{Q(s^2)}.
}
\]
Os polinômios são
\[
\begin{aligned}
N(x)={}&
(-31736513958727680000+18324936587059200000\sqrt3)x^2\\
&+(-184857232699679810400+106728878651161522000\sqrt3)x\\
&+80895831140333736594-46705184418083934435\sqrt3,
\end{aligned}
\]
e
\[
\begin{aligned}
Q(x)={}&
(-28555381284986880000+16424304191078400000\sqrt3)x^2\\
&+(-165968334996461681200+95818978768720240000\sqrt3)x\\
&+72904030829891656053-42091191093025760160\sqrt3.
\end{aligned}
\]

Como
\[
Q(0)=72904030829891656053
-42091191093025760160\sqrt3\ne0,
\]
o quociente é regular em uma vizinhança de (s=0). Portanto, neste ponto ajustado,
\[
\boxed{\mathcal M_t(s)=C_3(4/5)s^3+O(s^5).}
\]
O coeficiente é positivo e coincide exatamente com a fórmula geral (C_3(b)) da etapa 100:
\[
C_3(4/5)=
\frac{4689197191787008}{6190536169154425}
+\frac{9746550941199104\sqrt3}{3714321701492655}
\approx5.3024593254463.
\]

## 3. O que a fatoração demonstra

A fatoração não é apenas uma expansão assintótica: para este ponto de parâmetros, a amplitude completa de árvore contém exatamente o fator (s^3) em toda a expressão angular em que a parametrização é regular. O fator adicional (sqrt{1-s^2}) e o quociente (N/Q) são regulares perto do frontal.

Isso mostra que, neste exemplo, o cancelamento não se limita ao coeficiente líder do polo estudado nas etapas anteriores: a soma completa de diagramas apresenta uma supressão cúbica exata da amplitude transversal física.

## 4. Limites

- **Demonstrado simbolicamente neste ponto:** reconstrução contato + canais (s,t,u), com modos internos L/T.
- **Demonstrado simbolicamente neste ponto:** fatoração angular exata por (s^3).
- **Demonstrado:** (Q(0)\ne0) e a expansão frontal começa em (s^3).
- **Demonstrado:** o coeficiente de (s^3) coincide com a expressão da etapa 100.
- **Não demonstrado:** fatoração exata por (s^3) para todos os pontos da interseção ajustada, ou para perturbações gerais; nem fatoração universal de todos os canais.
- **Em aberto:** loops, validade perturbativa, unitariedade, estabilidade gravitacional completa e observáveis integrados.

Não se deve inferir da supressão de um canal de árvore em um ponto paramétrico que a teoria seja fisicamente consistente ou que todas as amplitudes sejam regulares.
