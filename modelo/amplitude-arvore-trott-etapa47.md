# Trocas longitudinais e amplitude total no canal \(TT\to TT\) — etapa 47 (versão corrigida)

## 1. Escopo e convenções

Usamos a EFT local
\[
F=-\frac12 I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2+
\frac{c_2}{\Lambda_{\rm EFT}^4}I_2,
\]
no referencial ortonormal, com \(B_0=b\mathbf1\), e o benchmark consistente:
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=-2f=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15}.
\]
A gravidade dinâmica, a expansão cosmológica durante o espalhamento, loops e operadores de derivadas superiores continuam desligados. Todas as pernas entram nos vértices; pernas físicas de saída recebem quadrimomento invertido.

Esta versão corrige a primeira derivação da etapa 47: nela haviam sido omitidos termos \(c_2\) em que \(A\) pertence a uma perna externa e \(D\) contém a outra perna externa e a perna interna. A amplitude antiga não deve ser usada.

## 2. Corrente cúbica completa para duas pernas externas transversais

As pernas externas têm polarização \(\mathbf e_a=\mathbf e_b=\hat z\) e momentos no plano \(xy\). Para um par \(a,b\),
\[
D_{ab}=2s_{ab}\hat z\hat z^T,\qquad
s_{ab}=\omega_a\omega_b-\mathbf k_a\cdot\mathbf k_b.
\]
A perna interna tem quadrimomento \((\omega_i,\mathbf Q)\) e polarização \(e_I\). Definimos
\[
s_{ai}=\omega_a\omega_i-\mathbf k_a\cdot\mathbf Q,\qquad
s_{bi}=\omega_b\omega_i-\mathbf k_b\cdot\mathbf Q.
\]
O vértice cúbico provém de
\[
\mathcal L_3=\frac{2}{\Lambda_{\rm EFT}^4Z^{3/2}}
[c_1\operatorname{Tr}A\operatorname{Tr}D+
c_2\operatorname{Tr}(AD)].
\]
As três atribuições possíveis da perna que entra em \(A\) dão
\[
\operatorname{Tr}A_i=2iq_{\rm phys}\mathbf Q\cdot\mathbf e,\quad
\operatorname{Tr}D_{ab}=2s_{ab},\quad
\operatorname{Tr}(A_iD_{ab})=0,
\]
\[
\operatorname{Tr}A_a=0,\quad
\operatorname{Tr}(A_aD_{bi})=2iq_{\rm phys}s_{bi}\mathbf k_a\cdot\mathbf e,
\]
\[
\operatorname{Tr}A_b=0,\quad
\operatorname{Tr}(A_bD_{ai})=2iq_{\rm phys}s_{ai}\mathbf k_b\cdot\mathbf e.
\]
Portanto, a corrente interna completa é
\[
\boxed{
J_I(a,b;i)=\frac{iq_{\rm phys}}{\Lambda_{\rm EFT}^4Z^{3/2}}
[8c_1s_{ab}Q_I+4c_2(s_{bi}k_{aI}+s_{ai}k_{bI})].
}
\]

## 3. Canais \(s,t,u\)

Mantemos a cinemática da etapa 46:
\[
\mathbf k_1=(k,0,0),\quad \mathbf k_2=(-k,0,0),\quad
\mathbf k_3=(0,k,0),\quad \mathbf k_4=(0,-k,0),
\]
polarizações \(\hat z\), energias físicas \(\omega=c_Tk\), com pernas 1,2 entrando e 3,4 saindo.

No canal \(s\), \(\mathbf Q_s=\mathbf k_1+\mathbf k_2=0\), e também \(\mathbf k_1+\mathbf k_2=0\) anula o termo \(c_2\). Assim \(\mathcal M_s=0\).

Nos canais cruzados \(t,u\):
\[
Q^2=2k^2,\quad \Omega=0,\quad
s_{ab}=s_{cd}=-c_T^2k^2,\quad s_{ai}=s_{bi}=k^2.
\]
Como \(\mathbf k_a+\mathbf k_b=-\mathbf Q\), a corrente em um vértice é
\[
J_I=-\frac{4iq_{\rm phys}k^2}{\Lambda_{\rm EFT}^4Z^{3/2}}
(2c_1c_T^2+c_2)Q_I,
\]
com sinal oposto no vértice complementar. A corrente é longitudinal, de modo que \(P^T J=0\) e \(P^LJ=J\). A troca transversal é nula nesta configuração particular.

O denominador interno é \(D_L=-2c_L^2k^2\). Usando os vértices \(iJ\) e o propagador \(iP_L/D_L\):
\[
\boxed{
\mathcal M_t=\mathcal M_u=
\frac{16b(2c_1c_T^2+c_2)^2}
{\Lambda_{\rm EFT}^8Z^3c_L^2}k^4.
}
\]
No benchmark, \(2c_1c_T^2+c_2=88/45\), logo
\[
\mathcal M_t=\mathcal M_u
=\frac{61952}{6396975}\frac{k^4}{b}
\simeq0.00968457748\frac{k^4}{b},
\]
\[
\mathcal M_{\rm troca}
=\frac{123904}{6396975}\frac{k^4}{b}
\simeq0.01936915495\frac{k^4}{b}.
\]

## 4. Amplitude árvore total a \(90^\circ\)

O contato da etapa 46 é
\[
\mathcal M_{\rm contato}=\frac{15256}{18225}\frac{k^4}{b}.
\]
A soma:
\[
\boxed{
\mathcal M_{TT\to TT}^{\rm árvore}(90^\circ)
=\frac{1095752}{1279395}\frac{k^4}{b}
\simeq0.85646106167\frac{k^4}{b}.
}
\]
As trocas aumentam o contato em aproximadamente \(2.31386\%\).

## 5. Interpretação e limites

**Derivado dentro do cálculo árvore local:** corrente cúbica completa para duas pernas externas transversais \(\hat z\); seleção puramente longitudinal do propagador interno nesta geometria; canal \(s\) nulo; trocas \(t,u\) iguais e não nulas; amplitude total no ângulo de \(90^\circ\).

**Não demonstrado:** amplitude para polarizações gerais, ângulo arbitrário, canais externos longitudinais ou mistos; ondas parciais com normalização apropriada ao meio de velocidades distintas; loops, correções gravitacionais, unitariedade completa ou cutoff UV.

O resultado a \(90^\circ\) é apenas um valor pontual da amplitude. Não estabelece a escala de perda de unitariedade.

## 6. Próxima etapa

Derivar \(\mathcal M(\theta)\) para \(TT\to TT\) com polarizações continuamente definidas no plano de espalhamento e depois calcular canais longitudinais e mistos.
