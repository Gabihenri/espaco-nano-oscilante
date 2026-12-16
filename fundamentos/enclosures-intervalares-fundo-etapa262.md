# Enclosures intervalares do fundo FLRW — Etapa 262

## Convenções
\[
a(t)=e^{3t/10}\cosh(t)^{-1/5},\quad
H(t)=\frac3{10}-\frac15\tanh(t),\quad
\dot\phi(t)=\sqrt{\frac25}\,\operatorname{sech}(t).
\]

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
