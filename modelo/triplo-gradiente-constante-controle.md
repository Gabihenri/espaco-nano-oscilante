# Controle analítico: triplo de gradientes espaciais constantes

Este documento registra uma configuração exata útil como controle, mas que **não** representa oscilações nanométricas.

## Configuração

Três campos canônicos sem potencial:
\[
S_\chi=-\frac12\sum_{a=1}^3\int d^4x\sqrt{-g}\,
g^{\mu\nu}\partial_\mu\chi^a\partial_\nu\chi^a,
\]
com
\[
\chi^1=qx,\qquad\chi^2=qy,\qquad\chi^3=qz.
\]

Em FLRW plano, \(ds^2=-dt^2+a^2(t)\delta_{ij}dx^idx^j\), temos
\[
\sum_a\partial_i\chi^a\partial_j\chi^a=q^2\delta_{ij},
\qquad
\sum_a g^{ij}\partial_i\chi^a\partial_j\chi^a=\frac{3q^2}{a^2}.
\]

Cada campo satisfaz \(\Box\chi^a=0\), pois não há dependência temporal e o laplaciano espacial de uma função linear é zero.

## Tensor de energia-momento total

\[
T_{00}=\frac{3q^2}{2a^2},
\qquad
T^0{}_0=-\frac{3q^2}{2a^2},
\]
\[
T^i{}_j=-\frac{q^2}{2a^2}\delta^i{}_j.
\]

Portanto,
\[
\rho=\frac{3q^2}{2a^2},\quad
p=-\frac{q^2}{2a^2},\quad
w=-\frac13.
\]

A continuidade é satisfeita:
\[
\dot\rho+3H(\rho+p)=0,
\]
pois \(\rho\propto a^{-2}\) e \(\rho+p=2q^2/a^2\).

## Interpretação e limites

A soma dos três campos tem tensor homogêneo e isotrópico apesar da dependência espacial dos campos individuais. A configuração pode ser usada como fonte de fundo FLRW, com o fator de escala determinado pelas equações de Einstein.

Limites importantes:
- não há comprimento de onda nem frequência oscilatória;
- o gradiente físico decai como \(a^{-1}\);
- a densidade decai como \(a^{-2}\);
- \(w=-1/3\) não produz aceleração por si só;
- a configuração global em espaço infinito exige cuidado com condições de contorno e interpretação dos campos com simetria de deslocamento.

É um controle matemático, não uma proposta de mecanismo para energia escura.
