# Acoplamento ADM escalar para tríades não colineares — Etapa 198

**Data:** 15/12/2026  
**Modelo:** relatividade geral plana + escalar canônico, gauge espacialmente plana.  
**Truncagem:** campos independentes de $z$, em uma caixa periódica bidimensional; é um setor planar de um espaço 3D, não uma simulação 3D completa.

## 1. Pergunta e motivação

A Etapa 197 examinou uma tríade colinear em 1D, onde
\[
A_\chi=(\partial_i\partial_j\chi)^2-(\partial^2\chi)^2
\]
se anula identicamente. Nesta etapa mantemos a ação cúbica escalar ADM da Etapa 196, mas permitimos vetores de onda não colineares no plano $(x,y)$. Isso testa explicitamente o termo quadrático do Hessiano do shift e a dependência angular do acoplamento.

A auditoria bibliográfica confirma que a decomposição escalar-vetorial-tensorial em segunda ordem e as fontes quadráticas entre modos são temas estabelecidos. Clarkson e Osano (2011) discutem a extração local dos setores SVT em ordens superiores; a revisão de Nakamura (2010) apresenta a estrutura gauge-invariante de segunda ordem. Esses trabalhos orientam o escopo, sem implicar novidade para este cálculo. A literatura recente sobre ondas gravitacionais induzidas por escalares também destaca que a equação tensorial exige o vértice cúbico com um tensor e dois escalares; esse vértice não está contido na ação puramente escalar usada aqui.

## 2. Geometria e tríades

A caixa tem lado $2\pi$, com malha $24\times24$ e derivadas espectrais. Testamos:
\[
\begin{array}{c|c|c|c}
\theta & \mathbf k_1 & \mathbf k_2 & \mathbf k_3=\mathbf k_1+\mathbf k_2\\
\hline
90^\circ &(2,0)&(0,1)&(2,1)\\
45^\circ &(2,0)&(1,1)&(3,1)
\end{array}
\]
Os módulos dos vetores são usados na equação linear temporal dos modos-pais e do modo de saída. Cada modo-pai começa em $t=-3$ com amplitude $10^{-3}$ e velocidade inicial nula. São dados clássicos de teste, não um estado quântico.

## 3. Ação cúbica e shift

Usamos as restrições lineares da Etapa 196:
\[
\alpha_1=\frac{\kappa\dot{\bar\phi}}{2H}Q,\qquad
\partial^2\chi_1=-\frac{\kappa a^2}{2H}
(\dot{\bar\phi}\dot Q+V_\phi Q+2V\alpha_1).
\]
A inversão espectral do Laplaciano fixa o modo homogêneo de $\chi_1$ em zero. O termo de Hessiano é calculado por
\[
A_\chi=\sum_{i,j=x,y}(\partial_i\partial_j\chi_1)^2
-(\partial_x^2\chi_1+\partial_y^2\chi_1)^2.
\]
Para ondas colineares esse termo se anula; para a tríade não colinear ele contribui.

A fonte projetada no modo $\mathbf k_3$ é obtida variando a ação cúbica em relação à amplitude de prova $C_3$ e à sua velocidade:
\[
\mathcal E_3=
\frac{d}{dt}\frac{\partial\langle L^{(3)}\rangle}{\partial\dot C_3}
-\frac{\partial\langle L^{(3)}\rangle}{\partial C_3}
\bigg|_{C_3=\dot C_3=0}.
\]
A resposta é integrada pela equação linear forçada:
\[
\ddot Q^{(2)}_{\mathbf k_3}+3H\dot Q^{(2)}_{\mathbf k_3}
+\left(\frac{|\mathbf k_3|^2}{a^2}+M_Q^2\right)Q^{(2)}_{\mathbf k_3}
=-\frac{2\mathcal E_3}{a^3}.
\]
O fator 2 decorre da normalização espacial de $\cos^2(\mathbf k_3\cdot\mathbf x)$.

## 4. Resultados normalizados

Para $H_c=.3$, $H_0=.2$, $T=\kappa=a_0=1$, amplitude inicial $10^{-3}$ e passo $0.02$:

| Ângulo | Pico de $\mathcal E_3$ | Potencial | Termo $A_\chi$ | Demais termos ADM |
|---:|---:|---:|---:|---:|
| $90^\circ$ | $+2.16251\,10^{-7}$ | $+7.72232\,10^{-8}$ | $-2.12886\,10^{-8}$ | $+1.60316\,10^{-7}$ |
| $45^\circ$ | $-3.03139\,10^{-7}$ | $-5.34773\,10^{-8}$ | $+1.46077\,10^{-8}$ | $-2.64270\,10^{-7}$ |

Os componentes são avaliados no instante do pico do módulo da fonte total, respectivamente $t\approx-0.84$ e $t\approx-0.64$. Não se deve interpretar cada componente como fração positiva: há sinais e cancelamentos.

As respostas máximas foram:
\[
\max|Q^{(2)}_{\mathbf k_3}|=
\begin{cases}
2.18484\,10^{-7},&90^\circ,\\
1.56493\,10^{-7},&45^\circ.
\end{cases}
\]
As razões em relação à maior amplitude dos modos-pais foram $2.18484\,10^{-4}$ e $1.56493\,10^{-4}$.

Ao reduzir o passo de $0.02$ para $0.01$ na configuração de $90^\circ$, a diferença relativa foi aproximadamente $1.71\,10^{-4}$ para o pico da fonte e $8.84\,10^{-4}$ para a resposta máxima.

## 5. O que foi verificado

1. Inversão espectral do Laplaciano e remoção do modo homogêneo.
2. Anulação do termo $A_\chi$ para uma configuração colinear de controle.
3. Contribuição não nula de $A_\chi$ na configuração não colinear.
4. Projeção analítica do vértice $V'''Q^3$.
5. Dependência da fonte com o ângulo entre os modos.
6. Resposta finita e convergência temporal.

## 6. Interpretação e limites

**Resultado demonstrado nesta truncagem:** a fonte escalar calculada a partir da ação ADM depende da geometria da tríade; o termo de Hessiano do shift, ausente em 1D, é não nulo para modos não colineares. Os valores de fonte e resposta diferem entre $45^\circ$ e $90^\circ$.

**Não demonstrado:** geração de modos vetoriais ou tensoriais, pois a métrica foi mantida no setor escalar e não incluímos os vértices $QQh_{ij}$ nem as equações vetoriais de segunda ordem. Também não foi feita uma simulação tridimensional geral, backreaction, bispectro quântico ou identificação de escala física/nanométrica.

A próxima etapa deverá derivar o setor misto tensor-escalar-escalar e projetar a fonte transversal e sem traço. Só então será possível testar a geração tensorial em vez de inferi-la a partir do setor escalar.

## 7. Reprodução

\`python verificadores/acoplamento-adm-nao-colinear-etapa198.py\`
