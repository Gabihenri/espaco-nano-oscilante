# Evolução numérica de perturbações escalares e tensoriais — Etapa 192

**Data:** 15/12/2026  
**Base:** solução FLRW com escalar canônico da Etapa 190 e ação quadrática da Etapa 191.

## 1. Pergunta e escopo

A massa efetiva escalar negativa não determina sozinha o destino de cada modo: o termo de gradiente físico $k^2/a^2$, o atrito de Hubble $3H$ e a duração da região taquiônica competem na equação. Integramos as equações lineares no fundo fixo:
\[
\ddot Q_k+3H\dot Q_k+
\left(\frac{k^2}{a^2}+M_Q^2(t)\right)Q_k=0,
\]
\[
\ddot h_k+3H\dot h_k+\frac{k^2}{a^2}h_k=0.
\]
A segunda equação representa cada polarização tensorial, sem anisotropia de stress.

## 2. Fundo e parâmetros

\[
H(t)=H_c-H_0\tanh(t/T),\quad
a(t)=\exp[H_ct-H_0T\ln\cosh(t/T)]
\]
com $a_0=1$, $H_c=0.3$, $H_0=0.2$, $T=\kappa=1$. A massa $M_Q^2$ é exatamente a expressão derivada na Etapa 191:
\[
M_Q^2=V_{,\phi\phi}-\kappa\left[
3\dot\phi^2+\frac{d}{dt}\left(\frac{\dot\phi^2}{H}\right)\right].
\]
Integramos em $t\in[-8,8]$ para $k=0.1,0.3,1,3$. São números adimensionais de teste, sem calibração física de $k$, $a$ ou tempo.

## 3. Condições iniciais

Para cada modo, normalizamos $Q_k(t_i)=h_k(t_i)=1$ e usamos a condição de frequência positiva sub-horizonte:
\[
\dot Q_k(t_i)=\dot h_k(t_i)=
-\left[H(t_i)+i\frac{k}{a(t_i)}\right].
\]
A razão de amplitudes finais pelas iniciais não depende da normalização global escolhida. Em $t_i=-8$, a razão $(k/a_i)/H_i$ é aproximadamente $9.51$, $28.52$, $95.06$ e $285.18$ para os quatro modos, respectivamente. A prescrição é uma aproximação WKB inicial; não substitui uma análise de sensibilidade a estados quânticos iniciais.

A integração usa RK4 complexo, passo $\Delta t=10^{-3}$, e comparação com $\Delta t=5\times10^{-4}$ para checar convergência numérica.

## 4. Resultados

Fatores de transferência $|Q_k(8)|/|Q_k(-8)|$:
| $k$ | Fator escalar final | Máximo de $|Q_k|$ no intervalo |
|---:|---:|---:|
| 0.1 | 31.7435 | 58.5872 |
| 0.3 | 9.43078 | 9.43078 |
| 1 | 0.657089 | 1.00000 |
| 3 | 0.00982058 | 1.00000 |

Fatores tensoriais $|h_k(8)|/|h_k(-8)|$:
| $k$ | Fator tensorial final |
|---:|---:|
| 0.1 | 0.0942594 |
| 0.3 | 0.00960156 |
| 1 | 0.00803983 |
| 3 | 0.00825710 |

Os modos escalares de menor $k$ são amplificados no intervalo, enquanto os de $k=1$ e $k=3$ terminam amortecidos. Os modos tensoriais testados são amortecidos. Para $k=0.1$, o máximo escalar ocorre perto de $t=0.799$ e é cerca de 58.6 vezes a amplitude inicial.

## 5. Interpretação assintótica

No futuro, $H\to H_+=0.1$, $M_Q^2\to-0.7$ e $k/a\to0$. A equação escalar homogênea assintótica tem expoentes
\[
r_\pm=\frac{-3H_+\pm\sqrt{9H_+^2-4M_{Q,+}^2}}{2}
=\{0.7,-1.0\}.
\]
Existe, portanto, uma solução crescente $Q\propto e^{0.7t}$. O resultado numérico de amplificação dos modos de baixo $k$ é coerente com essa instabilidade taquiônica tardia. No passado, $H\to0.5$ e $M_Q^2\to-2.5$, com expoentes $\{1,-2\}$; há também uma direção crescente para evolução em tempo futuro ao se afastar do limite passado.

O setor tensorial tem equação sem massa efetiva explícita; a expansão gera amortecimento e congelamento de modos super-Hubble, não a amplificação taquiônica observada no setor escalar.

## 6. Limitações e classificação

**Verificado numericamente:** amplificação dos modos escalares de baixo $k$ no intervalo escolhido; amortecimento dos modos escalares de maior $k$ e dos quatro modos tensoriais; convergência do RK4 sob redução do passo.

**Demonstrado analiticamente:** a existência do expoente assintótico futuro $r=0.7$ para o modo escalar homogêneo no conjunto de parâmetros adotado.

**Ainda em aberto:** sensibilidade à condição inicial e ao instante de inicialização, evolução em intervalos mais longos, espectros físicos, backreaction, perturbações não lineares e estabilidade global. Os fatores de transferência não são espectros observacionais nem previsões do Espaço Nano-Oscilante. O cálculo linear mantém o fundo fixo e não inclui retroação das perturbações.

## 7. Reprodução

\`python verificadores/evolucao-modos-etapa192.py\`

O verificador usa apenas a biblioteca padrão Python e executa RK4 complexo, calcula fatores escalares e tensoriais e testa a convergência com passo reduzido.
