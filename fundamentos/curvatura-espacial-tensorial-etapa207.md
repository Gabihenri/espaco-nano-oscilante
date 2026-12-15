# Curvatura espacial tridimensional e fonte TT — Etapa 207

**Escopo:** bloco \(-N\,{}^{(3)}R_{ij}\) da equação espacial ADM, no gauge espacialmente plano escalar usado nas etapas 196–206.

## 1. Métrica e ordem perturbativa

Fixamos
\[
h_{ij}=a^2(t)\bigl[\delta_{ij}+\gamma_{ij}^{(2)}+\cdots\bigr],
\quad \partial_i\gamma_{ij}^{(2)}=0,\quad \gamma_{ii}^{(2)}=0,
\]
sem perturbação escalar espacial de primeira ordem. O fator \(a(t)\) é homogêneo em cada fatia espacial. Assim, a conexão espacial de primeira ordem no setor escalar é nula:
\[
{}^{(3)}\Gamma^{k(1)}{}_{ij}=0.
\]

A expansão de Ricci é
\[
{}^{(3)}R_{ij}
={}R_{ij}^{(0)}+{}R_{ij}^{(1)}[\gamma^{(2)}]
+{}R_{ij}^{(2)}[h^{(1)},h^{(1)}]+\cdots.
\]
Como \(h^{(1)}_{\rm escalar}=0\), o termo quadrático escalar \({}^{(3)}R_{ij}^{(2)}[h^{(1)},h^{(1)}]\) desaparece. Não há produtos de conexões escalares de primeira ordem para projetar.

## 2. Ricci linear do tensor TT

Para uma perturbação TT em espaço euclidiano,
\[
\delta R_{ij}
=\frac12\left(
\partial_k\partial_i\gamma_{kj}
+\partial_k\partial_j\gamma_{ki}
-\partial^2\gamma_{ij}
-\partial_i\partial_j\gamma_{kk}
\right)
=-\frac12\partial^2\gamma_{ij}^{(2)}.
\]
O termo \(-N\,{}^{(3)}R_{ij}\) na equação ADM contém, portanto,
\[
-\delta R_{ij}=+\frac12\partial^2\gamma_{ij}^{(2)}.
\]
Ao combinar com a parte cinética de \(E_{ij}\) e normalizar pelo fator \(a^2/2\), recupera-se o operador tensorial linear
\[
\ddot\gamma_{ij}+3H\dot\gamma_{ij}
-a^{-2}\partial^2\gamma_{ij}.
\]
Esse termo pertence ao operador linear do lado esquerdo, não à fonte quadrática escalar.

## 3. Projeção TT do bloco escalar

A contribuição escalar de segunda ordem à curvatura espacial seria construída com \(h^{(1)}_{\rm escalar}\) e suas conexões. No gauge escolhido esses objetos são nulos. O fator \(N=1+\alpha_1+\cdots\) não muda a conclusão nesta ordem: \(\alpha_1\,\delta R_{ij}[\gamma^{(2)}]\) é de terceira ordem, enquanto o Ricci de fundo é zero.

Logo, para \(\mathbf k\ne0\),
\[
\boxed{
\Lambda_{ij}{}^{lm}
\left[-N\,{}^{(3)}R_{lm}\right]_{\rm escalar^2}
=0.
}
\]
A curvatura não foi descartada: sua parte linear tensorial é essencial para o operador de propagação. O resultado nulo refere-se apenas à fonte TT quadrática formada por dois escalares de primeira ordem neste gauge.

## 4. Por que isso não encerra a fonte geométrica

Em um gauge com perturbação espacial escalar \(\zeta\), o Ricci contém termos bilineares em \(\partial\zeta\), \(\partial\partial\zeta\) e produtos de conexões. Eles podem gerar uma projeção TT não nula. Não se pode adicionar esses termos ao cálculo no gauge plano sem transformar de modo consistente \(E_{ij}\), lapse, shift, matéria e a variável tensorial de segunda ordem.

Além disso, a fonte completa inclui os blocos de Lie do shift, produtos de curvatura extrínseca, hessiano do lapse, tensão anisotrópica da matéria e eventuais termos de restrição. O conjunto de etapas 203–207 ainda não prova a equivalência com a ação cúbica da Etapa 200.

## 5. Classificação epistemológica

- **Derivado:** ausência de fonte TT escalar quadrática do bloco de Ricci no gauge espacialmente plano adotado.
- **Verificado algebricamente:** Ricci linear TT e recuperação do termo espacial do operador tensorial.
- **Não demonstrado:** equivalência entre gauges, fonte ADM completa, e igualdade integral com a fonte da ação cúbica.
- **Modo zero:** o projetor TT definido por \(\hat{\mathbf k}\) não se aplica a \(\mathbf k=0\), tratado separadamente.
