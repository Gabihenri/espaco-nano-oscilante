# Gauge unitário com fatias espacialmente planas: parametrização não linear por pullback

**Etapa 36 — extensão não linear explícita do cisalhamento e ação material correspondente.**

## 1. Por que especificar a extensão não linear

A condição linear
\[
h_{ij}=a^2(\delta_{ij}+2\partial_i\partial_jE)
\]
não fixa, por si só, os termos de segunda ordem da parametrização geométrica. Para que o cálculo quadrático seja reprodutível, escolhemos explicitamente uma extensão não linear que mantém as fatias espaciais exatamente planas.

Defina o mapa
\[
y^a(x)=x^a+\partial^aE(x),\qquad
J^a{}_i=\frac{\partial y^a}{\partial x^i}
=\delta^a_i+E^a{}_i,\quad E_{ij}=\partial_i\partial_jE,
\]
e a métrica espacial
\[
\boxed{h_{ij}=a^2\delta_{ab}J^a{}_iJ^b{}_j.}
\]
Para \(J\) invertível e orientação preservada, esta é a métrica euclidiana puxada para as coordenadas \(x^i\). Portanto
\[
{}^{(3)}R=0
\]
exatamente, não apenas na ordem linear. O cisalhamento \(E\) continua presente relativamente ao gauge unitário \(\chi^I=qx^I\).

Mantemos
\[
N=1+\alpha,\qquad N_i=\partial_i\beta,\qquad \chi^I=qx^I.
\]
O mapa não é uma difeomorfia residual permitida depois de fixar \(\chi^I=qx^I\); \(E\) parametriza a geometria física relativa aos campos.

## 2. Determinante e inversa

Como \(h=a^2J^TJ\),
\[
\sqrt h=a^3\det J.
\]
Até segunda ordem:
\[
\boxed{
\sqrt h=a^3\left[1+T+\frac12(T^2-U)\right]+O(E^3),
}
\]
onde \(T=\operatorname{Tr}E=\partial^2E\) e \(U=\operatorname{Tr}(E^2)=E_{ij}E_{ij}\).

A inversa é
\[
h^{ij}=a^{-2}(J^{-1}J^{-T})^{ij}.
\]
Como \(E_{ij}\) é simétrico,
\[
\boxed{
h^{ij}=a^{-2}[\delta^{ij}-2E^{ij}+3(E^2)^{ij}]+O(E^3).
}
\]
O coeficiente \(3\), em vez de \(4\), distingue esta extensão não linear da métrica linear usada na etapa 35.

## 3. Matriz dos invariantes materiais

Em gauge unitário,
\[
B^{IJ}=q^2\left(h^{IJ}-\frac{N^IN^J}{N^2}\right),
\qquad N^I=h^{ij}N_j.
\]
Como \(N_i\) é de primeira ordem, o termo \(N^IN^J/N^2\) contribui a partir da segunda ordem. Defina \(s=a^{-2}(\partial_i\beta)^2\). Então
\[
\boxed{
B^{IJ}=b[\delta^{IJ}-2E^{IJ}
+3(E^2)^{IJ}
-a^{-2}\partial^I\beta\partial^J\beta]+O(3),
}
\]
com \(b=q^2/a^2\).

Seguem
\[
I_1=3b-2bT+3bU-bs+O(3),
\]
\[
I_2=3b^2-4b^2T+10b^2U-2b^2s+O(3).
\]

## 4. Expansão da EFT

Para
\[
F=-\frac12I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2
+\frac{c_2}{\Lambda_{\rm EFT}^4}I_2,
\]
defina
\[
F_0=-\frac32b+\frac{(9c_1+3c_2)b^2}{\Lambda_{\rm EFT}^4},
\qquad
f=-\frac12+\frac{(6c_1+2c_2)b}{\Lambda_{\rm EFT}^4}.
\]
A expansão é
\[
F=F_0-2bfT+
\left(3bf+\frac{4c_2b^2}{\Lambda_{\rm EFT}^4}\right)U
-\frac{fb}{a^2}(\partial_i\beta)^2
+\frac{4c_1b^2}{\Lambda_{\rm EFT}^4}T^2+O(3).
\]

## 5. Ação material quadrática

Multiplicando por \(N\sqrt h\), obtemos
\[
\boxed{
\begin{aligned}
S_{m,s}^{(2)}=\int dt\,d^3x\,a^3\bigg\{&
\left[-F_0+3bf+\frac{4c_2b^2}{\Lambda_{\rm EFT}^4}\right]U\\
&+\left[\frac12F_0-2bf+
\frac{4c_1b^2}{\Lambda_{\rm EFT}^4}\right]T^2\\
&+(F_0-2bf)\alpha T
-\frac{fb}{a^2}(\partial_i\beta)^2
\bigg\}.
\end{aligned}
}
\]
A diferença em relação à extensão linear da etapa 35 está no coeficiente de \(U\). Ela decorre da escolha explícita dos termos de segunda ordem da métrica, não de uma mudança na função \(F\).

Controle canônico \(c_1=c_2=0\):
\[
F_0=-\frac32b,\quad f=-\frac12,
\]
\[
A_U=0,\quad A_{T^2}=\frac b4,\quad
A_{\alpha T}=-\frac b2,\quad
A_{\partial\beta}=\frac{b}{2a^2}.
\]
A anulação de \(A_U\) é coerente com o fato de que, para o termo canônico, a densidade espacial depende apenas do determinante \(J\); o termo quadrático em \(U\) cancela entre \(F\) e \(\det J\).

## 6. Consequência geométrica e limites

A parametrização por pullback fixa \({}^{(3)}R=0\) exatamente. Portanto a contribuição ADM intrínseca espacial é nula nesta escolha, em vez de produzir o termo de gradiente de \(\zeta\) encontrado na parametrização anterior.

Isso não elimina a dinâmica gravitacional: \(K^i{}_j\) contém \(\dot E\), o shift e a expansão \(H\). A ação cinética ADM e o termo cosmológico ainda precisam ser expandidos e somados à expressão material acima.

**Estabelecido:** extensão não linear declarada; determinante, inversa, invariantes e ação material quadrática nessa extensão.

**Não estabelecido:** ação ADM completa, restrições lapse/shift, ação reduzida, estabilidade escalar cosmológica.

A etapa 35 permanece como cálculo válido para sua própria métrica linear parametrizada, mas não deve ser combinada com esta extensão por pullback: os termos de segunda ordem das duas métricas são diferentes.

## 7. Próxima etapa

Calcular \(K^i{}_j\) e \(K\) diretamente a partir de
\[
h_{ij}=a^2J^a{}_iJ^a{}_j
\]
e \(N_i=\partial_i\beta\), expandir \(N\sqrt h(K_{ij}K^{ij}-K^2)\) até segunda ordem, e somar o termo cosmológico. Só então variar as variáveis auxiliares.
