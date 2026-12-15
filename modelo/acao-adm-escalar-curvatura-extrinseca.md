# Ação ADM escalar: expansão auditada da curvatura extrínseca

**Etapa 32 — auditoria e correção da expansão de \(K_{ij}K^{ij}-K^2\).**

## 1. Convenções

Assinatura \((-+++)\), \(N=1+\alpha\), \(N_i=\partial_i\beta\),
\(h_{ij}=a^2e^{2\zeta}\delta_{ij}\), \(H=\dot a/a\),
\(E_{ij}=NK_{ij}\) e \(L=a^{-2}\partial^2\beta\). A ação é
\[
S_K=\frac{M_{\rm Pl}^2}{2}\int dt\,d^3x\,
\frac{\sqrt h}{N}(E_{ij}E^{ij}-E^2).
\]

## 2. Conexão e traço

A conexão é
\[
\Gamma^k{}_{ij}=
\delta^k_i\partial_j\zeta+
\delta^k_j\partial_i\zeta-
\delta_{ij}\partial^k\zeta,
\qquad
\delta^{ij}\Gamma^k{}_{ij}=-\partial^k\zeta.
\]
Definindo
\[
Q^i{}_j=a^{-2}e^{-2\zeta}
\left(\partial^i\partial_j\beta-\Gamma^k{}_{ij}\partial_k\beta\right),
\]
temos \(E^i{}_j=(H+\dot\zeta)\delta^i_j-Q^i{}_j\). O traço correto, até segunda ordem, é
\[
\boxed{
\operatorname{Tr}E
=3(H+\dot\zeta)-L+2\zeta L
-a^{-2}\partial_i\zeta\partial_i\beta+O(3).
}
\]
A auditoria identifica um erro na versão inicial: o coeficiente do termo
\(a^{-2}\partial_i\zeta\partial_i\beta\) no traço não era \(+3\), mas \(-1\).
Esse erro também alterava o coeficiente misto \(\zeta\)-shift na ação.

## 3. Contração

A identidade
\[
E_{ij}E^{ij}-E^2
=\operatorname{Tr}(E^2)-(\operatorname{Tr}E)^2
\]
dá
\[
-6(H+\dot\zeta)^2
+4(H+\dot\zeta)\operatorname{Tr}Q
+\operatorname{Tr}(Q^2)-(\operatorname{Tr}Q)^2.
\]
Na ordem quadrática, a última diferença contém
\[
a^{-4}\left[(\partial_i\partial_j\beta)^2-(\partial^2\beta)^2\right],
\]
cuja integral espacial se anula sob condições periódicas ou condições de contorno apropriadas.

A parte relevante do traço de \(Q\) é
\[
\operatorname{Tr}Q
=L-2\zeta L+a^{-2}\partial_i\zeta\partial_i\beta+O(3).
\]
O fator de medida é
\[
\frac{\sqrt h}{N}
=a^3\left[1+3\zeta+\frac92\zeta^2-\alpha
-3\alpha\zeta+\alpha^2\right]+O(3).
\]
Multiplicando as expansões, os termos quadráticos com shift, antes da integração espacial por partes, são proporcionais a
\[
4\dot\zeta L+4H\zeta L
-4Ha^{-2}\partial_i\zeta\partial_i\beta
-4H\alpha L.
\]
Como
\[
\int d^3x\,a^{-2}\partial_i\zeta\partial_i\beta
=-\int d^3x\,\zeta L,
\]
a soma dos dois termos com \(H\zeta L\) equivale a \(8H\zeta L\).

## 4. Resultado quadrático corrigido

Descartando divergências espaciais, mas sem usar equações de fundo nem integrar por partes no tempo:
\[
\boxed{
\begin{aligned}
S_K^{(2)}=\frac{M_{\rm Pl}^2}{2}\int dt\,d^3x\,a^3\bigg[
&-6\dot\zeta^2+4\dot\zeta L+8H\zeta L
-4\alpha L+12H\alpha\dot\zeta\\
&-36H\zeta\dot\zeta-27H^2\zeta^2
+18H^2\alpha\zeta-6H^2\alpha^2
\bigg].
\end{aligned}
}
\]
A correção em relação à primeira publicação é
\[
16H\zeta L\quad\longrightarrow\quad 8H\zeta L.
\]
Os demais coeficientes dessa expressão permanecem inalterados.

## 5. Controles e limites

- No fundo, \(E_{ij}E^{ij}-E^2=-6H^2\).
- A identidade integral das Hessianas elimina o termo quadrático puro em \(\beta\).
- O shift continua auxiliar; o termo \(-6\dot\zeta^2\) não é o coeficiente cinético físico após as restrições.
- Esta é apenas a contribuição extrínseca. Ainda faltam somar curvatura espacial, termo cosmológico e matéria EFT, aplicar as equações de fundo e resolver lapse e shift.

**Registro de auditoria:** a versão anterior não deve ser usada para cálculos subsequentes. Esta versão substitui a expressão anterior e explicita a origem do erro de traço.
