# Coeficientes geométricos explícitos e pullback dos canais TT — Etapa 245

## 1. Objetivo

A Etapa 244 estabeleceu a regra de variação para um canal genérico, mas deixou \(m,g_1,g_2,b\) como coeficientes abstratos. Aqui os coeficientes são construídos a partir das expressões ADM já auditadas para as duas tríades planares de controle:
\[
90^\circ:\ p=(2,0,0),\ q=(0,1,0),\ g=p+q=(2,1,0),
\]
\[
45^\circ:\ p=(2,0,0),\ q=(1,1,0),\ g=(3,1,0).
\]
Usamos a polarização \(e^+=(u\otimes u-v\otimes v)/\sqrt2\), com \(u=(-g_y,g_x,0)/|g|\), \(v=(0,0,1)\), e a convenção \(\gamma_{ij}=e_{ij}h_g/2\).

## 2. Coeficientes por ordenamento

Para cada ordenamento \((r,s)=(-p,-q)\) ou \((-q,-p)\), definimos:
\[
m_{rs}=-\frac{a\dot{\bar\phi}}2 e_{ij}r_is_j,
\quad
g_{1,rs}=\frac{a^3}{2\kappa}4H\,\operatorname{tr}\widehat R(g,s),
\]
\[
g_{2,rs}=\frac{a^3}{2\kappa}
\left[2\operatorname{tr}(S_0(r)\widehat R(g,s))
-2\operatorname{tr}S_0(r)\operatorname{tr}\widehat R(g,s)\right],
\quad S_0(r)=\frac{r_ir_j}{a^2},
\]
\[
b_{rs}=-\frac{a}{4\kappa}e_{ij}s_is_j.
\]
Aqui \(\widehat R\) é o coeficiente de \(h_g\chi_s\) em \(R^i{}_j\), calculado com a conexão linear da Etapa 200. Assim, cada termo do funcional do canal é
\[
L_{rs}=m_{rs}Q_r\chi_s+
g_{1,rs}\alpha_r\chi_s+
g_{2,rs}\chi_r\chi_s+
b_{rs}\alpha_r\chi_s\dot h_g.
\]
Os coeficientes \(g_1,g_2\) são calculados exatamente, não ajustados a partir do resíduo.

## 3. Contrações verificadas

A projeção TT dá:
\[
C_{pq}^{90}=\frac4{5\sqrt2},\qquad
C_{pq}^{45}=\frac2{5\sqrt2}.
\]
O coeficiente matéria–shift para cada um dos dois ordenamentos é:
\[
m_{pq}^{90}=m_{qp}^{90}=\frac{2a\dot{\bar\phi}}{5\sqrt2},
\qquad
m_{pq}^{45}=m_{qp}^{45}=\frac{a\dot{\bar\phi}}{5\sqrt2}.
\]
O coeficiente \(b\) é, respectivamente,
\[
b^{90}=-\frac{a}{5\sqrt2\kappa},\qquad
b^{45}=-\frac{a}{10\sqrt2\kappa}.
\]
Os valores de \(g_1,g_2\) dependem do slot que carrega \(r\) e do que carrega \(s\). O verificador os calcula por contrações matriciais exatas para cada ordenamento, e valida independentemente a identidade de traço da Etapa 242. Não se substitui a soma ordenada por duas vezes um único produto dinâmico.

## 4. Pullback pelas restrições

Para cada slot:
\[
\alpha_k=A_kQ_k,\quad
\chi_k=K_k(\dot{\bar\phi}\dot Q_k+W_kQ_k),
\]
\[
A_k=\frac{\kappa\dot{\bar\phi}}{2H},\quad
K_k=\frac{\kappa a^2}{2Hk^2},\quad
W_k=V_\phi+\frac{\kappa V\dot{\bar\phi}}H.
\]
A contribuição dos dois canais ordenados é
\[
L_{\rm red}^{(g)}
=\sum_{(r,s)=(-p,-q),(-q,-p)}
\left[
m_{rs}Q_r\chi_s+g_{1,rs}\alpha_r\chi_s
+g_{2,rs}\chi_r\chi_s
+b_{rs}\alpha_r\chi_s\dot h_g
\right]_{\rm restrições}.
\]
As amplitudes \(Q_p,Q_q,\dot Q_p,\dot Q_q\) permanecem independentes no representante \(g\). A realidade \(Q_{-k}=Q_k^*\) e o par \(-g\) são aplicados depois da variação, conforme a Etapa 238.

A equação tensorial do funcional reduzido é:
\[
\frac{\delta S_{\rm red}^{(g)}}{\delta h_g}
=-\frac{d}{dt}\sum_{(r,s)}b_{rs}\alpha_r\chi_s.
\]
A equação escalar é calculada pela regra da cadeia da Etapa 244, somando todas as incidências de cada modo em ambos os slots. Para \(p\ne q\), cada modo aparece como slot lapse em um canal e como slot shift no outro; ambas as contribuições são obrigatórias.

## 5. O que esta etapa verifica

O verificador SymPy constrói \(e^+\), \(\widehat R\), \(S_0\), \(g_1\), \(g_2\), \(m\) e \(b\) com aritmética simbólica exata nas duas geometrias. Testa:
- valores TT de \(C\), \(m\) e \(b\);
- invariância geométrica sob troca dos slots;
- manutenção dos produtos dinâmicos ordenados;
- identidade \(\operatorname{tr}\widehat R=-e_{ij}s_is_j/(2a^2)\);
- dependência em \(\dot Q_p\) e \(\dot Q_q\) após as restrições;
- ausência de multiplicidade artificial por troca dos slots ou conjugação.

## 6. Classificação

**Derivado nesta etapa:** coeficientes geométricos \(m,g_1,g_2,b\) para cada ordenamento das tríades 90° e 45°, diretamente das fórmulas ADM anteriores; pullback estrutural dos dois canais ordenados.

**Verificado simbolicamente:** contrações TT exatas, identidade de traço de \(\widehat R\), estrutura dos dois slots e retenção dos dois históricos temporais.

**Ainda não demonstrado:** cancelamento do resíduo geométrico–variacional completo; equivalência off-shell ou on-shell das ações; contribuição do modo tensorial zero; soma sobre toda a rede e medida de Fourier.

**Em aberto:** inserir os coeficientes obtidos em \(J_{\rm nd}\) geométrico e no funcional variacional completo, calcular \(\Delta_{\rm nd}\) para ambas as geometrias e classificar separadamente termos identicamente nulos, EOM-proporcionais e fronteiras.

## 7. Reprodução

\`python verificadores/canais-TT-coeficientes-explicitos-etapa245.py\`
