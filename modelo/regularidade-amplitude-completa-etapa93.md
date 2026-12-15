# Etapa 93 — regularidade dos canais não ressonantes e coeficiente completo

## Objetivo

Fechar a lacuna deixada pela etapa 92: verificar se os projetores de polarização internos ou os numeradores dos canais não ressonantes podem introduzir singularidades adicionais quando (c\to1^-). O objetivo é estabelecer, dentro da amplitude de árvore da EFT e da cinemática estudada, se o coeficiente (C_{\rm gen}) da etapa 91 também é o coeficiente da amplitude transversal completa para parâmetros gerais.

## 1. Regularidade dos momentos internos

Com (r=2c_L/(c_L+c_T)), (0<c_L<c_T), temos (0<r<1). Escolhendo
\[
Q_s=0,\qquad Q_t=\hat x-rn,\qquad Q_u=\hat x+rn,
\quad n=(c,s,0),
\]
as normas são
\[
|Q_t|^2=1+r^2-2rc=(1-r)^2+2r(1-c),
\]
\[
|Q_u|^2=1+r^2+2rc=(1-r)^2+2r(1+c).
\]
Consequentemente, em todo o intervalo angular,
\[
|Q_t|^2,|Q_u|^2\ge(1-r)^2
=\left(\frac{c_T-c_L}{c_T+c_L}\right)^2>0.
\]
Os projetores
\[
P_L=\frac{QQ^T}{|Q|^2},\qquad P_T=I-P_L
\]
são, portanto, regulares nos canais (t) e (u), inclusive nos limites colineares. As polarizações externas (e_L=\hat x) e (e_T=t=(-s,c,0)) também têm limites finitos e são normalizadas. Como os vértices da EFT são polinômios nos momentos, frequências e polarizações, os numeradores contraídos nos canais (t,T), (u,L) e (u,T) permanecem limitados no limite frontal.

## 2. O ponto (Q_s=0)

No canal (s), (Q_s=0), de modo que a decomposição direcional (P_L=QQ^T/|Q|^2) não deve ser usada isoladamente. Mas o denominador de dispersão é
\[
D_v=\Omega_s^2-v^2|Q_s|^2=\Omega_s^2
\]
para ambos os modos. A soma dos propagadores é então
\[
\frac{P_L}{\Omega_s^2}+\frac{P_T}{\Omega_s^2}
=\frac{P_L+P_T}{\Omega_s^2}
=\frac{I}{\Omega_s^2}.
\]
A dependência da direção arbitrária desaparece exatamente. Logo, o canal (s) não possui singularidade direcional em (Q_s=0).

## 3. Exclusividade da contribuição singular

Pela etapa 92:
- (D_{s,L}=D_{s,T}=4c_L^2>0);
- (D_{t,T}) é estritamente negativo e limitado longe de zero;
- (D_{u,L}) e (D_{u,T}) permanecem não nulos em (c\to1^-);
- somente (D_{t,L}=4c_L^3(c-1)/(c_L+c_T)) tende a zero.

Com a regularidade dos projetores e dos vértices demonstrada acima, todos os termos da amplitude de árvore exceto (t,L) são (O(1)) quando (s=\sqrt{1-c^2}\to0^+). A contribuição (t,L), quando seu coeficiente de fatorização é não nulo, é (C_{\rm gen}/s+O(1)). Portanto,
\[
\boxed{
\mathcal M_{LL\to TL_t}(c)
=\frac{C_{\rm gen}}{s}+O(1),
\qquad c\to1^-.
}
\]

O coeficiente é
\[
\boxed{
C_{\rm gen}=
-\frac{384c_Tq^2(c_1+c_2)(c_L^2-1)(c_L-c_T)
[2c_1(c_L^2+1)+c_2(3-c_L^2)]}
{\Lambda_{\rm EFT}^{8}Z^3c_L(c_L+c_T)^3}.
}
\]
Aqui (\Lambda_{\rm EFT}^{8}=(\Lambda_{\rm EFT}^{4})^2), conforme a convenção da ação.

## 4. Não cancelamento na janela local

A etapa 91 demonstrou que, na janela
\[
y\ge0,\quad -y/3<x<1/20-3y/5,\quad 0\le y<3/16,
\]
com (x=c_1b/\Lambda_{\rm EFT}^4), (y=c_2b/\Lambda_{\rm EFT}^4), os fatores que entram em (C_{\rm gen}) não se anulam, para (q\ne0), (Z>0) e escala EFT finita positiva. Assim, nessa janela, o termo (1/s) está efetivamente presente na amplitude completa de árvore, e não pode ser cancelado pelos demais canais, que são limitados.

Fora dessa janela, a fórmula geral continua válida como coeficiente do canal singular, mas pode se anular em subvariedades de parâmetros. Se (C_{\rm gen}=0), a presente análise não afirma divergência (1/s); será necessário expandir a amplitude até a próxima ordem.

## 5. Classificação e limites

**Demonstrado sob as hipóteses explicitadas:** regularidade dos projetores nos canais (t,u); cancelamento da ambiguidade direcional no canal (s); regularidade dos numeradores não ressonantes; exclusividade de (t,L) na ordem (1/s); e identificação de (C_{\rm gen}) com o coeficiente da amplitude transversal completa.

**Não demonstrado:** estabilidade gravitacional completa, unitariedade, finitude/divergência de seção de choque integrada, regularização por loops, largura ou validade da teoria perturbativa arbitrariamente perto do limite colinear. A janela local continua sendo apenas a condição desacoplada de aceleração e velocidades subluminais, não uma prova de viabilidade cosmológica completa.

## Verificação reproduzível

Arquivo: `verificadores/verificar_regularidade_amplitude_completa_etapa93.py`. O script verifica as identidades para (Q_t,Q_u), as cotas inferiores, os denominadores não ressonantes e a estrutura do coeficiente geral.

## Próximo passo

Investigar a expansão subdominante quando (C_{\rm gen}=0), e em paralelo determinar a região de validade perturbativa da expansão de árvore próxima à configuração colinear.
