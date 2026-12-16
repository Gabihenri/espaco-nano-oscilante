# Auditoria da dependência em polarização TT — Etapa 255

## 1. Objetivo

A Etapa 254 avaliou a Hessiana truncada na polarização \(+\) e na tríade planar de \(90^\circ\). Antes de ampliar a varredura numérica, esta etapa isola uma questão geométrica: como o canal \(hQQ\) depende da segunda polarização tensorial independente?

Usamos as definições de \(m,g_1,g_2,b\) da Etapa 245 e recalculamos suas contrações para as tríades \(90^\circ\) e \(45^\circ\), mantendo os dois ordenamentos dos slots.

## 2. Geometrias e polarizações

Para \(90^\circ\):
\[
p=(2,0,0),\quad q=(0,1,0),\quad g=p+q=(2,1,0).
\]
Para \(45^\circ\):
\[
p=(2,0,0),\quad q=(1,1,0),\quad g=(3,1,0).
\]
Em ambas, os momentos estão no plano \(xy\). Definimos
\[
u=\frac{(-g_y,g_x,0)}{|g|},\qquad v=(0,0,1),
\]
\[
e^+=\frac{u\otimes u-v\otimes v}{\sqrt2},\qquad
e^\times=\frac{u\otimes v+v\otimes u}{\sqrt2}.
\]
As duas polarizações satisfazem \(e_{ij}e_{ij}=1\), \(g_i e_{ij}=0\) e \(e_{ii}=0\).

## 3. Resultado geométrico

O verificador recompõe, diretamente das contrações matriciais da Etapa 245:
\[
m_{rs}=-\frac{a\dot{\bar\phi}}2e_{ij}r_is_j,
\]
\[
g_{1,rs}=\frac{2a^3H}{\kappa}\operatorname{tr}\widehat R,
\]
\[
g_{2,rs}=\frac{a^3}{\kappa}
\left[\operatorname{tr}(S_0\widehat R)
-\operatorname{tr}S_0\operatorname{tr}\widehat R\right],
\quad
b_{rs}=-\frac{a}{4\kappa}e_{ij}s_is_j.
\]

Para a polarização \(+\), recuperam-se os resultados da Etapa 245:
\[
m_{pq}^{90}=\frac{2a\dot{\bar\phi}}{5\sqrt2},\quad
b_{pq}^{90}=-\frac{a}{5\sqrt2\kappa},\quad
g_{1,pq}^{90}=-\frac{2\sqrt2Ha}{5\kappa},
\]
\[
m_{pq}^{45}=\frac{a\dot{\bar\phi}}{5\sqrt2},\quad
b_{pq}^{45}=-\frac{a}{10\sqrt2\kappa},\quad
g_{1,pq}^{45}=-\frac{\sqrt2Ha}{5\kappa}.
\]
Os coeficientes \(g_2\) são preservados separadamente para cada ordenamento e são impressos em forma exata pelo verificador; não se substitui a soma ordenada por um único canal duplicado.

Para a polarização \(\times\), o verificador encontra:
\[
\boxed{m_{rs}=g_{1,rs}=g_{2,rs}=b_{rs}=0}
\]
em ambos os ordenamentos e para as duas geometrias planares.

## 4. Razão geométrica do desacoplamento cruzado

Como \(r,s,g\) pertencem ao plano \(xy\), a polarização \(e^\times\) tem apenas componentes com um índice no plano e outro na direção \(z\). Logo:
\[
e^\times_{ij}r_is_j=0,\qquad
e^\times_{ij}s_is_j=0.
\]
A estrutura \(\widehat R(g,s)\) gerada por \(e^\times\) também tem apenas componentes mistas plano–\(z\). Como \(S_0(r)=r_ir_j/a^2\) é inteiramente planar:
\[
\operatorname{tr}\widehat R=0,\qquad
\operatorname{tr}(S_0\widehat R)=0.
\]
Daí seguem \(m=g_1=g_2=b=0\). Isso é um resultado de seleção geométrica para estes momentos planares e esta polarização, não uma afirmação de desacoplamento tensor–escalar em geometrias tridimensionais genéricas.

## 5. Consequência para a Hessiana

No canal \(\times\), a contribuição \(hQQ\) à Hessiana reduzida desta tríade é nula. O modo tensorial cruzado conserva apenas seu termo cinético livre:
\[
W_{\times\times}^{(2)}=\frac{a^3}{16\kappa}
\]
na normalização da Etapa 252, sem elementos mistos com \(\dot Q_p,\dot Q_q\) neste truncamento.

Isso não significa que a polarização \(+\) e a polarização \(\times\) sejam equivalentes em uma configuração geral. Significa que, para uma tríade confinada a um plano, o acoplamento ao canal \(hQQ\) seleciona a polarização \(+\) alinhada ao plano.

## 6. Classificação

**Demonstrado simbolicamente:** normalização TT das duas polarizações; recuperação dos coeficientes \(m,b,g_1\) publicados na Etapa 245 para \(+\); anulação dos quatro coeficientes do canal \(\times\) nas duas tríades; manutenção dos ordenamentos.

**Não demonstrado:** Hessiana numérica completa para a tríade de \(45^\circ\); positividade para momentos não planares; mistura entre polarizações em fundos anisotrópicos; estabilidade não linear ou positividade global; soma da rede de Fourier.

## 7. Reprodução

\`python verificadores/auditoria-polarizacao-TT-etapa255.py\`.
