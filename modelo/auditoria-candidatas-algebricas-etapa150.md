# Etapa 150 — auditoria algébrica das candidatas para c₄ e c₆

## Objetivo

Submeter as duas relações encontradas por PSLQ na Etapa 149 a uma auditoria numérica independente e registrar suas formas algébricas simplificadas e polinômios mínimos candidatos.

## Recálculo

O verificador importa o avaliador matricial da Etapa 149 e recalcula a série por diferenciação angular e Taylor de alta precisão. Não reutiliza os decimais registrados no relatório anterior.

As candidatas simplificadas são:

\[
\boxed{\operatorname{Im}(c_4)=
\frac{465893376}{66125}
-\frac{163447808}{39675}\sqrt3}
\]

e

\[
\boxed{\operatorname{Im}(c_6)=
-\frac{144720740352}{1653125}
+\frac{2018843648}{39675}\sqrt3}.
\]

A simplificação é uma identidade algébrica das expressões candidatas, não uma demonstração de que elas são os coeficientes da função original.

Os polinômios mínimos sobre \(\mathbb Q\) dessas candidatas são:

\[
24796875X^2-349420032000X-31587400941568=0
\]
para a candidata de \(\operatorname{Im}(c_4)\), e

\[
15498046875X^2+2713513881600000X
-1608692077268303872=0
\]
para a candidata de \(\operatorname{Im}(c_6)\).

## Critério de auditoria

O script exige que a diferença absoluta entre o coeficiente recalculado e a candidata seja menor que \(10^{-90}\), com 110 dígitos de trabalho. Essa tolerância é um teste numérico forte, mas não prova igualdade exata: erros de arredondamento, coincidências de aproximação e a hipótese prévia do corpo algébrico ainda impedem essa conclusão.

## Classificação

- **Exato:** simplificação das expressões candidatas e cálculo de seus polinômios mínimos.
- **Verificado numericamente:** compatibilidade das candidatas com os coeficientes do avaliador matricial até a tolerância estabelecida.
- **Não demonstrado:** que \(c_4\) e \(c_6\) sejam exatamente as candidatas.
- **Em aberto:** derivação por jatos formais em \(u=z^2\), com coeficientes no corpo algébrico apropriado, ou uma identidade simbólica equivalente.

## Próximo passo

Implementar jatos formais para os escalares cinemáticos e para as operações vetoriais/matriciais, propagando também a derivada angular. O objetivo será derivar os coeficientes sem depender de reconhecimento PSLQ.
