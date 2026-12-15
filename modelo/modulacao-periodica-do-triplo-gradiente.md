# Modulação periódica do triplo gradiente: teste de primeira ordem

**Etapa 13 — perturbação controlada do background exato.**

## 1. Background de referência

Usamos a solução da etapa 12:
\[
ds^2=-dt^2+a(t)^2\delta_{ij}dx^idx^j,\qquad
\bar\chi^I=qx^I,\quad I=1,2,3,
\]
com três campos canônicos sem potencial e
\[
H^2=\frac{\Lambda}{3}+\frac{4\pi Gq^2}{a^2}.
\]
Este é um background Einstein–Klein-Gordon autoconsistente.

## 2. Modulação periódica

Introduzimos
\[
\chi^I=qx^I+\epsilon\varphi^I,
\qquad
\varphi^I(t,\mathbf x)=A(t)\cos(kx^I).
\]
A modulação tem o mesmo número de onda comóvel \(k\) em cada eixo. O parâmetro \(\epsilon\) é formalmente pequeno. As coordenadas \(x^I\) são comóveis; o número de onda físico é \(k/a\).

Como a equação de Klein-Gordon é linear para campos livres, o termo de ordem \(\epsilon\) satisfaz, sobre o FLRW de fundo,
\[
\Box_{\rm FLRW}\varphi^I=0
\quad\Longleftrightarrow\quad
\boxed{\ddot A+3H\dot A+\frac{k^2}{a^2}A=0.}
\]
Portanto, a modulação é uma solução exata da equação de campo no fundo geométrico fixo. Isso ainda não é uma solução do sistema acoplado com a métrica inalterada.

## 3. Resíduo gravitacional de primeira ordem

Defina
\[
D_I=\partial_I\varphi^I=-kA(t)\sin(kx^I),
\qquad S=D_1+D_2+D_3.
\]
A variação do tensor de energia-momento, calculada mantendo a métrica de fundo fixa, é
\[
\boxed{\delta T_{00}=\frac{q}{a^2}S,}
\]
\[
\boxed{\delta T_{0i}=q\dot A\cos(kx^i),}
\]
\[
\boxed{\delta T_{ij}=q\delta_{ij}(2D_i-S).}
\]
Aqui não há soma em \(i\) no termo \(2D_i\), mas \(S\) contém a soma sobre os três eixos. Os componentes fora da diagonal são nulos para este alinhamento particular.

A perturbação da densidade é espacialmente variável. O fluxo de momento não desaparece em geral, e a parte sem traço de \(\delta T^i{}_j\) também não desaparece:
\[
\boxed{
\delta\Pi^i{}_j=
\frac{2q}{a^2}\delta^i{}_j
\left(D_i-\frac{S}{3}\right).
}
\]
Logo, a modulação introduz fonte gravitacional inhomogênea e tensão anisotrópica local em primeira ordem.

## 4. Consequência

A equação gravitacional precisa adquirir uma perturbação métrica:
\[
\delta G_{\mu\nu}[h]+\Lambda h_{\mu\nu}
=8\pi G\delta T_{\mu\nu}[h,\varphi].
\]
Não é consistente manter exatamente FLRW e, ao mesmo tempo, conservar a fonte modulada. O cálculo acima fornece a fonte de matéria para o problema acoplado; não fornece ainda a solução \(h_{\mu\nu}\).

## 5. Ordem quadrática e média

Mesmo que uma média espacial de alguns termos lineares seja nula, a energia quadrática da modulação não é nula. Mantendo apenas os termos quadráticos explícitos das derivadas da modulação na componente \(T_{00}\),
\[
T_{00}^{(2)}=\frac12\sum_I
\left[\dot\varphi_I^2+\frac{(\partial_I\varphi_I)^2}{a^2}\right].
\]
A média espacial sobre um cubo de períodos dá
\[
\boxed{
\langle T_{00}^{(2)}\rangle
=\frac34\left[\dot A^2+\frac{k^2}{a^2}A^2\right].
}
\]
O fator \(\epsilon^2\) multiplica esta contribuição no tensor completo. Ela é positiva e deve ser incluída no balanço de fundo na ordem seguinte. Não se pode concluir que a backreaction média seja nula apenas porque \(\langle D_I\rangle=0\).

## 6. Classificação

- **Exato:** a modulação satisfaz a equação linear de Klein-Gordon sobre o FLRW fixo quando \(A\) obedece à equação acima.
- **Calculado:** fonte de energia-momento linear e termo de energia quadrática da modulação.
- **Ainda não resolvido:** perturbação métrica, vínculos de Einstein e correção média de segunda ordem.
- **Não demonstrado:** existência de solução periódica autoconsistente Einstein–Klein-Gordon.

O passo seguinte é resolver as equações lineares gravitacionais com esta fonte e verificar os vínculos; depois, calcular a correção de ordem \(\epsilon^2\) ao background.
