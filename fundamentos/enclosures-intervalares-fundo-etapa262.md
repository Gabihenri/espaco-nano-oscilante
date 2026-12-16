# Enclosures intervalares do fundo FLRW — Etapa 262

## Convenções
\[
a(t)=e^{3t/10}\cosh(t)^{-1/5},\quad
H(t)=\frac3{10}-\frac15\tanh(t),\quad
\dot\phi(t)=\sqrt{\frac25}\,\operatorname{sech}(t),\quad
V(t)=3H(t)^2-\frac15\operatorname{sech}^2(t).
\]
Pela regra da cadeia:
\[
V_\phi=\frac{\dot V}{\dot\phi},\quad
V_{\phi\phi}=\frac85(1-2\tanh^2t)+\frac9{10}\tanh t,
\]
\[
V_{\phi\phi\phi}=
\frac{\operatorname{sech}t}{\sqrt{2/5}}
\left(\frac9{10}-\frac{32}{5}\tanh t\right).
\]
Em particular, \(V_\phi(0)=-\frac9{10}\sqrt{2/5}\) e
\(V_{\phi\phi\phi}(0)=\frac9{10\sqrt{2/5}}\).

Como \(-1<\tanh(t)<1\), segue
\[
H(t)>\frac3{10}-\frac15=\frac1{10}>0.
\]
Da identidade \(a'=Ha\), resulta que \(a\) é estritamente crescente.

## Estratégia intervalar
- Envolver \(\tanh\) pelos valores nos extremos, usando monotonicidade.
- Envolver \(\operatorname{sech}\) pela paridade e monotonicidade em \(|t|\), incluindo o máximo 1 quando a célula contém zero.
- Envolver \(a\) pelos extremos, justificado por \(a'=Ha>0\).
- Propagar as demais funções de fundo por operações intervalares naturais.

A implementação usa `mpmath.iv` com 50 dígitos e pode subdividir \([-3,3]\) em células. As caixas de \(V\) e derivadas podem ser largas por dependência intervalar; subdividir reduz essa sobre-estimativa.

## Escopo e ressalva
O verificador cobre apenas o fundo homogêneo. Não calcula a Hessiana intervalar e não certifica positividade do operador. Antes de qualquer afirmação de certificado matemático final, devem ser auditadas as garantias de arredondamento da biblioteca e a propagação intervalar de toda a expressão matricial.


## Revalidação CI após correção das derivadas

A implementação foi corrigida para usar a derivada terceira temporalmente consistente, com coeficiente \(32/5\) no termo em \(\tanh t\), e os valores não nulos corretos de \(V_\phi(0)\) e \(V_{\phi\phi\phi}(0)\). A execução [49695775333](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49695775333) concluiu com sucesso: seis testes aprovados.

A homologação é restrita aos enclosures do fundo homogêneo em \([-3,3]\) e aos testes implementados. Não é certificação da Hessiana nem de positividade espectral temporal.
