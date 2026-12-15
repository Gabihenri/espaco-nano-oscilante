# Etapa 92 — auditoria dos denominadores internos nos canais s, t e u

## Objetivo

Determinar, para velocidades (0<c_L<c_T), quais propagadores internos podem atingir a camada de massa no limite colinear frontal (c=\cos\theta\to1^-). A auditoria considera a cinemática de espalhamento (LL\to TL) usada nas etapas 87–91 e os dois modos internos, longitudinal e transversal.

Todas as pernas são tomadas entrando:
\[
(k_0,\omega_0)=(\hat x,c_L),\quad
(k_1,\omega_1)=(-\hat x,c_L),
\]
\[
(k_2,\omega_2)=(-r n,-c_T r),\quad
(k_3,\omega_3)=(r n,-c_L r),
\]
com
\[
n=(c,s,0),\quad s^2=1-c^2,\quad
r=\frac{2c_L}{c_L+c_T}.
\]
Os denominadores são (D_v=\Omega^2-v^2|Q|^2), com (Q) e (\Omega) definidos pela soma das duas pernas do par interno, com sinal global irrelevante para (D_v).

## Resultados exatos

No canal (s), (Q_s=0), (\Omega_s=-2c_L), logo
\[
\boxed{D_{s,L}=D_{s,T}=4c_L^2>0.}
\]

No canal (t):
\[
|Q_t|^2=1+r^2-2rc,\qquad
\Omega_t=-c_L+c_T r,
\]
e
\[
\boxed{D_{t,L}=\frac{4c_L^3}{c_L+c_T}(c-1).}
\]
Portanto, (D_{t,L}<0) para (-1\le c<1), e tende a zero apenas em (c=1).

O denominador transversal no mesmo canal é
\[
\boxed{
D_{t,T}=\frac{
4cc_Lc_T^2+c_L^3-3c_L^2c_T-c_Lc_T^2-c_T^3
}{c_L+c_T}.
}
\]
É afim e crescente em (c). Seus valores nos extremos são
\[
D_{t,T}(1)=\frac{(c_L-c_T)^3}{c_L+c_T}<0,
\]
\[
D_{t,T}(-1)=c_L^2-4c_Lc_T-c_T^2<0.
\]
Assim, (D_{t,T}) permanece estritamente negativo em todo ([-1,1]).

No canal (u):
\[
|Q_u|^2=1+r^2+2rc,\qquad
\Omega_u=-c_L(1-r),
\]
e
\[
\boxed{D_{u,L}=-\frac{4c_L^3}{c_L+c_T}(c+1).}
\]
No limite frontal (c\to1), ele tende ao valor finito negativo
\[
D_{u,L}(1)=-\frac{8c_L^3}{c_L+c_T}.
\]
O denominador transversal é
\[
\boxed{
D_{u,T}=-\frac{
4cc_Lc_T^2-c_L^3+3c_L^2c_T+c_Lc_T^2+c_T^3
}{c_L+c_T}.
}
\]
É afim e decrescente em (c); os valores nos extremos são
\[
D_{u,T}(-1)=\frac{(c_L-c_T)^3}{c_L+c_T}<0,
\]
\[
D_{u,T}(1)=c_L^2-4c_Lc_T-c_T^2<0.
\]
Portanto também não se anula no intervalo.

## Teorema local de exclusividade do denominador singular

Sob (0<c_L<c_T), no limite frontal (c\to1^-), entre os seis denominadores internos (dois modos em cada canal), **somente o denominador longitudinal do canal (t)** se anula:
\[
D_{t,L}\to0.
\]
Os outros cinco permanecem afastados de zero para velocidades fixas estritamente ordenadas. Logo, nessa cinemática, não há outro propagador interno com polo que possa cancelar ou competir com a contribuição (t,L) na mesma ordem singular.

Há também a estrutura reversa no limite traseiro: (D_{u,L}\to0) quando (c\to-1^+), enquanto os demais denominadores ficam não nulos. Isso é consistente com a troca (t\leftrightarrow u) e com os limites colineares opostos das etapas 87–88.

## O que foi e não foi provado

**Demonstrado algebricamente:** as expressões exatas dos seis denominadores; a ausência de zeros dos denominadores transversais em ([-1,1]); a positividade do denominador do canal (s); e a exclusividade do modo longitudinal (t) no limite frontal (e do longitudinal (u) no limite traseiro).

**Não demonstrado nesta etapa:** que a amplitude completa tenha coeficiente (C_{\rm gen}) para todos os parâmetros. A ausência de outros denominadores que se anulem mostra que os demais diagramas são regulares em (c\to1), desde que seus numeradores e bases de polarização não introduzam singularidades artificiais. Para fechar a extensão paramétrica da etapa 90, ainda é preciso controlar a regularidade dos numeradores transversais internos e somar a amplitude aberta com parâmetros gerais.

Também não se conclui sobre largura, loops, seção de choque integrada ou unitariedade.

## Verificação reproduzível

Arquivo: `verificadores/verificar_denominadores_stu_etapa92.py`.

O script usa SymPy para derivar e fatorar os denominadores, testar os valores nos extremos e verificar as inclinações em (c). Nenhum coeficiente numérico do benchmark é necessário.

## Classificação

- **Demonstrado:** somente (D_{t,L}) se anula no limite frontal para (0<c_L<c_T).
- **Demonstrado:** somente (D_{u,L}) se anula no limite traseiro.
- **Demonstrado:** todos os denominadores transversais são estritamente negativos em ([-1,1]).
- **Em aberto:** regularidade dos numeradores e extensão da amplitude completa geral.
- **Em aberto:** análise além de árvore e interpretação observável.
