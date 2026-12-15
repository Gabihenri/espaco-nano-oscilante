# Etapa 88 — fatorização do polo longitudinal

## Objetivo e convenções

A etapa 87 localizou a singularidade de \(LL\to TL_t\) no propagador longitudinal do canal \(t\). Aqui calculamos separadamente os dois vértices cúbicos ligados a esse propagador, usando diretamente \(\texttt{vertex3}\) do gerador da etapa 54.

Mantemos o benchmark:
\[
c_T^2=43/45,\quad c_L^2=13/15,\quad
c_1=1/2,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
Definimos \(s=\sqrt{1-c^2}\), \(n=(c,s,0)\), \(t=(-s,c,0)\), e usamos a polarização longitudinal interna unitária \(e_Q=Q/|Q|\).

## Fatorização dos vértices

Sejam \(V_L\) e \(V_R\) os vértices cúbicos nos dois lados da linha interna longitudinal do canal \(t\). O cálculo exato fornece:
\[
\boxed{
\lim_{c\to1^-}\frac{V_L}{s}
=\frac{4i\sqrt{10}}{135}
(1677-41\sqrt{1677})
}
\]
e
\[
\boxed{
\lim_{c\to1^-}V_R
=\frac{4i\sqrt{10}}{225}
(819-20\sqrt{1677})
}.
\]
Em particular, \(V_L\to0\) linearmente em \(s\), enquanto \(V_R\) tende a uma constante não nula. Numericamente, os coeficientes são aproximadamente
\[
V_L/s\to -0.1872826211i,\qquad
V_R\to -0.00133851077i.
\]

O denominador longitudinal obedece a
\[
D_{L,t}=\Omega_t^2-c_L^2|Q_t|^2,
\qquad
\boxed{
\lim_{c\to1^-}\frac{D_{L,t}}{1-c}
=\frac{169}{5}-\frac{13\sqrt{1677}}{15}
}
\]
que é não nulo (aproximadamente \(-1.6910317310\)). Como \(s^2=(1-c)(1+c)\), o denominador é de ordem \(s^2\).

## Reconstrução do coeficiente singular

A contribuição longitudinal do canal é
\[
\mathcal M_{t,L}=-\frac{V_LV_R}{D_{L,t}}.
\]
Logo,
\[
\lim_{c\to1^-}s\,\mathcal M_{t,L}
=-\frac{2}{d}
\left(\lim_{c\to1^-}\frac{V_L}{s}\right)
\left(\lim_{c\to1^-}V_R\right),
\quad
d=\frac{169}{5}-\frac{13\sqrt{1677}}{15}.
\]
A expressão reduz-se exatamente a
\[
\boxed{
\frac{56416}{135}-\frac{53728\sqrt{1677}}{5265}
}
\]
coincidindo com o limite obtido da amplitude completa na etapa 87. Assim, o coeficiente divergente foi fatorizado em dois vértices de três pontos e no denominador do modo interno.

## O que a fatorização esclarece — e o que não esclarece

**Demonstrado no benchmark:** um vértice se anula como \(s\), o outro tem limite finito não nulo, e o denominador se anula como \(s^2\). A contribuição resultante cresce como \(1/s\).

Isso não é o comportamento de um polo simples com resíduo não nulo constante no parâmetro angular \(1-c\): o numerador também se anula, mas apenas como \(s\sim\sqrt{1-c}\). A amplitude residual é proporcional a \((1-c)^{-1/2}\). Portanto, chamar o fenômeno simplesmente de “polo simples com resíduo não nulo” seria incorreto.

A interpretação segura é: há uma linha interna longitudinal on-shell no limite colinear, acompanhada de uma anulação parcial de um dos vértices. A singularidade da amplitude de árvore é mais fraca que \((1-c)^{-1}\), mas ainda não é finita. A origem exata da não analiticidade e sua interpretação em observáveis requerem análise adicional da cinemática, de estados/pacotes de onda e de correções além da árvore.

**Não concluído:** largura física, autoenergia, regularização, unitariedade ou divergência de uma seção de choque integrada. Nenhuma dessas conclusões decorre apenas desta fatorização.

## Próxima etapa

Investigar a estrutura cinemática do limite: expressar \(D_{L,t}\), os dois vértices e a amplitude em função de uma variável invariante de virtualidade do modo interno, verificando se a raiz \(s\) é inteiramente induzida pela trajetória cinemática escolhida. Em paralelo, comparar polarizações cartesianas fixas com a polarização transversal móvel \(t\), sem trocar a definição do estado externo no meio do cálculo.

## Classificação

- **Demonstrado algebricamente:** fatorização exata do coeficiente assintótico em vértices cúbicos e denominador longitudinal.
- **Interpretação sustentada:** troca longitudinal on-shell com anulação parcial de um vértice.
- **Em aberto:** natureza observável da singularidade, regularização dinâmica e validade da expansão perturbativa perto da configuração colinear.
