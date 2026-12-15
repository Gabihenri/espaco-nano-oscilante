# Ação ADM escalar: expansão auditada da curvatura extrínseca

**Etapa 32 — expansão de \(K_{ij}K^{ij}-K^2\), com correção dos termos de shift.**

Convenções: assinatura \((-+++)\), \(N=1+\alpha\), \(N_i=\partial_i\beta\),
\(h_{ij}=a^2e^{2\zeta}\delta_{ij}\), \(H=\dot a/a\),
\(E_{ij}=NK_{ij}\) e \(L=a^{-2}\partial^2\beta\). Então
\[
S_K=\frac{M_{\rm Pl}^2}{2}\int dt\,d^3x\,
\frac{\sqrt h}{N}(E_{ij}E^{ij}-E^2).
\]

## 1. Conexão e traço

\[
\Gamma^k{}_{ij}=
\delta^k_i\partial_j\zeta+\delta^k_j\partial_i\zeta
-\delta_{ij}\partial^k\zeta,\qquad
\delta^{ij}\Gamma^k{}_{ij}=-\partial^k\zeta.
\]
Defina
\[
Q^i{}_j=a^{-2}e^{-2\zeta}
(\partial^i\partial_j\beta-\Gamma^k{}_{ij}\partial_k\beta).
\]
Como \(E^i{}_j=(H+\dot\zeta)\delta^i_j-Q^i{}_j\),
\[
\operatorname{Tr}Q=L-2\zeta L+
a^{-2}\partial_i\zeta\partial_i\beta+O(3).
\]
Logo
\[
\operatorname{Tr}E=3(H+\dot\zeta)-L+2\zeta L
-a^{-2}\partial_i\zeta\partial_i\beta+O(3).
\]

## 2. Contração e medida

\[
E_{ij}E^{ij}-E^2
=-6(H+\dot\zeta)^2+4(H+\dot\zeta)\operatorname{Tr}Q
+\operatorname{Tr}(Q^2)-(\operatorname{Tr}Q)^2.
\]
A integral espacial da parte quadrática pura em \(\beta\) desaparece:
\[
\int d^3x[(\partial_i\partial_j\beta)^2-(\partial^2\beta)^2]=0
\]
para condições periódicas ou contornos apropriados.

O fator de medida é
\[
\frac{\sqrt h}{N}=a^3[1+3\zeta+\tfrac92\zeta^2-\alpha
-3\alpha\zeta+\alpha^2]+O(3).
\]
Na multiplicação, os termos \(H\zeta L\) provenientes do fator \(e^{3\zeta}\)
e da conexão cancelam após integração espacial:
\[
\int d^3x\,a^{-2}\partial_i\zeta\partial_i\beta
=-\int d^3x\,\zeta L.
\]
Esse cancelamento foi omitido na versão intermediária anterior.

## 3. Resultado quadrático corrigido

Descartando divergências espaciais, sem usar equações de fundo nem integrar por partes no tempo:
\[
\boxed{
\begin{aligned}
S_K^{(2)}=\frac{M_{\rm Pl}^2}{2}\int dt\,d^3x\,a^3\bigg[
&-6\dot\zeta^2+4\dot\zeta L
-4H\alpha L+12H\alpha\dot\zeta\\
&-36H\zeta\dot\zeta-27H^2\zeta^2
+18H^2\alpha\zeta-6H^2\alpha^2
\bigg].
\end{aligned}
}
\]
Em particular, o acoplamento lapse–shift é \(-4H\alpha L\), e não
\(-4\alpha L\). O termo \(H\zeta L\) não permanece na ação integrada espacial.

## 4. Limites

Esta expansão é válida para a parametrização declarada, considerada isoladamente. Ela não corrige a escolha de gauge do setor material feita no cálculo anterior: a compatibilidade entre gauge unitário dos três campos e a condição escalar sem cisalhamento deve ser revista antes de interpretar a ação escalar total como sistema físico. Essa questão é auditada na etapa 34.

Não se conclui estabilidade física nesta etapa.
