# Etapa 98 — coeficiente geral na superfície c1+c2=0

## 1. Superfície excepcional e cinemática

Imponha
\[
c_2=-c_1,\qquad a=c_L,\quad b=c_T,\quad
\ell=\Lambda_{\rm EFT}^4.
\]
A razão de momentos é (r=2a/(a+b)). A polarização transversal física é obtida projetando a resposta cartesiana aberta com (P_{ij}=\delta_{ij}-n_in_j), (n=(c,s,0)), (s=\sqrt{1-c^2}), e (t=(-s,c,0)).

A expansão frontal calculada é
\[
\mathcal M_t=C_-s+o(s),\qquad C_-=C_{\rm cont}+C_{\rm troca}.
\]

## 2. Contato quártico

\[
\boxed{C_{\rm cont}=\frac{32a^3c_1}{\ell Z^2(a+b)}.}
\]

## 3. Trocas s,t,u

Somando os modos internos longitudinais e transversais:
\[
\boxed{
C_{\rm troca}=
-\frac{128c_1^2q^2}
{\ell^2Z^3a(a-b)^2(a+b)^3(a^2-4ab-b^2)}S(a,b),
}
\]
com
\[
\begin{aligned}
S(a,b)={}&8a^9b-50a^8b^2-a^8+55a^7b^3-5a^7b\\
&-9a^6b^4+53a^6b^2+9a^5b^5-55a^5b^3+3a^5b\\
&+3a^4b^6+8a^4b^4-15a^4b^2-12a^3b^5\\
&+10a^3b^3-4a^2b^6-2a^2b^4+3ab^5+b^6.
\end{aligned}
\]

## 4. Regularidade e limite

Para (0<a<b), temos (a\ne0), (a\ne b), (a+b>0). Além disso, escrevendo (x=a/b\in(0,1)),
\[
a^2-4ab-b^2=b^2(x^2-4x-1)<0,
\]
pois (x^2-4x-1<0) nesse intervalo. Logo o coeficiente (C_-) é finito para parâmetros finitos com (ell,Z\ne0).

Portanto
\[
\boxed{\lim_{c\to1^-}\mathcal M_t(c)=0.}
\]
A amplitude é (O(s)) no limite frontal. Isso não implica que ela se anule para ângulos finitos nem que a seção de choque ou amplitudes em loop sejam regulares.

## 5. Auditoria

O cálculo usa o gerador de vértices da etapa 54, monta o contato e as trocas nos três canais, mantém aberta a polarização de saída e projeta no estado transversal físico. A fórmula reproduz exatamente o coeficiente da etapa 96 no ponto (a=1/2,b=3/4,c_1=1,q=1,\ell=10,Z=1):
\[
C_-=-\frac{58472}{90625}.
\]

O script desta etapa foi publicado para reproduzir as identidades simbólicas. Sua execução literal a partir de um clone independente ainda não foi confirmada.

## 6. Classificação

- **Demonstrado no cálculo simbólico:** coeficiente geral do contato.
- **Demonstrado no cálculo simbólico:** coeficiente geral da soma das trocas (s,t,u).
- **Demonstrado:** limite frontal nulo em toda a parte regular (0<a<b) da superfície (c_1+c_2=0), ao nível de árvore.
- **Em aberto:** interseção das duas superfícies, validade perturbativa, loops, unitariedade e estabilidade gravitacional completa.
