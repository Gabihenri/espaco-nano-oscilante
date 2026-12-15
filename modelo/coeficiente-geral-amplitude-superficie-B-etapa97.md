# Etapa 97 — coeficiente subdominante geral na superfície B=0

## 1. Parametrização excepcional

Escreva (a=c_L), (b=c_T), (ell=\Lambda_{\rm EFT}^4). Na superfície
\[
\mathcal B=2c_1(a^2+1)+c_2(3-a^2)=0
\]
temos
\[
c_2=-\frac{2c_1(a^2+1)}{3-a^2}.
\]
Mantemos (q,Z,c_1,\ell) simbólicos.

## 2. Expansão da amplitude transversal

A amplitude física projetada satisfaz, no limite frontal,
\[
\mathcal M_t(c)=C_{\mathcal B}s+o(s),\qquad
s=\sqrt{1-c^2},
\]
com (C_{\mathcal B}=C_{\rm cont}+C_{\rm troca}).

A contribuição do contato quártico é
\[
\boxed{
C_{\rm cont}=
-\frac{64a^2c_1}
{\ell Z^2(a+b)^2(a^2-3)}
(3a^5b+a^4+4a^2+ab-1).
}
\]

A soma das trocas nos canais (s,t,u), incluindo os modos internos longitudinais e transversais, é
\[
\boxed{
C_{\rm troca}=
-\frac{512a^2c_1^2q^2}
{\ell^2Z^3(a-b)^2(a+b)^3(a^2-3)^2}R(a,b),
}
\]
onde
\[
\begin{aligned}
R(a,b)={}&3a^9+26a^8b-30a^7b^2+16a^7-38a^6b\\
&+9a^5b^4+32a^5b^2+7a^5-12a^4b^3-18a^4b\\
&-6a^3b^4-38a^3b^2-6a^3+40a^2b^3\\
&+14a^2b+ab^4+12ab^2-12b^3.
\end{aligned}
\]

Portanto (C_{\mathcal B}) é a soma explícita das duas expressões, não apenas a contribuição do canal longitudinal (t).

## 3. Consequência para o limite

Para (0<a<b) e (a^2\ne3), os denominadores acima não se anulam. Se os parâmetros restantes são finitos, (C_{\mathcal B}) é finito. Logo
\[
\boxed{\lim_{c\to1^-}\mathcal M_t(c)=0.}
\]
O resultado mostra que o termo constante na expansão em (s) se anula na superfície (\mathcal B=0), e que a amplitude física é (O(s)) no limite frontal. Não significa que a amplitude seja nula em ângulos finitos.

O caso (a^2=3) é singular na parametrização da superfície usada para eliminar (c_2) e requer análise separada. Na faixa subluminal (0<a<b<1), essa exceção não ocorre.

## 4. Auditoria

O verificador importa (Wave), (vertex3) e (vertex4) do gerador original da etapa 54, reconstrói contato e canais (s,t,u), mantém os parâmetros simbólicos, compara os limites com as expressões fechadas e reproduz os três coeficientes racionais da etapa 96.

A publicação do script é uma especificação reproduzível; não equivale a uma execução literal a partir de um clone independente.

## 5. Classificação

- **Demonstrado algebricamente no cálculo simbólico:** fórmula geral de (C_{\rm cont}).
- **Demonstrado algebricamente no cálculo simbólico:** fórmula geral de (C_{\rm troca}).
- **Demonstrado:** limite frontal nulo em toda a parte regular da superfície (\mathcal B=0), sob as hipóteses indicadas.
- **Em aberto:** superfície (c_1+c_2=0), interseção das superfícies, loops, validade perturbativa e estabilidade gravitacional completa.
