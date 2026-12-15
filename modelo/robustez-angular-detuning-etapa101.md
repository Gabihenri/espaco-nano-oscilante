# Etapa 101 — robustez angular do cancelamento

## 1. Família de perturbações controladas

Mantemos
\[
c_L=\frac1{\sqrt3},\qquad c_2=-c_1,
\]
e variamos apenas o parâmetro adimensional
\[
g=\frac{c_1q^2}{\ell Z},\qquad \ell=\Lambda_{\rm EFT}^4.
\]
Esta é uma perturbação controlada do ajuste fino da etapa 99; não é uma perturbação genérica de todos os parâmetros.

Defina
\[
A(b)=(3b^2-1)^2,\quad
B(b)=36\sqrt3b^2+96b-12\sqrt3,
\]
\[
D_0(b)=(3b-\sqrt3)^2(3b+\sqrt3)^3.
\]
O valor de cancelamento é
\[
g_*(b)=\frac{\sqrt3 A(b)}{B(b)}.
\]

## 2. Coeficiente linear fora do ajuste fino

A fórmula da etapa 99, reescrita em (g), dá
\[
\boxed{
\mathcal M_t(s;g)=
\frac1{q^2Z}
\left[
C_1^{\rm red}(b,g)s+C_3(b)s^3+
O((g-g_*)s^3)+O(s^5)
\right],
}
\]
com
\[
\boxed{
C_1^{\rm red}(b,g)=
\frac{96gB(b)}{D_0(b)}[g_*(b)-g].
}
\]
No ajuste (g=g_*), (C_1^{\rm red}=0), recuperando a etapa 100. O coeficiente (C_3(b)>0) é a expressão da etapa 100.

A dependência linear em (g-g_*) é exata para o coeficiente de (s), dentro desta família de parâmetros.

## 3. Escala angular de crossover

Igualando os módulos dos termos linear e cúbico:
\[
|C_1^{\rm red}|s_\times=C_3s_\times^3,
\]
obtemos
\[
\boxed{
s_\times^2=
\frac{96gB(b)|g-g_*(b)|}{D_0(b)C_3(b)}.
}
\]
Para detuning pequeno, (s_\times\ll1) e
\[
\theta_\times\simeq s_\times
\propto\sqrt{|g-g_*|}.
\]
Há dois regimes:
- (s\ll s_\times): o termo linear domina;
- (s_\times\ll s\ll1): o termo cúbico domina, desde que os termos de ordem superior permaneçam controlados.

Portanto a supressão cúbica é robusta em uma janela angular finita sob pequenos detunings, mas não é uniforme até o limite frontal: para qualquer (g\ne g_*), o termo linear volta a dominar suficientemente perto de (s=0).

## 4. Positividade e domínio

Para (b>1/\sqrt3), (B(b)>0), (D_0(b)>0) e (C_3(b)>0). A escala (s_\times^2) é não negativa. A condição (s_\times\ll1) exige detuning suficientemente pequeno; a fórmula não garante que a janela seja ampla para qualquer parâmetro.

## 5. Limitações e classificação

- **Demonstrado algebricamente:** expressão exata do coeficiente linear nesta família uniparamétrica.
- **Demonstrado:** lei de crossover (s_\times\propto|g-g_*|^{1/2}).
- **Demonstrado:** o termo linear domina arbitrariamente perto do frontal para qualquer detuning não nulo.
- **Não demonstrado:** robustez sob perturbações independentes de (c_L,c_T,c_1,c_2,q,\ell,Z), nem estabilidade gravitacional, validade perturbativa ou unitariedade.
- **Próximo passo:** expandir em detunings multidimensionais e verificar quais direções no espaço de parâmetros preservam a supressão.
