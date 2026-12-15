# Modelo de referência: campo escalar canônico em FLRW a partir de uma ação

**Data:** 15/12/2026  
**Natureza:** construção de referência variacional para comparar com os ansätze conformes anteriores. Não é uma identificação do mecanismo nano-oscilante.  
**Convenções:** assinatura \((-+++ )\), \(c=1\), \(G_N>0\), sem constante cosmológica separada.

## 1. Ação explícita

Introduzimos um campo escalar real \(\chi\), minimamente acoplado à gravidade:
\[
S[g,\chi]=\int d^4x\sqrt{-g}
\left[
\frac{R}{16\pi G_N}
-\frac12 g^{\mu\nu}\nabla_\mu\chi\nabla_\nu\chi
-V(\chi)
\right].
\]
A variação em relação à métrica fornece
\[
G_{\mu\nu}=8\pi G_N T_{\mu\nu},
\]
com
\[
T_{\mu\nu}=\nabla_\mu\chi\nabla_\nu\chi
-g_{\mu\nu}\left[
\frac12(\nabla\chi)^2+V(\chi)
\right].
\]
A variação em relação a \(\chi\) fornece a equação de Klein–Gordon curva:
\[
\Box_g\chi-V_{,\chi}=0.
\]
A fonte não é escolhida depois da métrica: ela decorre da ação e o campo tem sua própria equação dinâmica.

## 2. Limite homogêneo FLRW

Como referência cosmológica controlada, adotamos
\[
ds^2=-dt^2+a(t)^2\delta_{ij}dx^idx^j,
\qquad \chi=\chi(t),\qquad H=\frac{\dot a}{a}.
\]
O tensor energia-momento assume a forma de fluido perfeito:
\[
\rho_\chi=\frac12\dot\chi^2+V(\chi),\qquad
p_\chi=\frac12\dot\chi^2-V(\chi).
\]
As equações independentes são
\[
H^2=\frac{8\pi G_N}{3}
\left(\frac12\dot\chi^2+V\right),
\]
\[
\dot H=-4\pi G_N\dot\chi^2,
\]
e
\[
\ddot\chi+3H\dot\chi+V_{,\chi}=0.
\]
A equação de aceleração equivalente é
\[
\frac{\ddot a}{a}
=-\frac{4\pi G_N}{3}(\rho_\chi+3p_\chi)
=\frac{8\pi G_N}{3}(V-\dot\chi^2).
\]
A equação de continuidade
\[
\dot\rho_\chi+3H(\rho_\chi+p_\chi)=0
\]
segue da equação de Klein–Gordon; não é uma hipótese adicional independente.

## 3. Condições de energia

Para um campo canônico homogêneo:
\[
\rho_\chi+p_\chi=\dot\chi^2\geq0.
\]
Assim, a NEC é satisfeita. A WEC também é satisfeita se \(\rho_\chi\geq0\), por exemplo para potencial não negativo. A DEC é satisfeita quando \(V\geq0\), pois
\[
\rho_\chi-p_\chi=2V\geq0.
\]
A SEC exige, além de \(\rho+p\geq0\),
\[
\rho_\chi+3p_\chi=2(\dot\chi^2-V)\geq0.
\]
Logo, se \(V>\dot\chi^2\), há aceleração cósmica e a SEC é violada, enquanto a NEC permanece satisfeita. Isso é conceitualmente distinto da violação de NEC encontrada no tensor-fonte formal do perfil conforme periódico anterior.

## 4. O que este modelo de referência demonstra — e o que não demonstra

- **Derivado da ação:** tensor energia-momento, equação de Klein–Gordon e equações FLRW.
- **Demonstrado para campo canônico homogêneo:** \(\rho+p=\dot\chi^2\geq0\), portanto não há violação da NEC.
- **Possível sob condições:** aceleração quando o potencial domina a energia cinética, sem violar a NEC.
- **Não demonstrado:** que o campo \(\chi\) seja a origem física das oscilações postuladas no projeto.
- **Não demonstrado:** que a métrica conforme periódica \(e^{2\phi(t,x)}\eta_{\mu\nu}\) seja solução das equações acopladas desta ação.
- **Não demonstrado:** estabilidade de perturbações, regime nano, limites observacionais ou compatibilidade do mecanismo proposto com dados cosmológicos.

Não se deve identificar automaticamente \(\chi\) com \(\phi\). São objetos conceitualmente distintos neste estágio: \(\phi\) parametriza um ansatz geométrico; \(\chi\) é um grau de liberdade material definido por uma ação.

## 5. Critério para a próxima etapa

O próximo teste deve escolher um potencial explícito e um histórico de fundo \(a(t),\chi(t)\), verificar simultaneamente Friedmann, Raychaudhuri e Klein–Gordon, e então estudar perturbações lineares do campo e da métrica. Só depois deve-se tentar construir um acoplamento microscópico entre o campo e o ansatz espacialmente oscilante.

Este estudo é independente da integração DAG da Etapa 178 e não a valida nem destrava a Etapa 179.
