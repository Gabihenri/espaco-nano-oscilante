# Verificação dos vínculos lineares — protocolo corrigido da etapa 17

## 1. Convenções

Gauge Newtoniano em tempo conforme:
\[
ds^2=a^2[-(1+2\Psi)d\eta^2+(1-2\Phi)\delta_{ij}dx^idx^j].
\]
Background: \(\bar\chi^I=qx^I\), três campos canônicos livres.

## 2. Perturbação axial

\[
\delta\chi^1=X(\eta)\cos(kx),\qquad
D=\partial_x\delta\chi^1=-kX\sin(kx).
\]
\[
\Phi=F(\eta)\sin(kx),\quad
\Psi=P(\eta)\sin(kx).
\]

## 3. Fontes completas em componentes mistos

A variação da métrica contribui para a contração dos gradientes de background. As fontes corretas são:
\[
\delta\rho=\frac{qD+3q^2\Phi}{a^2},
\]
\[
\delta p=-\frac{qD}{3a^2}-\frac{q^2\Phi}{a^2},
\]
\[
\delta T^0{}_x=-\frac{qX'}{a^2}\cos(kx),
\qquad
\delta T_{0x}=qX'\cos(kx).
\]
A tensão anisotrópica mista continua:
\[
\delta\Pi^i{}_j=\frac{qD}{a^2}
\operatorname{diag}(4/3,-2/3,-2/3).
\]
Os termos proporcionais a \(q^2\Phi\) são isotrópicos e cancelam na parte sem traço.

## 4. Equações de Einstein

As equações escalares devem ser escritas em uma única convenção de Fourier e de momento. A restrição 00 e a equação espacial de traço recebem agora as contribuições métricas explícitas em \(\delta\rho\) e \(\delta p\). A restrição 0i deve usar \(\delta T^0{}_x\), não confundir componentes covariantes e mistas.

A equação sem traço mantém a fonte anisotrópica acima. Com a definição
\[
(\bar\rho+\bar p)\pi=-P^i{}_j\delta\Pi^j{}_i,
\quad P^i{}_j=\hat k^i\hat k_j-\delta^i{}_j/3,
\]
segue a relação de escorregamento da etapa 15:
\[
k^2(F-P)=-16\pi GqD.
\]
Ela não substitui as outras equações.

## 5. Critério de aprovação

A solução só será aceita se:
1. as componentes 00, 0i e espaciais forem satisfeitas com as fontes completas;
2. a Klein–Gordon perturbada incluir \(-q\partial_I(\Psi-\Phi)\);
3. a conservação covariante linear e a identidade de Bianchi forem satisfeitas;
4. os vínculos iniciais forem preservados pela evolução.

Até a realização desse teste, não declarar sistema fechado nem estabilidade.
