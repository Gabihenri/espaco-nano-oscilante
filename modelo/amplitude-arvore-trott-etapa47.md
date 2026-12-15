# Trocas longitudinais e amplitude total no canal \(TT\to TT\) — etapa 47

## 1. Escopo e convenções

Usamos a EFT local
\[
F=-\frac12 I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2+
\frac{c_2}{\Lambda_{\rm EFT}^4}I_2,
\]
no referencial ortonormal, com fundo \(B_0=b\mathbf1\), e os parâmetros consistentes do benchmark:
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=-2f=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15}.
\]
A gravidade dinâmica, a expansão cosmológica durante o espalhamento, loops e operadores de derivadas superiores continuam desligados. Todas as pernas são tomadas entrando nos vértices; pernas físicas de saída recebem quadrimomento invertido.

A etapa calcula os diagramas árvore de troca para o mesmo processo transversal não colinear da etapa 46 e soma a contribuição de contato. O resultado é uma amplitude árvore neste canal e nesta cinemática, não uma análise completa de unitariedade.

## 2. Corrente cúbica para duas pernas externas transversais

As pernas externas têm polarização \(\mathbf e=\hat z\) e momentos no plano \(xy\). Para o par externo \(a,b\),
\[
D_{ab}=s_{ab}(\hat z\hat z^T+\hat z\hat z^T)
=2s_{ab}\hat z\hat z^T,\qquad
s_{ab}=\omega_a\omega_b-\mathbf k_a\cdot\mathbf k_b.
\]
Uma perna interna de momento espacial \(\mathbf Q\) e polarização \(e_I\) contribui por
\[
(A_Q)_{IJ}=iq_{\rm phys}(Q_Ie_J+Q_Je_I).
\]
Como \(Q_z=0\),
\[
\operatorname{Tr}(A_QD_{ab})=0.
\]
Portanto, o termo proporcional a \(c_2\) não contribui para esse vértice. Já
\[
\operatorname{Tr}A_Q=2iq_{\rm phys}\,\mathbf Q\cdot\mathbf e,
\qquad \operatorname{Tr}D_{ab}=2s_{ab}.
\]
O vértice cúbico reduz-se à corrente
\[
J_I(a,b;\mathbf Q)=
\frac{8i c_1q_{\rm phys}}{\Lambda_{\rm EFT}^4Z^{3/2}}\,
s_{ab}Q_I.
\]
Ela é puramente longitudinal:
\[
P^T_{IJ}(\mathbf Q)J_J=0,\qquad
P^L_{IJ}(\mathbf Q)J_J=J_I.
\]
Assim, **não há troca transversal** nesse processo específico. Isso é uma seleção de polarização/geométrica deste canal, não uma ausência geral de propagação ou acoplamento dos modos transversais.

## 3. Cinemática e canais

Mantemos a cinemática da etapa 46:
\[
\mathbf k_1=(k,0,0),\quad \mathbf k_2=(-k,0,0),
\]
\[
\mathbf k_3=(0,k,0),\quad \mathbf k_4=(0,-k,0),
\]
com polarizações \(\hat z\), energias físicas \(\omega=c_Tk\), e pernas 1,2 entrando; 3,4 saindo.

Em convenção de todas as pernas entrando:
\[
p_1=(\omega,\mathbf k_1),\quad
p_2=(\omega,\mathbf k_2),\quad
p_3=(-\omega,-\mathbf k_3),\quad
p_4=(-\omega,-\mathbf k_4).
\]

### Canal \(s\)

O momento espacial interno é \(\mathbf Q_s=\mathbf k_1+\mathbf k_2=0\). A corrente é proporcional a \(Q_{s,I}\), portanto se anula. O limite \(Q_s=0\) não deve ser tratado usando um projetor longitudinal unitário; o acoplamento ao modo interno é nulo antes dessa decomposição:
\[
\mathcal M_s=0.
\]

### Canais \(t\) e \(u\)

Para cada canal cruzado:
\[
Q^2=|\mathbf Q|^2=2k^2,\quad \Omega=0,\quad
s_{ab}=s_{cd}=-c_T^2k^2.
\]
O denominador longitudinal é
\[
D_L=\Omega^2-c_L^2Q^2=-2c_L^2k^2.
\]
Com as regras de Feynman obtidas da ação (cada vértice é \(i\) vezes o coeficiente da ação e o propagador é \(iP_L/D_L\)), o diagrama de troca para cada canal cruzado resulta
\[
\mathcal M_{t}=\mathcal M_u
=-\frac{64c_1^2b\,Q^2s_{ab}s_{cd}}
{\Lambda_{\rm EFT}^8Z^3D_L}.
\]
Como \(D_L<0\), as duas contribuições são positivas:
\[
\boxed{
\mathcal M_t=\mathcal M_u
=\frac{64c_1^2b\,c_T^4}{\Lambda_{\rm EFT}^8Z^3c_L^2}k^4.
}
\]
Aqui \(\Lambda_{\rm EFT}^8=(\Lambda_{\rm EFT}^4)^2\). O sinal foi mantido explicitamente para distinguir o sinal do denominador do sinal das duas derivadas espaciais nos vértices.

Substituindo os parâmetros do benchmark:
\[
\boxed{
\mathcal M_t=\mathcal M_u
=\frac{14792}{6396975}\frac{k^4}{b}
\simeq0.00231234294\frac{k^4}{b}.
}
\]
Logo
\[
\boxed{
\mathcal M_{\rm troca}
=\mathcal M_t+\mathcal M_u
=\frac{29584}{6396975}\frac{k^4}{b}
\simeq0.00462468589\frac{k^4}{b}.
}
\]

## 4. Amplitude árvore total no canal escolhido

Da etapa 46, a contribuição de contato é
\[
\mathcal M_{\rm contato}
=\frac{15256}{18225}\frac{k^4}{b}
\simeq0.83709190672\frac{k^4}{b}.
\]
Somando contato e trocas:
\[
\boxed{
\mathcal M_{TT\to TT}^{\rm árvore}(90^\circ)
=\left(\frac{15256}{18225}
+\frac{29584}{6396975}\right)\frac{k^4}{b}
=\frac{1076888}{1279395}\frac{k^4}{b}
}
\]
\[
\boxed{
\mathcal M_{TT\to TT}^{\rm árvore}(90^\circ)
\simeq0.84171659261\frac{k^4}{b}.
}
\]
Neste canal, as trocas aumentam a contribuição de contato em aproximadamente \(0.5525\%\). Não ocorre cancelamento relevante.

## 5. Interpretação e limites

**Demonstrado dentro do cálculo árvore local:** para as polarizações \(TT\to TT\) escolhidas, o vértice cúbico acopla o par externo apenas ao modo longitudinal interno; o canal \(s\) zera por momento espacial interno nulo; \(t\) e \(u\) são não nulos e positivos; a soma com o contato fornece a amplitude acima.

**Não demonstrado:** amplitude para polarizações gerais, ângulo arbitrário, canais externos longitudinais ou mistos; ondas parciais com normalização apropriada ao meio de velocidades distintas; loops, correções gravitacionais, unitariedade completa ou cutoff UV.

O resultado \(90^\circ\) é um valor pontual da amplitude. Não é suficiente para estabelecer a escala de perda de unitariedade: é necessário construir a amplitude angular completa, tratar a cinemática anisotrópica do meio e aplicar a condição correta sobre os autovalores da matriz de espalhamento.

## 6. Próxima etapa

Derivar \(\mathcal M(\theta)\) para \(TT\to TT\) com polarizações definidas continuamente no plano de espalhamento, verificar as contribuições \(s,t,u\) e estudar a decomposição angular apropriada. Em paralelo, calcular canais longitudinais e mistos para identificar o maior autovalor de interação. Não converter o valor pontual de \(90^\circ\) em cutoff de unitariedade.
