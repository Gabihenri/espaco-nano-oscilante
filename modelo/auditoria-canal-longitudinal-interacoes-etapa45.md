# Auditoria da etapa 44: coeficiente cúbico longitudinal

**Etapa 45 — correção do envelope cúbico e derivação exata de um canal longitudinal.**

## 1. Redução a um deslocamento longitudinal unidimensional

Considere, no referencial local, apenas
\[
\chi^1=q_{\rm phys}x+\pi(t,x),\qquad
\chi^2=q_{\rm phys}y,\qquad
\chi^3=q_{\rm phys}z.
\]
Com assinatura \((-+++ )\), a matriz \(B^{IJ}\) é diagonal e
\[
B^{11}=b+\delta,\quad B^{22}=B^{33}=b,
\qquad
\delta=2q_{\rm phys}\partial_x\pi
+(\partial_x\pi)^2-\dot\pi^2.
\]
Logo
\[
I_1=3b+\delta,\qquad
I_2=3b^2+2b\delta+\delta^2.
\]
Para
\[
F=-\frac12I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2
+\frac{c_2}{\Lambda_{\rm EFT}^4}I_2,
\]
a dependência em \(\delta\) é exatamente
\[
F-F_0=f\delta+C\delta^2,
\quad
f=-\frac12+\frac{(6c_1+2c_2)b}{\Lambda_{\rm EFT}^4},
\quad
C=\frac{c_1+c_2}{\Lambda_{\rm EFT}^4}.
\]
O termo linear em \(\partial_x\pi\) é uma derivada total. Assim, até quarta ordem:
\[
\begin{aligned}
\mathcal L_2&=-f\dot\pi^2+(f+4Cb)(\partial_x\pi)^2,\\
\mathcal L_3&=4Cq_{\rm phys}\partial_x\pi
[(\partial_x\pi)^2-\dot\pi^2],\\
\mathcal L_4&=C[(\partial_x\pi)^2-\dot\pi^2]^2.
\end{aligned}
\]
Este resultado é exato para o subsector restrito descrito, não uma aproximação de amplitudes tridimensionais.

## 2. Normalização canônica e coeficientes

Para \(f<0\), defina
\[
Z=-2f>0,\qquad \pi_c=\sqrt Z\,\pi.
\]
Então
\[
\boxed{
\mathcal L_2=\frac12\dot\pi_c^2
-\frac12c_L^2(\partial_x\pi_c)^2,
\quad c_L^2=\frac{f+4Cb}{f}.
}
\]
As interações ficam
\[
\boxed{
\mathcal L_3=g_3\partial_x\pi_c
[(\partial_x\pi_c)^2-\dot\pi_c^2],
\quad
g_3=\frac{4Cq_{\rm phys}}{Z^{3/2}},
}
\]
\[
\boxed{
\mathcal L_4=g_4[(\partial_x\pi_c)^2-\dot\pi_c^2]^2,
\quad
g_4=\frac{C}{Z^2}.
}
\]

## 3. Correção de parâmetros e coeficientes no segundo ponto

O ponto \(x=1/200,\ y=1/100\), com
\[
x=c_1b/\Lambda_{\rm EFT}^4,\qquad
y=c_2b/\Lambda_{\rm EFT}^4,
\]
exige \(c_1=1/2,\ c_2=1\) quando
\(\Lambda_{\rm EFT}^4=100b\). A escolha anterior \(c_1=c_2=1\) era inconsistente com \(x\ne y\). Mantemos o ponto original e corrigimos os coeficientes.

Assim
\[
C=\frac{c_1+c_2}{\Lambda_{\rm EFT}^4}
=\frac{3}{200b},\qquad
f=-\frac9{20},\quad Z=\frac9{10}.
\]
No canal longitudinal unidimensional:
\[
g_3=\frac{4Cq_{\rm phys}}{Z^{3/2}}
=\frac{\sqrt{10}}{45}b^{-1/2},
\qquad
g_4=\frac{C}{Z^2}=\frac1{54}b^{-1}.
\]
As escalas do canal restrito são
\[
\boxed{\Lambda_{3,L}\simeq3.77230b^{1/4},\qquad
\Lambda_{4,L}=54^{1/4}b^{1/4}\simeq2.71081b^{1/4}.}
\]
Essas escalas específicas do subsector 1D não são amplitudes \(2\to2\) nem cotas de unitariedade. O envelope geral conservador da etapa 44 é menor que a escala quártica deste canal particular, como esperado para um limite superior de coeficientes.

## 4. Relação com espalhamento

A subseção unidimensional tem dispersão linear \(\omega=c_L|k|\). Em uma dimensão espacial, conservação simultânea de energia e momento restringe o espalhamento elástico de partículas sem massa a permutações dos momentos externos (fora dos casos degenerados de momento nulo). Os canais de troca também podem conter denominadores colineares/forward que exigem tratamento cuidadoso.

Portanto, os coeficientes \(g_3,g_4\) e suas escalas são resultados de normalização e power counting do canal restrito; **não** constituem ainda uma amplitude \(2\to2\) genérica nem uma cota de unitariedade parcial. Para isso, é necessário manter os três componentes espaciais, usar propagadores longitudinais/transversais com suas velocidades distintas, somar contato e troca e analisar os canais angulares em três dimensões.

## 5. Conclusão classificada

**Derivado exatamente:** ação quadrática, cúbica e quártica do subsector longitudinal unidimensional; normalização canônica; coeficientes de interação para o segundo ponto.

**Corrigido:** estimativa cúbica da etapa 44. A escala quártica estimada é maior que o envelope conservador geral, de modo que o valor provisório \(2.71081b^{1/4}\) não muda neste teste.

**Ainda não demonstrado:** amplitude tridimensional \(2\to2\), unitariedade parcial, cutoff físico completo e comparação definitiva com a instabilidade gravitacional reduzida.

## 6. Próxima etapa

Construir as regras de vértice em três dimensões para os campos vetoriais \(\pi_i\), decompor os propagadores em projetores longitudinal e transversal e calcular pelo menos um canal \(2\to2\) não colinear, incluindo contato e trocas. Não usar o subsector 1D como substituto dessa análise.
