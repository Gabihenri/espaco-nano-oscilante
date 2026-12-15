# Canal longitudinal \(LL\to LL\) a \(90^\circ\) — etapa 49

## 1. Escopo e convenções

Calculamos uma primeira entrada adicional da matriz de espalhamento da EFT local
\[
F=-\frac12I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2+
\frac{c_2}{\Lambda_{\rm EFT}^4}I_2
\]
no referencial ortonormal, congelando a expansão e desacoplando a gravidade durante o espalhamento.

Benchmark:
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=-2f=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15}.
\]
Escolhemos \(b=k=1\) para o cálculo simbólico; todas as amplitudes resultantes são multiplicadas por \(k^4/b\).

Convenção de pernas: todas entram nos vértices. As pernas 3 e 4 representam estados físicos de saída, portanto seus momentos e energias são cruzados com sinal negativo. As polarizações longitudinais são escolhidas ao longo dos momentos físicos externos; o sinal de cada vetor de polarização é uma convenção de estado.

## 2. Cinemática

No plano \(xy\), para espalhamento a \(90^\circ\):
\[
\mathbf k_1=(k,0,0),\quad \mathbf k_2=(-k,0,0),
\]
\[
\mathbf k_3^{\rm phys}=(0,k,0),\quad
\mathbf k_4^{\rm phys}=(0,-k,0).
\]
As pernas 3,4 nos vértices têm momentos cruzados \((0,-k,0)\) e \((0,k,0)\). As polarizações físicas longitudinais são \(\hat x,-\hat x,\hat y,-\hat y\), respectivamente.

As energias externas físicas são \(\omega_L=c_Lk\); para as pernas cruzadas, as energias são \(-c_Lk\).

## 3. Construção dos vértices

Para uma onda externa \(a\), a parte linear da matriz \(B\) é
\[
(A_a)_{ij}=iq_{\rm phys}(k_{ai}e_{aj}+e_{ai}k_{aj}).
\]
O termo bilinear entre duas ondas distintas \(a,b\) é
\[
(D_{ab})_{ij}
=-(k_{ai}k_{bj}+k_{bi}k_{aj})(\mathbf e_a\cdot\mathbf e_b)
+\omega_a\omega_b(e_{ai}e_{bj}+e_{bi}e_{aj}).
\]
A contribuição cúbica com três pernas distintas é obtida somando as três escolhas da perna que ocupa \(A\):
\[
V_3(a,b,c)=\frac{2}{\Lambda_{\rm EFT}^4Z^{3/2}}
\sum_{\rm cyc}\left[
c_1\operatorname{Tr}A_a\operatorname{Tr}D_{bc}
+c_2\operatorname{Tr}(A_aD_{bc})
\right].
\]
O vértice de contato é
\[
V_4=\frac{2}{\Lambda_{\rm EFT}^4Z^2}
\sum_{(ab)(cd)}
\left[c_1\operatorname{Tr}D_{ab}\operatorname{Tr}D_{cd}
+c_2\operatorname{Tr}(D_{ab}D_{cd})\right],
\]
com as três partições distintas dos quatro estados externos.

O propagador interno é decomposto em
\[
G_{ij}(\Omega,\mathbf Q)=
\frac{P^L_{ij}}{\Omega^2-c_L^2Q^2}
+\frac{P^T_{ij}}{\Omega^2-c_T^2Q^2}.
\]
Com vértices \(iV_3\), a convenção de amplitude usada é
\[
\mathcal M_{\rm troca}=-\frac{V_{3,L}V_{3,R}}{\Omega^2-c_L^2Q^2}
-\frac{V_{3,L}^{T}V_{3,R}^{T}}{\Omega^2-c_T^2Q^2}.
\]
O sinal negativo vem de \(iV_L\,iG\,iV_R=-i(V_LV_R)/D\). Essa convenção é explicitada para evitar confusão entre o produto das correntes e a amplitude física.

## 4. Resultado do contato

A soma das três partições quárticas dá
\[
\boxed{\mathcal M_{\rm contato}^{LL\to LL}
=\frac{1496}{6075}\frac{k^4}{b}
\simeq0.2462551440\frac{k^4}{b}.}
\]

## 5. Canais de troca

No canal \(s\), \(\mathbf Q_s=0\). A perna interna não possui derivada espacial, de modo que o vértice cúbico se anula:
\[
\mathcal M_s=0.
\]

Nos canais \(t,u\), \(\Omega=0\), \(Q^2=2k^2\). A corrente interna é puramente longitudinal para essa geometria; suas projeções transversais, tanto no plano como na direção \(z\), anulam-se. Em cada canal:
\[
V_{3,L}^{(1)}=\frac{112\sqrt5}{2025}i\sqrt{\frac{k^4}{b}},
\qquad
V_{3,L}^{(2)}=-\frac{112\sqrt5}{2025}i\sqrt{\frac{k^4}{b}},
\]
quando os fatores dimensionais são restaurados, isto é, cada vértice escala como \(k^3/\sqrt b\). O denominador longitudinal é
\[
D_L=-\frac{26}{15}k^2.
\]
Logo:
\[
\boxed{
\mathcal M_t=\mathcal M_u
=\frac{6272}{710775}\frac{k^4}{b}
\simeq0.0088241708\frac{k^4}{b}.
}
\]
A troca total é
\[
\boxed{
\mathcal M_{\rm troca}
=\frac{12544}{710775}\frac{k^4}{b}
\simeq0.0176483416\frac{k^4}{b}.
}
\]

## 6. Amplitude árvore \(LL\to LL\)

Somando contato e trocas:
\[
\boxed{
\mathcal M_{LL\to LL}^{\rm árvore}(90^\circ)
=\frac{187576}{710775}\frac{k^4}{b}
\simeq0.2639034856\frac{k^4}{b}.
}
\]
As trocas aumentam o contato em aproximadamente \(7.166\%\) nesta configuração.

Comparação com o canal \(TT\to TT\) da etapa 47/48:
\[
\mathcal M_{TT\to TT}(90^\circ)
\simeq0.8564611\frac{k^4}{b},
\]
\[
\mathcal M_{LL\to LL}(90^\circ)
\simeq0.2639035\frac{k^4}{b}.
\]
A entrada transversal é cerca de 3,245 vezes maior que a longitudinal neste ângulo e benchmark. Isso **não** determina o maior autovalor da matriz de canais: ainda faltam conversões \(TT\leftrightarrow LL\), estados transversais com as duas polarizações, ângulos gerais e normalização de fluxo.

## 7. Classificação

**Derivado no truncamento local e na cinemática especificada:** contato, trocas \(s,t,u\) e amplitude árvore \(LL\to LL\) a \(90^\circ\), com decomposição longitudinal/transversal do propagador.

**Verificado:** identidades racionais e contrações matriciais por script SymPy.

**Não demonstrado:** amplitude angular \(LL\to LL\), canais mistos, matriz completa de polarizações, ondas parciais com velocidades distintas, unitariedade perturbativa, cutoff físico ou estabilidade cosmológica acoplada à gravidade.

## 8. Próxima etapa

Calcular \(TT\to LL\) e \(LL\to TT\) para a mesma cinemática. A reciprocidade deve ser verificada com convenções de estado consistentes. Depois, construir a matriz de canais e incluir os fatores de fluxo/densidade de estados antes de extrair autovalores.
