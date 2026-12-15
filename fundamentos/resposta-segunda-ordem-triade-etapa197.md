# Fonte de segunda ordem em uma tríade de Fourier — Etapa 197

**Data:** 15/12/2026  
**Modelo:** GR plana + escalar canônico, setor escalar em gauge espacialmente plana.  
**Escopo:** experimento clássico determinístico em uma dimensão espacial periódica.

## 1. Objetivo e cuidado de interpretação

A ação cúbica da Etapa 196 gera uma fonte quadrática na equação para a correção de segunda ordem. Em vez de alegar uma solução não linear geral, projetamos a variação de $S^{(3)}$ sobre uma tríade colinear:
\[
k_1=1,\quad k_2=2,\quad k_3=k_1+k_2=3.
\]
Os modos-pais são soluções lineares reais com $Q_{k_i}(-3)=10^{-3}$ e $\dot Q_{k_i}(-3)=0$. Essa condição é um estado clássico de teste, não um vácuo quântico nem uma prescrição cosmológica observacional.

A caixa periódica tem comprimento $2\pi$, com derivadas espectrais. O shift é obtido pela solução de média nula de sua restrição de Poisson. A projeção sobre $\cos(3x)$ isola a interação de soma de momentos.

## 2. Variação da ação cúbica

Denote por $C_3(t)$ a amplitude de prova do modo de saída. A fonte projetada é
\[
\mathcal E_3(t)=
\frac{d}{dt}\frac{\partial\langle L^{(3)}\rangle}{\partial\dot C_3}
-\frac{\partial\langle L^{(3)}\rangle}{\partial C_3}
\bigg|_{C_3=\dot C_3=0}.
\]
A derivada funcional foi avaliada por diferenças centrais nas amplitudes e a derivada temporal por diferenças finitas. A equação linear de resposta para o modo de saída é
\[
\ddot Q^{(2)}_3+3H\dot Q^{(2)}_3+
\left(\frac{9}{a^2}+M_Q^2\right)Q^{(2)}_3
=-\frac{2\mathcal E_3}{a^3},
\]
com condições iniciais homogêneas $Q^{(2)}_3(-3)=\dot Q^{(2)}_3(-3)=0$. O fator 2 decorre da média espacial $\langle\cos^2(3x)\rangle=1/2$ na ação quadrática.

A fonte é quadrática nas amplitudes-pais. O fator de resposta não é um observável: depende da amplitude inicial, do intervalo, da tríade e do estado clássico escolhido.

## 3. Decomposição do vértice

Separámos a contribuição potencial conhecida:
\[
\mathcal E_{3,V}=\frac{a^3}{4}V'''Q_1Q_2,
\qquad
\mathcal E_{3,\mathrm{ADM}}=\mathcal E_3-\mathcal E_{3,V}.
\]
O segundo termo reúne os acoplamentos restantes da ação ADM cúbica, incluindo lapse e shift. Em 1D, o invariante $(\partial_i\partial_j\chi)^2-(\partial^2\chi)^2$ anula-se identicamente; por isso, esta etapa não testa esse vértice de cisalhamento multidimensional.

Para o conjunto de parâmetros normalizados $H_c=.3$, $H_0=.2$, $T=\kappa=a_0=1$, o verificador calcula:
- máximo temporal da fonte cúbica projetada;
- decomposição potencial versus termos ADM restantes;
- resposta máxima $|Q^{(2)}_3|$ e sua razão em relação à escala dos modos-pais;
- convergência ao reduzir o passo temporal de $2\times10^{-3}$ para $10^{-3}$.

Os números publicados pelo CI são resultados do experimento, não previsões físicas.

## 4. Verificações

O verificador testa:
1. solução espectral da restrição de Poisson, removendo o modo homogêneo;
2. projeção analítica do vértice $V'''Q^3/6$, usando $\langle\cos x\cos2x\cos3x\rangle=1/4$;
3. escala quadrática da fonte quando ambas as amplitudes-pais são duplicadas;
4. finitude e pequenez da resposta no regime de teste;
5. convergência da fonte e da resposta com redução do passo temporal.

## 5. Conclusão e limites

**Demonstrado no truncamento numérico:** uma tríade clássica de modos lineares gera uma fonte quadrática para o modo de soma, calculada pela variação da ação cúbica escalar ADM.

**Não demonstrado:** estabilidade não linear global, validade para todos os modos, backreaction, bispectro quântico, estatística de estados iniciais ou uma escala física/nanométrica. A truncagem 1D não contém o vértice tensorial nem o invariante de cisalhamento tridimensional.

A literatura de perturbações cosmológicas de segunda ordem mostra que acoplamentos modo-modo podem gerar também modos vetoriais e tensoriais; portanto, uma projeção escalar 1D é apenas um primeiro teste restrito, não a dinâmica completa.

## 6. Reprodução

\`python verificadores/resposta-segunda-ordem-triade-etapa197.py\`
