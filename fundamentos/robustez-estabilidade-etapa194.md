# Robustez bidimensional e condições iniciais — Etapa 194

**Data:** 15/12/2026  
**Base:** Etapas 190–193. Convenção adimensional $T=\kappa=a_0=1$.

## 1. Coordenadas do espaço de parâmetros

Definimos
\[
h_0=H_0T,\qquad h_c=H_cT,\qquad \delta=h_c-h_0=(H_c-H_0)T.
\]
Com $h_c>h_0>0$, o extremo futuro tem
\[
T^2M_{Q,+}^2=3\delta-1.
\]
A fronteira é a reta $\delta=1/3$, independente de $h_0$. A região futura hiperbólica estável é $\delta>1/3$. Para $\delta=1/3$, o modo homogêneo tem expoente zero; para $\delta<1/3$, há um expoente positivo.

A massa assintótica passada permanece
\[
T^2M_{Q,-}^2=-3(h_c+h_0)-1<0.
\]
Logo, esta família não é estável nos dois extremos.

## 2. Varredura bidimensional

Integramos a equação de perturbação escalar em $x=t/T\in[-8,8]$, com RK4 e passo $\Delta x=5\times10^{-4}$. Foram usados $h_0=0.1,0.2$, $\delta=0.30,1/3,0.35,0.40$ e número de onda comóvel $q=kT=0.1$ para o mapa comparativo. Os fatores são normalizados pela amplitude inicial.

| $h_0$ | $\delta$ | $T^2M_{Q,+}^2$ | $|Q_f|/|Q_i|$ | pico $|Q|/|Q_i|$ |
|---:|---:|---:|---:|---:|
| 0.1 | 0.30 | -0.10 | 0.35918 | 26.5709 |
| 0.1 | 1/3 | 0.00 | 0.10482 | 16.1516 |
| 0.1 | 0.35 | +0.05 | 0.05414 | 12.2630 |
| 0.1 | 0.40 | +0.20 | 0.006874 | 6.04152 |
| 0.2 | 0.30 | -0.10 | 0.02476 | 2.53447 |
| 0.2 | 1/3 | 0.00 | 0.007564 | 1.65482 |
| 0.2 | 0.35 | +0.05 | 0.004075 | 1.34738 |
| 0.2 | 0.40 | +0.20 | 0.0004195 | 1.00000 |

O mapa mostra a distinção entre o critério assintótico e a evolução em intervalo finito: mesmo no lado estável e no ponto marginal, há amplificação transitória, cuja intensidade varia fortemente com $h_0$.

## 3. Sensibilidade a estados iniciais

Para não confundir uma única escolha WKB com uma propriedade universal, testamos estados gaussianos iniciais relacionados por uma transformação de Bogoliubov:
\[
\alpha=\cosh r,\quad \beta=e^{i\theta}\sinh r,\quad
|\alpha|^2-|\beta|^2=1.
\]
Na base WKB inicial, adotamos
\[
Q_i=\alpha+\beta,\quad
Q_{x,i}=-(\mathcal H_i+i\omega_i)\alpha
-(\mathcal H_i-i\omega_i)\beta,
\]
com $\mathcal H_i=H_iT$ e $\omega_i=q/a_i$. Comparamos o estado de referência $r=0$ com $r=0.5$, $\theta=0$ e $\theta=\pi/2$.

Para $h_0=0.2$, $\delta=0.35$, os picos relativos para $q=0.1,0.3,1$ são:
- WKB ($r=0$): 1.3474, 1.0000, 1.0000;
- estado comprimido ($r=0.5,\theta=0$): 1.0517, 1.0000, 1.0000;
- estado comprimido ($r=0.5,\theta=\pi/2$): 1.7865, 1.3052, 1.3173.

Para $h_0=0.2$, $\delta=0.40$, os picos correspondentes são:
- WKB: 1.0000, 1.0000, 1.0000;
- $r=0.5,\theta=0$: 1.0000, 1.0000, 1.0000;
- $r=0.5,\theta=\pi/2$: 1.2803, 1.3114, 1.3225.

A estabilidade assintótica futura não depende desses dados iniciais, mas a amplificação transitória e os fatores de transferência dependem. O teste não representa uma distribuição estatística de estados físicos; é uma comparação controlada entre estados gaussianos canonicamente normalizados.

## 4. Convergência numérica

O verificador compara $\Delta x=5\times10^{-4}$ com $\Delta x=2.5\times10^{-4}$ em casos instável, quase marginal e estável, incluindo um estado comprimido. A variação relativa dos fatores finais e picos fica abaixo de $10^{-6}$ nos casos de controle.

## 5. Conclusões

**Demonstrado analiticamente:** a fronteira futura é a reta $\delta=1/3$ no plano $(h_0,\delta)$; o extremo passado é taquiônico em toda a região admissível.

**Verificado numericamente:** uma malha bidimensional de oito pontos, três números de onda para a sensibilidade de estado inicial e convergência por redução do passo.

**Resultado central:** a classificação assintótica do extremo futuro é robusta à escolha do estado inicial, mas a amplificação transitória não é. O caso marginal não é atrator linear estrito por possuir um modo homogêneo constante.

**Em aberto:** malha mais densa, espectro contínuo, condições iniciais Hadamard em modelo físico completo, backreaction, interações cúbicas e estabilidade não linear. Ainda não há calibração nanométrica nem previsão observacional.

## 6. Reprodução

\`python verificadores/robustez-estabilidade-etapa194.py\`
