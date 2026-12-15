# Ação ADM escalar: expansão da curvatura extrínseca

**Etapa 32 — expansão de \(K_{ij}K^{ij}-K^2\) até segunda ordem.**

## 1. Convenções mantidas

Usamos assinatura \((-+++)\), a ação de Einstein–Hilbert com constante cosmológica e
\[
K_{ij}=\frac{1}{2N}(\dot h_{ij}-D_iN_j-D_jN_i),\qquad
K=h^{ij}K_{ij}.
\]
A parametrização escalar é
\[
N=1+\alpha,\qquad N_i=\partial_i\beta,\qquad
h_{ij}=a^2e^{2\zeta}\delta_{ij}.
\]
Definimos \(H=\dot a/a\), \(E_{ij}=NK_{ij}\) e
\[
L\equiv a^{-2}\partial^2\beta.
\]
O termo extrínseco da ação é
\[
S_K=\frac{M_{\rm Pl}^2}{2}\int dt\,d^3x\,
\frac{\sqrt h}{N}(E_{ij}E^{ij}-E^2).
\]

## 2. Conexão e tensor \(E_{ij}\)

A conexão da métrica espacial conforme é
\[
\Gamma^k{}_{ij}=
\delta^k_i\partial_j\zeta+
\delta^k_j\partial_i\zeta-
\delta_{ij}\partial^k\zeta.
\]
Como \(N_i=\partial_i\beta\),
\[
D_iN_j+D_jN_i
=2\partial_i\partial_j\beta
-2\Gamma^k{}_{ij}\partial_k\beta.
\]
Assim,
\[
E_{ij}=a^2e^{2\zeta}(H+\dot\zeta)\delta_{ij}
-\partial_i\partial_j\beta
+\Gamma^k{}_{ij}\partial_k\beta.
\]

É útil elevar um índice:
\[
E^i{}_j=(H+\dot\zeta)\delta^i_j
-a^{-2}e^{-2\zeta}\partial^i\partial_j\beta
+a^{-2}e^{-2\zeta}\Gamma^k{}_{ij}\partial_k\beta.
\]
Até segunda ordem, a parte de shift de primeira ordem é
\(-a^{-2}\partial^i\partial_j\beta\). A parte de segunda ordem contém tanto
\(2\zeta a^{-2}\partial^i\partial_j\beta\) quanto a conexão.

Em particular,
\[
\operatorname{Tr}E
=3(H+\dot\zeta)-L
+2\zeta L+3a^{-2}\partial_i\zeta\partial_i\beta
+O(3).
\]
O termo proporcional a \(\partial\zeta\partial\beta\) vem da conexão; omiti-lo altera o resultado quadrático.

## 3. Contração extrínseca

Usamos a identidade matricial
\[
E_{ij}E^{ij}-E^2
=\operatorname{Tr}(E^2)-(\operatorname{Tr}E)^2.
\]
Escrevendo \(E^i{}_j=(H+\dot\zeta)\delta^i_j+B^i{}_j\), resulta
\[
\operatorname{Tr}(E^2)-(\operatorname{Tr}E)^2
=-6(H+\dot\zeta)^2
-4(H+\dot\zeta)\operatorname{Tr}B
+\operatorname{Tr}(B^2)-(\operatorname{Tr}B)^2.
\]
Na ordem quadrática, a última diferença contém
\[
a^{-4}\left[
(\partial_i\partial_j\beta)^2-(\partial^2\beta)^2
\right].
\]
Sua integral espacial é nula sob condições periódicas ou condições de contorno que eliminem os termos de superfície:
\[
\int d^3x\,(\partial_i\partial_j\beta)^2
=\int d^3x\,(\partial^2\beta)^2.
\]

O termo de conexão na parte linear em \(H\) produz, antes da integração por partes,
\[
-8H\zeta L-12Ha^{-2}\partial_i\zeta\partial_i\beta.
\]
Como
\[
\int d^3x\,a^{-2}\partial_i\zeta\partial_i\beta
=-\int d^3x\,\zeta L,
\]
a soma equivale a \(+4H\zeta L\) na densidade integrada espacial.

## 4. Multiplicação pelo volume ADM

O fator de medida é
\[
\frac{\sqrt h}{N}
=a^3\frac{e^{3\zeta}}{1+\alpha}
=a^3\left[
1+3\zeta+\frac92\zeta^2-\alpha-3\alpha\zeta+\alpha^2
\right]+O(3).
\]

Combinando-o com a contração extrínseca e descartando divergências espaciais, a parte quadrática fica
\[
\boxed{
\begin{aligned}
S_K^{(2)}=\frac{M_{\rm Pl}^2}{2}\int dt\,d^3x\,a^3\bigg[
&-6\dot\zeta^2
+4\dot\zeta L
+16H\zeta L
-4\alpha L
+12H\alpha\dot\zeta\\
&-36H\zeta\dot\zeta
-27H^2\zeta^2
+18H^2\alpha\zeta
-6H^2\alpha^2
\bigg].
\end{aligned}
}
\]
Aqui \(L=a^{-2}\partial^2\beta\). A expressão foi mantida antes de usar equações de fundo; não se aplicaram as equações de Friedmann nem as equações variacionais de lapse e shift.

## 5. Controles e interpretação

- Para \(\alpha=\beta=\zeta=0\), recupera-se a densidade de fundo \(E_{ij}E^{ij}-E^2=-6H^2\).
- O termo \(-6\dot\zeta^2\) é o termo de velocidade da variável de curvatura antes de resolver as restrições; não é ainda o sinal cinético do modo físico reduzido.
- O shift aparece sem derivada temporal própria e continua sendo variável auxiliar.
- O termo \(-6H^2\alpha^2\) pertence ao setor extrínseco; a combinação final do coeficiente de \(\alpha^2\) depende da ação total e das relações de fundo.
- A expressão depende da convenção \(N_i=+\partial_i\beta\). Uma definição \(N_i=-\partial_i\beta\) troca os sinais dos termos lineares em \(\beta\).

## 6. Limites desta etapa

Este arquivo fornece a expansão do setor extrínseco, com integração espacial explícita dos termos de Hessiana e da contribuição da conexão. Ainda não foram somados:
1. o termo de curvatura espacial da etapa 31;
2. o termo cosmológico;
3. o setor material EFT da etapa 30.

Portanto, não foram derivadas as restrições completas, a ação reduzida para \(\zeta\), nem condições de estabilidade escalar gravitacional. A próxima etapa deve somar os três setores e verificar cuidadosamente os termos lineares usando as equações de fundo, antes de eliminar \(\alpha\) e \(\beta\).
