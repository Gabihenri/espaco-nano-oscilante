# Mapa de estabilidade assintótica e varredura paramétrica — Etapa 193

**Data:** 15/12/2026  
**Base:** solução FLRW com escalar canônico minimamente acoplado, Etapas 190–192.

## 1. Massa efetiva nos extremos

Para
\[
H(t)=H_c-H_0\tanh(t/T),\quad H_c>H_0>0,
\]
e potencial reconstruído na Etapa 190, a massa efetiva gauge-invariante satisfaz $M_Q^2\to V_{,\phi\phi}$ nos extremos, pois $\dot\phi\to0$. A curvatura do potencial é
\[
V_{,\phi\phi}=\frac{1}{T^2}\left[
-6H_0T\tanh^2(t/T)+3H_0T+3H_cT\tanh(t/T)
-2\tanh^2(t/T)+1\right].
\]
Logo:
\[
M_{Q,-}^2=-\frac{3(H_c+H_0)}{T}-\frac1{T^2}<0,
\]
\[
M_{Q,+}^2=\frac{3(H_c-H_0)}{T}-\frac1{T^2}.
\]

## 2. Condição de estabilidade linear futura

No extremo futuro, $H\to H_+=H_c-H_0>0$ e $k/a\to0$. A equação homogênea tem raízes
\[
r_\pm=\frac{-3H_+\pm\sqrt{9H_+^2-4M_{Q,+}^2}}{2}.
\]
- Se $3H_+T>1$, então $M_{Q,+}^2>0$ e ambas as raízes têm parte real negativa: estabilidade assintótica linear do ponto futuro.
- Se $3H_+T<1$, então $M_{Q,+}^2<0$ e existe uma raiz positiva: instabilidade taquiônica futura.
- Se $3H_+T=1$, uma raiz é zero e a outra negativa: caso marginal; a linearização não decide estabilidade não linear.

Portanto, a região estritamente estável no futuro é
\[
\boxed{H_c>H_0+\frac{1}{3T}}.
\]
Em variáveis adimensionais $h_c=H_cT$, $h_0=H_0T$, a fronteira é $3(h_c-h_0)=1$.

O extremo passado tem $M_{Q,-}^2<0$ para todos os parâmetros permitidos. Assim, não há estabilidade assintótica bilateral; a solução é uma trajetória que parte de um extremo passado instável e pode terminar num extremo futuro linearmente estável.

## 3. Varredura numérica de uma seção paramétrica

Fixamos $H_0=0.2$, $T=\kappa=a_0=1$, $t\in[-8,8]$, e variamos $H_c$. Integramos
\[
\ddot Q_k+3H\dot Q_k+\left(k^2/a^2+M_Q^2\right)Q_k=0
\]
para $k=0.1,0.3,1$, com condição WKB inicial $Q(-8)=1$, $\dot Q(-8)=-(H(-8)+ik/a(-8))$. A integração RK4 foi feita com $\Delta t=2\times10^{-4}$ e conferida por redução do passo em casos selecionados.

| $H_c$ | $M_{Q,+}^2$ | $k=0.1$: final / pico | $k=0.3$: final / pico | $k=1$: final / pico |
|---:|---:|---:|---:|---:|
| 0.3000 | -0.7000 | 31.7435 / 58.5872 | 9.4308 / 9.4308 | 0.6571 / 1.0000 |
| 0.4000 | -0.4000 | 0.8093 / 10.3187 | 0.3635 / 1.0000 | 0.0651 / 1.0000 |
| 0.5000 | -0.1000 | 0.02476 / 2.5345 | 0.01583 / 1.0000 | 0.00495 / 1.0000 |
| 0.5333 | 0.0000 | 0.00756 / 1.6548 | 0.00570 / 1.0000 | 0.00206 / 1.0000 |
| 0.5500 | +0.0500 | 0.00407 / 1.3474 | 0.00343 / 1.0000 | 0.00133 / 1.0000 |
| 0.6000 | +0.2000 | 0.000420 / 1.0000 | 0.000749 / 1.0000 | 0.000357 / 1.0000 |
| 0.7000 | +0.5000 | 0.000160 / 1.0000 | 0.0000279 / 1.0000 | 0.0000272 / 1.0000 |

Os valores são fatores de amplitude em relação à inicial, para a prescrição WKB específica. “Pico” é o máximo de $|Q_k|$ no intervalo, não um invariante nem um espectro.

## 4. Interpretação

A fronteira analítica prevê corretamente a mudança do sinal da massa assintótica: para $H_c=0.3,0.4,0.5$, o ponto futuro é taquiônico; para $H_c=0.6,0.7$, é linearmente estável. $H_c=0.5333$ é marginal e $H_c=0.55$ está apenas dentro da região estável.

A varredura mostra também que a estabilidade futura não elimina necessariamente amplificação transitória. Em $H_c=0.55$, o modo $k=0.1$ atinge pico aproximado de $1.35$ antes de amortecer. Em $H_c=0.6$ e $0.7$, os três modos amostrados não ultrapassam a amplitude inicial. Isso é uma evidência numérica para esta seção e estes estados iniciais, não um teorema para todos os $k$.

A condição assintótica é analítica e independente do estado inicial. Os fatores de transferência são dependentes do estado WKB adotado, do intervalo e da normalização.

## 5. Conclusões e limites

**Demonstrado:** condição necessária e suficiente para estabilidade linear do modo homogêneo no extremo futuro hiperbólico, $3(H_c-H_0)T>1$; caso de igualdade marginal.

**Verificado numericamente:** uma seção $H_0T=0.2$ do espaço de parâmetros, para três modos e intervalo finito, com convergência por redução do passo em casos selecionados.

**Em aberto:** varredura bidimensional densa, espectro contínuo de $k$, sensibilidade a estados iniciais, comportamento no limite marginal, ação cúbica, backreaction e estabilidade não linear. O extremo passado continua taquiônico. Nenhum parâmetro foi calibrado em escala nano ou confrontado com dados observacionais.

## 6. Reprodução

\`python verificadores/mapa-estabilidade-parametrica-etapa193.py\`
