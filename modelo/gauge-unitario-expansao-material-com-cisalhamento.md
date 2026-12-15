# Gauge unitário consistente: expansão material escalar com cisalhamento mantido

**Etapa 35 — escolha de gauge admissível e expansão cinemática/material até segunda ordem.**

## 1. Escolha de gauge

Mantemos os três campos no gauge unitário,
\[
\chi^I=qx^I,
\]
e usamos a difeomorfia temporal residual para escolher fatias espacialmente planas, desde que \(H\ne0\):
\[
h_{ij}=a^2(\delta_{ij}+2E_{ij}),\qquad
E_{ij}=\partial_i\partial_jE.
\]
O cisalhamento escalar \(E\) é mantido. Não se impõe simultaneamente \(E=0\).

No setor escalar,
\[
N=1+\alpha,\qquad N_i=\partial_i\beta.
\]
Esta escolha usa as três difeomorfias espaciais no gauge unitário e a difeomorfia temporal para remover a perturbação de curvatura da fatia. O caso \(H=0\) é degenerado para essa escolha temporal e precisa de outra gauge.

Defina
\[
b=\frac{q^2}{a^2},\qquad
T=E_{ii}=\partial^2E,\qquad
U=E_{ij}E_{ij}.
\]
Os índices espaciais nesta etapa são contraídos com \(\delta_{ij}\).

## 2. Inversa da métrica e matriz \(B^{IJ}\)

Até segunda ordem,
\[
h^{ij}=a^{-2}[
\delta_{ij}-2E_{ij}+4E_{i\ell}E_{\ell j}]+O(3).
\]
Como
\[
B^{IJ}=q^2\left(h^{IJ}-\frac{N^IN^J}{N^2}\right),
\qquad N^I=h^{Ij}N_j,
\]
obtemos
\[
\boxed{
B^{IJ}=b\left[
\delta_{IJ}-2E_{IJ}
+4E_{I\ell}E_{\ell J}
-\frac{1}{a^2}\partial_I\beta\partial_J\beta
\right]+O(3).
}
\]
O termo do shift começa em segunda ordem. O lapse não aparece explicitamente em \(B^{IJ}\) até segunda ordem, pois sua primeira contribuição ao termo \(N^IN^J/N^2\) é cúbica.

## 3. Invariantes até segunda ordem

A expansão fornece
\[
I_1=3b-2bT+4bU-\frac{b}{a^2}(\partial_i\beta)^2+O(3),
\]
\[
I_2=3b^2-4b^2T+12b^2U+O(3)
-\frac{2b^2}{a^2}(\partial_i\beta)^2.
\]
Para
\[
F=-\frac12I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2
+\frac{c_2}{\Lambda_{\rm EFT}^4}I_2,
\]
use
\[
F_0=-\frac32b+
\frac{(9c_1+3c_2)b^2}{\Lambda_{\rm EFT}^4},
\qquad
f=-\frac12+\frac{(6c_1+2c_2)b}{\Lambda_{\rm EFT}^4}.
\]
Então
\[
F=F_0-2bfT+
4bfU-\frac{fb}{a^2}(\partial_i\beta)^2
+\frac{4c_1b^2}{\Lambda_{\rm EFT}^4}T^2
+\frac{4c_2b^2}{\Lambda_{\rm EFT}^4}U+O(3).
\]

## 4. Determinante espacial

Da expansão de \(\sqrt{\det(\delta+2E)}\),
\[
\sqrt h=a^3\left[
1+T+\frac12T^2-U
\right]+O(3).
\]
Logo
\[
N\sqrt h=a^3\left[
1+\alpha+T+\frac12T^2-U+\alpha T
\right]+O(3).
\]

## 5. Ação material quadrática

Multiplicando \(N\sqrt h F\), a parte quadrática material é
\[
\boxed{
\begin{aligned}
S_{m,s}^{(2)}=\int dt\,d^3x\,a^3\bigg\{&
\left(-F_0+4bf+
\frac{4c_2b^2}{\Lambda_{\rm EFT}^4}\right)U\\
&+\left(\frac12F_0-2bf+
\frac{4c_1b^2}{\Lambda_{\rm EFT}^4}\right)T^2\\
&+(F_0-2bf)\alpha T
-\frac{fb}{a^2}(\partial_i\beta)^2
\bigg\}.
\end{aligned}
}
\]
A expansão foi verificada algebricamente multiplicando as séries de \(F\) e \(N\sqrt h\) e coletando os termos quadráticos em \(U\), \(T^2\), \(\alpha T\) e \((\partial\beta)^2\).

No limite canônico \(c_1=c_2=0\), \(F_0=-3b/2\), \(f=-1/2\), os coeficientes tornam-se:
\[
U:\ -\frac b2,\qquad
T^2:\ \frac b4,\qquad
\alpha T:\ -\frac b2,\qquad
(\partial\beta)^2:\ \frac{b}{2a^2}.
\]
Esse controle é compatível com a expansão direta do termo canônico em \(B^{IJ}\).

## 6. O que esta etapa estabelece — e o que não estabelece

**Estabelecido:** uma escolha de gauge sem a sobre-fixação anterior; expansão de \(B^{IJ}\), \(I_1\), \(I_2\), determinante espacial e ação material quadrática nessa gauge.

**Ainda não estabelecido:** a ação gravitacional quadrática na mesma gauge; as equações de restrição corretas; a ação reduzida; os autovalores cinéticos e a estabilidade escalar acoplada.

A contribuição material isolada não pode ser usada para classificar o modo físico. É necessário somá-la à ação ADM gravitacional calculada com o mesmo \(h_{ij}\), \(N\) e \(N_i\).

## 7. Próxima etapa

Expandir \(K^i{}_j\), \(K\) e \({}^{(3)}R\) com
\[
h_{ij}=a^2(\delta_{ij}+2\partial_i\partial_jE),
\]
na mesma gauge. Somar o termo cosmológico e a ação material desta etapa; só então variar \(\alpha\), \(\beta\) e \(E\). O limite \(k=0\) e o caso \(H=0\) permanecem separados.
