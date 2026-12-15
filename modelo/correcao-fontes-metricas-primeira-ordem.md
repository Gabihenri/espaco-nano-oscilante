# Correção — fontes métricas de primeira ordem (componentes auditadas)

**Etapa 17 — tensor energia-momento completo no modo axial.**

## 1. Convenções

Três campos canônicos livres, \(\bar\chi^I=qx^I\), e gauge Newtoniano:
\[
ds^2=a^2[-(1+2\Psi)d\eta^2+(1-2\Phi)\delta_{ij}dx^idx^j].
\]
Perturbação axial:
\[
\delta\chi^1=X(\eta)\cos(kx),\quad
D=\partial_x\delta\chi^1=-kX\sin(kx).
\]

## 2. Quantidade cinética

\[
\frac12\sum_I g^{\mu\nu}\partial_\mu\chi^I\partial_\nu\chi^I
=\frac{3q^2}{2a^2}+\frac{qD+3q^2\Phi}{a^2}+O(2).
\]
A parcela \(3q^2\Phi/a^2\) é a contribuição da métrica à contração dos três gradientes de background.

## 3. Componentes mistos e covariantes

As componentes mistas de primeira ordem são:
\[
\delta T^0{}_0=-\frac{qD+3q^2\Phi}{a^2},
\quad
\delta T^0{}_x=-\frac{qX'}{a^2}\cos(kx),
\]
\[
\delta T^x{}_0=+\frac{qX'}{a^2}\cos(kx),
\]
\[
\delta T^x{}_x=\frac{qD-q^2\Phi}{a^2},
\quad
\delta T^y{}_y=\delta T^z{}_z
=\frac{-qD-q^2\Phi}{a^2}.
\]
Assim:
\[
\delta\rho=\frac{qD+3q^2\Phi}{a^2},
\qquad
\delta p=\frac{-qD/3-q^2\Phi}{a^2}.
\]
A componente covariante é
\[
\delta T_{0x}=qX'\cos(kx).
\]
Não se deve trocar \(T^0{}_x\), \(T^x{}_0\) e \(T_{0x}\): os sinais diferem.

## 4. Tensão anisotrópica

A parte espacial sem traço é
\[
\delta\Pi^i{}_j=\frac{qD}{a^2}
\operatorname{diag}(4/3,-2/3,-2/3).
\]
Os termos métricos proporcionais a \(\Phi\) cancelam no traço removido. Portanto, a fonte da equação sem traço não muda com a correção isotrópica.

## 5. Estado da auditoria

As expressões acima são componentes do tensor energia-momento linearizado para o modo axial. As equações de Einstein devem ser reescritas com essas componentes, mantendo índices consistentes. A relação de escorregamento deve ser interpretada com a definição explícita de anisotropia adotada na etapa 15.

A etapa não declara ainda a solução dos vínculos. A verificação da conservação covariante linear e da propagação das restrições é a próxima operação algébrica necessária.
