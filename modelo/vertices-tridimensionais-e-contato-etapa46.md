# Vértices tridimensionais e contribuição de contato — etapa 46

## 1. Objetivo e regime

Prosseguimos a auditoria da EFT local
\[
F(B)=-\frac12 I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2
+\frac{c_2}{\Lambda_{\rm EFT}^4}I_2,
\quad I_1=\operatorname{Tr}B,\quad I_2=\operatorname{Tr}(B^2),
\]
em referencial ortonormal, congelando o fundo durante o espalhamento e desprezando a gravidade dinâmica. O fundo é \(B_0=b\mathbf1\), com \(b=q_{\rm phys}^2\).

Esta etapa deriva os vértices locais completos até quarta ordem e calcula uma contribuição de contato \(2\to2\) não colinear. **Não** soma ainda os diagramas de troca, portanto não fornece a amplitude física total nem uma cota de unitariedade.

## 2. Expansão matricial em três dimensões

Para \(\chi^I=q_{\rm phys}x^I+\pi^I\), definimos
\[
(A)_{IJ}=q_{\rm phys}(\partial_I\pi_J+\partial_J\pi_I),
\]
\[
(D)_{IJ}=\partial_\ell\pi_I\partial_\ell\pi_J
-\dot\pi_I\dot\pi_J,
\qquad B=b\mathbf1+A+D.
\]
Como \(F\) é quadrática em \(B\), a expansão termina exatamente em quarta ordem nas flutuações de primeira derivada:
\[
\mathcal L_2=f\operatorname{Tr}D+
\frac{c_1}{\Lambda_{\rm EFT}^4}(\operatorname{Tr}A)^2+
\frac{c_2}{\Lambda_{\rm EFT}^4}\operatorname{Tr}(A^2),
\]
\[
\boxed{\mathcal L_3=
\frac{2c_1}{\Lambda_{\rm EFT}^4}\operatorname{Tr}A\operatorname{Tr}D+
\frac{2c_2}{\Lambda_{\rm EFT}^4}\operatorname{Tr}(AD),}
\]
\[
\boxed{\mathcal L_4=
\frac{c_1}{\Lambda_{\rm EFT}^4}(\operatorname{Tr}D)^2+
\frac{c_2}{\Lambda_{\rm EFT}^4}\operatorname{Tr}(D^2).}
\]
Aqui
\[
f=-\frac12+\frac{(6c_1+2c_2)b}{\Lambda_{\rm EFT}^4}.
\]
Para \(f<0\), a normalização comum dos três modos no fundo isotrópico é
\[
\pi_{c,I}=\sqrt Z\,\pi_I,\qquad Z=-2f>0.
\]
Assim, os vértices cúbicos são divididos por \(Z^{3/2}\) e o vértice quártico por \(Z^2\).

## 3. Propagadores longitudinais e transversais

A ação quadrática canônica no limite local é
\[
\mathcal L_2=\frac12\dot\pi_{c,I}^2
-\frac12c_T^2(\partial_i\pi_c^T)^2
-\frac12c_L^2(\partial_i\pi_c^L)^2,
\]
com
\[
c_T^2=1+\frac{2c_2b}{f\Lambda_{\rm EFT}^4},\qquad
c_L^2=1+\frac{4(c_1+c_2)b}{f\Lambda_{\rm EFT}^4}.
\]
Em espaço de momentos, os propagadores livres são
\[
G_{IJ}(\omega,\mathbf k)=
\frac{iP^T_{IJ}}{\omega^2-c_T^2k^2+i0}
+\frac{iP^L_{IJ}}{\omega^2-c_L^2k^2+i0},
\]
\[
P^L_{IJ}=\hat k_I\hat k_J,\qquad
P^T_{IJ}=\delta_{IJ}-\hat k_I\hat k_J.
\]
Logo, qualquer amplitude de troca precisa somar os dois canais projetados, com polos diferentes. Não se pode usar um único propagador escalar para os três deslocamentos.

## 4. Vértices em espaço de momentos

Adotamos ondas \(e^{-i\omega t+i\mathbf k\cdot\mathbf x}\), todas as pernas entrando no vértice. Para uma perna \(a\), com polarização interna \(e_a^I\), definimos
\[
(A_a)_{IJ}=iq_{\rm phys}(k_{aI}e_{aJ}+k_{aJ}e_{aI}).
\]
Para um par de pernas \(b,c\), a contribuição bilinear em \(D\) é
\[
(D_{bc})_{IJ}=s_{bc}(e_{bI}e_{cJ}+e_{cI}e_{bJ}),
\quad s_{bc}=\omega_b\omega_c-\mathbf k_b\cdot\mathbf k_c.
\]
O vértice cúbico, antes do fator global \(i\) da regra de Feynman, é o coeficiente
\[
V_3(a,b,c)=\frac{2}{\Lambda_{\rm EFT}^4Z^{3/2}}
\sum_{\rm cyc}\left[
c_1\operatorname{Tr}(A_a)\operatorname{Tr}(D_{bc})
+c_2\operatorname{Tr}(A_aD_{bc})
\right].
\]
Esta expressão especifica o vértice para polarizações arbitrárias e permite construir os canais de troca \(s,t,u\) com os projetores acima.

Para quatro pernas, o vértice de contato é
\[
V_4(1,2,3,4)=\frac{2}{\Lambda_{\rm EFT}^4Z^2}
\sum_{(ab)(cd)}
\left[
c_1\operatorname{Tr}(D_{ab})\operatorname{Tr}(D_{cd})
+c_2\operatorname{Tr}(D_{ab}D_{cd})
\right],
\]
onde a soma percorre as três partições não ordenadas
\((12)(34),(13)(24),(14)(23)\). O fator 2 vem das duas ordens de cada par no produto quadrático. A contribuição de contato à amplitude amputada é \(V_4\); a regra de Feynman inclui o fator global \(i\), conforme a convenção adotada.

## 5. Exemplo não colinear: quatro fônons transversais

Escolhemos o segundo ponto:
\[
c_1=\\frac12,\\quad c_2=1,\quad \Lambda_{\rm EFT}^4=100b,\quad
f=-\frac9{20},\quad Z=\frac9{10}.
\]
As velocidades são
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15}.
\]
Considere espalhamento no centro de massa, no plano \(xy\), com ângulo de \(90^\circ\):
\[
\mathbf k_1=(k,0,0),\quad \mathbf k_2=(-k,0,0),
\]
\[
\mathbf k_3=(0,k,0),\quad \mathbf k_4=(0,-k,0),
\]
com pernas 1 e 2 entrando, 3 e 4 saindo. Todas as polarizações são \(\mathbf e_a=\hat z\), portanto transversais às respectivas direções de propagação. As energias físicas externas são \(\omega=c_Tk\).

Para essas polarizações,
\[
D_{ab}=2s_{ab}\,\hat z\hat z^T,
\quad \operatorname{Tr}D_{ab}=2s_{ab},
\quad \operatorname{Tr}(D_{ab}D_{cd})=4s_{ab}s_{cd}.
\]
A soma dos três pareamentos resulta em
\[
\sum_{(ab)(cd)}s_{ab}s_{cd}
=k^4[(1+c_T^2)^2+2c_T^4].
\]
Portanto, a contribuição de contato é
\[
\boxed{
V_{4,TT\to TT}^{\rm contato}
=\frac{8(c_1+c_2)}{\Lambda_{\rm EFT}^4Z^2}
k^4[(1+c_T^2)^2+2c_T^4].
}
\]
No ponto escolhido:
\[
\boxed{
V_{4,TT\to TT}^{\rm contato}
=\frac{15256}{18225}\frac{k^4}{b}
\simeq0.837092\frac{k^4}{b}.
}
\]
O ângulo de espalhamento é \(90^\circ\), portanto o processo é não colinear. O resultado é somente o termo de contato.

## 6. O que falta antes de uma conclusão de unitariedade

A amplitude total exige somar
\[
\mathcal M=\mathcal M_{\rm contato}
+\mathcal M_s^{(L)}+\mathcal M_s^{(T)}
+\mathcal M_t^{(L)}+\mathcal M_t^{(T)}
+\mathcal M_u^{(L)}+\mathcal M_u^{(T)},
\]
com os vértices cúbicos \(V_3\), propagadores projetados e as cinemáticas consistentes com as velocidades \(c_L,c_T\). Os canais de troca podem interferir construtivamente ou destrutivamente com o contato. O valor \(1.11612\,k^4/b\) não é a amplitude completa.

Também permanecem fora deste cálculo: expansão do fundo durante o espalhamento, perturbações métricas, operadores de derivadas superiores, loops e análise de ondas parciais em um meio com velocidades distintas.

## 7. Conclusão classificada

**Derivado:** vértices locais completos \(3D\) até quarta ordem, projetores e propagadores longitudinais/transversais, e contribuição de contato para um canal transversal não colinear.

**Não demonstrado:** amplitude total \(2\to2\), cancelamentos entre contato e troca, escala rigorosa de unitariedade, nem validade UV da EFT.

**Próxima etapa:** calcular explicitamente os canais de troca para o mesmo processo \(TT\to TT\), somar à contribuição de contato e só então estudar a dependência angular e a escala de perda de perturbatividade.
