# Correção — fontes métricas de primeira ordem

**Etapa 17 — auditoria do tensor energia-momento.**

## 1. Motivo da correção

Nas etapas anteriores, a densidade e a pressão perturbadas foram calculadas variando o campo, mas omitindo a variação da métrica na contração \(g^{\mu\nu}\partial_\mu\chi\partial_\nu\chi\). Como os três campos de background têm gradientes espaciais não nulos, essa omissão altera as fontes das equações de Einstein 00 e do traço espacial.

## 2. Cálculo

Para três campos canônicos sem potencial:
\[
T^\mu{}_\nu=\sum_I\partial^\mu\chi^I\partial_\nu\chi^I
-\delta^\mu{}_\nu\frac12\sum_I(\partial\chi^I)^2.
\]
No gauge Newtoniano:
\[
g^{ij}=a^{-2}(1+2\Phi)\delta^{ij}+O(2).
\]
Com \(\bar\chi^I=qx^I\) e \(\delta\chi^1=X(\eta)\cos(kx)\), defina
\[
D=\partial_x\delta\chi^1=-kX\sin(kx).
\]
A variação da quantidade cinética é
\[
\delta\left[\frac12\sum_I(\partial\chi^I)^2\right]
=\frac{qD+3q^2\Phi}{a^2}.
\]

## 3. Fontes corrigidas

\[
\boxed{\delta\rho=\frac{qD+3q^2\Phi}{a^2}}
\]
\[
\boxed{\delta p=-\frac{qD}{3a^2}-\frac{q^2\Phi}{a^2}}
\]
\[
\boxed{\delta T^0{}_x=-\frac{qX'}{a^2}\cos(kx)},\qquad
\boxed{\delta T_{0x}=qX'\cos(kx)}.
\]

As componentes espaciais são:
\[
\delta T^x{}_x=\frac{qD-q^2\Phi}{a^2},\quad
\delta T^y{}_y=\delta T^z{}_z=\frac{-qD-q^2\Phi}{a^2}.
\]
A parte sem traço permanece:
\[
\delta\Pi^i{}_j=\frac{qD}{a^2}
\operatorname{diag}(4/3,-2/3,-2/3).
\]
Portanto, o resultado da tensão anisotrópica e a relação de escorregamento da etapa 15 não recebem essa correção isotrópica. Já as restrições 00 e 0i e a equação espacial de traço precisam usar as fontes completas.

## 4. Consequência metodológica

A equação de Klein–Gordon perturbada da etapa 16 continua contendo o acoplamento métrico:
\[
\delta\chi^{I\prime\prime}+2\mathcal H\delta\chi^{I\prime}
-\nabla^2\delta\chi^I-q\partial_I(\Psi-\Phi)=0.
\]
Mas a redução condicional obtida ao inserir apenas o escorregamento não pode ser promovida a solução do sistema. É necessário testar todas as equações com as fontes corrigidas.

## 5. Estado

- Tensão anisotrópica axial: confirmada inalterada em primeira ordem.
- Densidade e pressão: corrigidas.
- Componente de momento: registrada com índices covariantes e mistos explicitados.
- Solução simultânea dos vínculos: ainda não demonstrada.
- Estabilidade: não avaliada.

Esta correção substitui as expressões incompletas para \(\delta\rho\) e \(\delta p\) usadas no protocolo anterior.
