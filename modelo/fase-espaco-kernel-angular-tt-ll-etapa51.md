# Fase-espaco e kernel angular restrito \(TT/LL\) — etapa 51

## 1. Objetivo e escopo

As etapas 48–50 calcularam entradas de amplitude em cinemáticas específicas, mas os modos têm velocidades distintas. Antes de comparar canais, é necessário colocar os estados na mesma energia total e incorporar a densidade de estados de dois corpos.

Esta etapa constrói apenas um **kernel angular ponderado por fase-espaco**, na subbase formada por:
- um estado \(TT\) com as duas polarizações externas em \(\hat z\);
- um estado \(LL\).

O ângulo é \(90^\circ\), o fundo é congelado e a gravidade dinâmica permanece desligada. Não é ainda uma matriz de ondas parciais nem um teste de unitariedade.

## 2. Densidade de estados de dois corpos

Para uma espécie com dispersão linear
\[
\omega(p)=cp,
\]
a parte radial da densidade de estados de dois corpos no centro de massa contém
\[
\int \frac{d^3p}{(2\omega_p)^2}
\delta(E-2\omega_p).
\]
Ignorando fatores comuns de \(2\pi\) e a convenção comum de simetria de partículas idênticas:
\[
\begin{aligned}
\int \frac{4\pi p^2dp}{4c^2p^2}
\delta(E-2cp)
&\propto \frac1{c^2}\frac1{2c}\\
&\propto c^{-3}.
\end{aligned}
\]
Assim, para os pares \(TT\) e \(LL\):
\[
\rho_T\propto c_T^{-3},\qquad
\rho_L\propto c_L^{-3}.
\]
Uma convenção simétrica de canais pondera a amplitude por
\[
\widetilde{\mathcal M}_{ab}
=\sqrt{\rho_a\rho_b}\,\mathcal M_{ab}.
\]
Os fatores comuns de normalização e o fator \(1/2!\) para estados idênticos são omitidos; com a mesma convenção para ambos os canais, não afetam a comparação apresentada.

## 3. Mesma energia total

Para \(TT\to LL\):
\[
2c_Tk=2c_Lp,\qquad
r=\frac pk=\frac{c_T}{c_L}
=\sqrt{\frac{1677}{1755}}.
\]
Logo a amplitude diagonal \(LL\to LL\), originalmente expressa em \(p^4/b\), precisa ser transportada para a mesma energia:
\[
\mathcal M_{LL}(E)=
\frac{187576}{710775}r^4\frac{k^4}{b}
=\frac{346828024}{1081088775}\frac{k^4}{b}.
\]
As três entradas angulares antes do peso de fase-espaco são:
\[
\mathcal M_{TT}=0.8564610617\frac{k^4}{b},
\]
\[
\mathcal M_{LL}(E)=0.3208136390\frac{k^4}{b},
\]
\[
\mathcal M_{TL}=-0.2981474761\frac{k^4}{b}.
\]

## 4. Kernel ponderado

Com
\[
c_T=\sqrt{43/45},\qquad c_L=\sqrt{13/15},
\]
a matriz simétrica na subbase selecionada é
\[
K_{TT}=c_T^{-3}\mathcal M_{TT},
\quad
K_{LL}=c_L^{-3}\mathcal M_{LL}(E),
\]
\[
K_{TL}=(c_Tc_L)^{-3/2}\mathcal M_{TL}.
\]
Em unidades de \(k^4/b\):
\[
\boxed{
K\simeq
\begin{pmatrix}
0.9169036682 & -0.3434393955\\
-0.3434393955 & 0.3976259170
\end{pmatrix}.
}
\]
Seus autovalores são
\[
\boxed{\lambda_-=0.2267267988,\qquad
\lambda_+=1.0878027864.}
\]
O kernel angular restrito é positivo definido. A mistura desloca os autovalores em relação às entradas diagonais isoladas; portanto, comparar apenas amplitudes puras não bastava.

## 5. Interpretação estritamente limitada

Este resultado mostra que, **nesta subbase, para esta polarização transversal, a \(90^\circ\), no benchmark escolhido**, a combinação de fase-espaco e conversão produz um maior autovalor angular que cada diagonal ponderada isoladamente.

Não é correto chamar \(\lambda_+\) de autovalor de onda parcial ou limite de unitariedade. Ainda faltam:
1. a segunda polarização transversal independente e seus canais de conversão;
2. a dependência angular de todas as entradas;
3. a projeção angular em ondas parciais, com a normalização correta para velocidades distintas;
4. fatores de simetria e normalização de estados numa convenção completa;
5. canais adicionais, correções de loops e validade do truncamento EFT.

Além disso, a densidade de estados usada aqui é a do limite local com dispersão linear \(\omega=cp\). Se operadores de derivadas superiores modificarem a dispersão, a medida de fase-espaco deve ser recalculada.

## 6. Classificação

**Derivado:** fator relativo \(c^{-3}\) da densidade de estados de dois modos idênticos com dispersão linear; reescala de \(LL\) para energia comum; kernel \(2\times2\) restrito e seus autovalores.

**Verificado simbolicamente:** expressões racionais, simetria do kernel e positividade dos dois autovalores nesta subbase.

**Não demonstrado:** unitariedade perturbativa, limite de cutoff, matriz completa de canais, ondas parciais ou estabilidade gravitacional cosmológica.

## 7. Próxima etapa

Calcular os canais com a segunda polarização transversal, incluindo \(TT_{\hat z\hat z}\leftrightarrow TT_{\hat y\hat y}\) e as conversões com \(LL\). Em seguida, obter a matriz de polarizações completa como função do ângulo antes da projeção em ondas parciais.
