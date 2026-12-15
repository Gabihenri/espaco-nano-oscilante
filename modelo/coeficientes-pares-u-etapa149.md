# Etapa 149 — coeficientes pares em u=z²: reconhecimento experimental

## Método

A Etapa 148 demonstrou que (F(z)=\partial_\theta V(0,z)) é par na extensão analítica assinada. Portanto, pode-se escrever
\[
F(z)=\sum_{n\geq0}c_{2n}z^{2n}
=\sum_{n\geq0}c_{2n}u^n,\qquad u=z^2.
\]
Foi reavaliada a função matricial completa a 100 dígitos e calculada a série em (z) até ordem 12. A avaliação usa
\[
y(z)=\frac{4z\sqrt{1+3z^2}}{1+7z^2},
\]
não a raiz não assinada (sqrt{1-x^2}=|y|).

## Coeficientes numéricos

Os coeficientes são puramente imaginários, dentro da precisão observada:
\[
c_2=i\,13.341307688620180051472688580714924611355137786688\ldots,
\]
\[
c_4=-i\,89.826899603347262710364016553352426076198616413116\ldots,
\]
\[
c_6=i\,590.850722764921147556813111782462071864084838213352\ldots,
\]
\[
c_8=-i\,4077.033573128976747253034541788296843593784579769\ldots,
\]
\[
c_{10}=i\,28433.37362649321411111705562333219129558513038748\ldots,
\]
\[
c_{12}=-i\,198822.4779343869880992489877884808718483825044182\ldots.
\]

Os coeficientes ímpares até (c_{11}) são anulados pela simetria exata da Etapa 148; o script os verifica numericamente como controle da implementação.

## Busca experimental em Q(√3)

Aplicou-se PSLQ aos vetores ((\operatorname{Im}c_{2n},1,\sqrt3)), com tolerância (10^{-80}) e limite de coeficientes (10^{12}). Para os dois primeiros coeficientes pares não triviais, o algoritmo encontrou:

\[
198375\,\operatorname{Im}(c_4)-1397680128
+817239040\sqrt3\simeq0,
\]
\[
-4959375\,\operatorname{Im}(c_6)-434162221056
+252355456000\sqrt3\simeq0.
\]

Isso sugere as candidatas
\[
\operatorname{Im}(c_4)=
\frac{1397680128-817239040\sqrt3}{198375},
\]
\[
\operatorname{Im}(c_6)=
\frac{-434162221056+252355456000\sqrt3}{4959375}.
\]

O PSLQ não prova essas identidades. Uma aproximação numérica pode admitir relações inteiras espúrias, especialmente quando a busca é limitada a uma base escolhida. Para (c_8,c_{10},c_{12}), não foi encontrada relação em (\mathbb Q(\sqrt3)) com o limite especificado. Isso tampouco prova que tais coeficientes estejam fora desse corpo.

## Classificação

- **Demonstrado na Etapa 148:** a série é par, sob as hipóteses analíticas explicitadas.
- **Verificado numericamente nesta etapa:** (c_2,c_4,c_6,c_8,c_{10},c_{12}) a 100 dígitos.
- **Conjectura experimental:** as duas expressões PSLQ candidatas para (c_4,c_6).
- **Em aberto:** deduzir os coeficientes pares por recorrência algébrica exata; provar ou refutar as candidatas; identificar o corpo algébrico dos coeficientes seguintes.

## Próximo passo

Implementar jatos truncados em (u) com coeficientes no corpo (\mathbb Q(\sqrt3)), propagando produto, inverso e raiz por recorrências. A meta é obter (c_4,c_6) sem expandir globalmente a expressão matricial, e comparar os resultados exatos com as candidatas PSLQ.
