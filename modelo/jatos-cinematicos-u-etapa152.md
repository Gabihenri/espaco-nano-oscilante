# Etapa 152 — jatos cinemáticos exatos em u=z²

## Resultado

A geometria escalar foi reescrita em \(u=z^2\), preservando a extensão analítica assinada:
\[
t=-1-u,\qquad
x(u)=\frac{1-u}{1+7u},\qquad
y(z)=z\,\bar y(u),\quad
\bar y(u)=\frac{4\sqrt{1+3u}}{1+7u}.
\]

O radicando da solução fechada simplifica-se:
\[
-51t^2-160t-84=25+58u-51u^2.
\]
Logo
\[
S_0(u)=\frac{569+143u-80\sqrt3\sqrt{25+58u-51u^2}}
{-230(1+7u)}.
\]

Com
\[
R_0(u)=\frac{17-10S_0(u)}{8\sqrt3},\qquad
D(u)=\frac{R_0(u)}{\sqrt3}
-\frac45\left(\frac7{10}-S_0(u)-x(u)\right),
\]
e
\[
\dot S(z)=z\,\overline{\dot S}(u),\qquad
\overline{\dot S}(u)=\frac45\frac{S_0(u)\bar y(u)}{D(u)}.
\]

O termo constante do denominador é
\[
D(0)=\frac{2\sqrt3}{3}\ne0.
\]
Portanto, o inverso formal usado para construir \(\overline{\dot S}\) existe numa vizinhança de \(u=0\).

## Coeficientes exatos iniciais

\[
x(u)=1-8u+56u^2-392u^3+O(u^4),
\]
\[
\bar y(u)=4-22u+\frac{299}{2}u^2-\frac{4159}{4}u^3+O(u^4),
\]
\[
S_0(u)=
\left(\frac{40\sqrt3}{23}-\frac{569}{230}\right)
+\left(\frac{384}{23}-\frac{1168\sqrt3}{115}\right)u
\]
\[
\quad+\left(-\frac{2688}{23}+\frac{195936\sqrt3}{2875}\right)u^2
+\left(\frac{18816}{23}-\frac{34043344\sqrt3}{71875}\right)u^3
+O(u^4).
\]

Além disso,
\[
R_0(0)=\frac{40\sqrt3-50}{23},
\qquad
\overline{\dot S}(0)=
\frac{192}{23}-\frac{2276\sqrt3}{575}.
\]

Os coeficientes são construídos com jatos simbólicos exatos, sem ponto flutuante. O script calcula até ordem \(u^6\) e verifica identidades de coeficientes e permanência no corpo \(\mathbb Q(\sqrt3)\).

## Significado para a prova

Esta etapa elimina a necessidade de reconhecimento numérico na parte cinemática escalar: os jatos de \(x,\bar y,S_0,R_0,D,\overline{\dot S}\) são gerados por recorrências formais exatas. A condição \(D(0)\ne0\) justifica a divisão formal.

Ainda não foram propagados os jatos pelas normas vetoriais, polarizações, matrizes \(A_j,D_{jk}\) e derivada angular do vértice. Portanto, **não há nesta etapa uma derivação exata de \(c_4\) ou \(c_6\)**.

## Classificação

- **Demonstrado algebricamente:** fórmulas de reparametrização e fatoração \(y=z\bar y(u)\).
- **Exato por cálculo formal:** coeficientes cinemáticos gerados até ordem seis; identidade \(D(0)=2\sqrt3/3\ne0\).
- **Verificado por script:** recorrências e coeficientes iniciais em \(\mathbb Q(\sqrt3)\).
- **Em aberto:** jatos vetoriais/matriciais e cálculo exato do vértice.

## Próxima etapa

Construir operações de jatos para vetores, produtos escalares, normas e polarizações, com a derivada angular propagada como variável dual. Em seguida, inserir as matrizes do vértice.
