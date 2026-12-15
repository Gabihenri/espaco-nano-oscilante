# Conservação covariante linear — modo axial

**Etapa 18 — teste independente da equação de Klein–Gordon.**

## 1. Identidade exata

Para campos escalares canônicos sem potencial:
\[
T^\mu{}_\nu=\sum_I\left(\nabla^\mu\chi^I\nabla_\nu\chi^I
-\frac12\delta^\mu{}_\nu(\nabla\chi^I)^2\right).
\]
A identidade geométrica é
\[
\boxed{\nabla_\mu T^\mu{}_\nu
=\sum_I(\Box\chi^I)\nabla_\nu\chi^I.}
\]
Ela vale para qualquer métrica; portanto, a conservação não é uma equação independente das equações de campo. É uma consequência delas e da identidade de Bianchi.

## 2. Klein–Gordon linearizada

Para o background \(\bar\chi^I=qx^I\) e a métrica Newtoniana:
\[
ds^2=a^2[-(1+2\Psi)d\eta^2+(1-2\Phi)\delta_{ij}dx^idx^j],
\]
a equação perturbada é
\[
\mathcal K_I\equiv
\delta\chi^{I\prime\prime}+2\mathcal H\delta\chi^{I\prime}
-\nabla^2\delta\chi^I-q\partial_I(\Psi-\Phi)=0.
\]
A variação do operador de d'Alembertiano satisfaz
\[
\delta(\Box\chi^I)=-a^{-2}\mathcal K_I.
\]

## 3. Divergência do tensor em primeira ordem

Como \(\Box\bar\chi^I=0\) e \(\partial_0\bar\chi^I=0\), a identidade exata implica:
\[
\boxed{\delta(\nabla_\mu T^\mu{}_0)=0}
\]
na primeira ordem para esse background estático no tempo conforme.

Para os componentes espaciais:
\[
\boxed{
\delta(\nabla_\mu T^\mu{}_i)
=-\frac{q}{a^2}\mathcal K_i.
}
\]
Logo, para o modo axial \(\delta\chi^1=X(\eta)\cos(kx)\), com
\(\Phi=F(\eta)\sin(kx)\) e
\(\Psi=P(\eta)\sin(kx)\):
\[
\mathcal K_1=
[X''+2\mathcal H X'+k^2X-qk(P-F)]\cos(kx).
\]
Assim:
\[
\delta(\nabla_\mu T^\mu{}_x)
=-\frac{q}{a^2}
[X''+2\mathcal H X'+k^2X-qk(P-F)]\cos(kx).
\]
A conservação espacial é satisfeita exatamente quando a Klein–Gordon axial é satisfeita (ou quando \(q=0\), caso degenerado sem gradiente de fundo).

## 4. O que o teste confirma — e o que não confirma

- Confirma que o termo de acoplamento métrico \(-q\partial_I(\Psi-\Phi)\) é necessário para a conservação.
- Confirma a consistência entre a equação de Klein–Gordon perturbada e a divergência covariante do tensor energia-momento.
- Não prova que as equações de Einstein 00, 0i e espaciais foram simultaneamente resolvidas.
- Não prova estabilidade nem a existência de um background oscilatório autoconsistente.

## 5. Próximo teste

A auditoria direta das componentes de Einstein deve agora usar as fontes completas publicadas na etapa 17. Em particular, é necessário verificar a propagação das restrições: se as equações de evolução e a Klein–Gordon forem satisfeitas, as identidades de Bianchi restringem a evolução dos vínculos, mas os dados iniciais ainda precisam satisfazer as restrições Hamiltoniana e de momento.
