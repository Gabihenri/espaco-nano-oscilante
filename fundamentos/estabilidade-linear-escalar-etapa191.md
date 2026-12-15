# Estabilidade linear da solução FLRW escalar — Etapa 191

**Data:** 15/12/2026  
**Base:** família monotônica da Etapa 190, em GR plana com um escalar canônico minimamente acoplado.

## 1. Modelo de fundo

\[
H=H_c-H_0\tanh(t/T),\qquad
\dot H=-\frac{H_0}{T}\sech^2(t/T)<0,
\]
\[
\dot\phi^2=\frac{2H_0}{\kappa T}\sech^2(t/T),\quad
V(\phi)=\frac{1}{\kappa}\left[3(H_c-H_0\sin(\phi/C))^2-\frac{H_0}{T}\cos^2(\phi/C)\right],
\]
com $C=\sqrt{2H_0T/\kappa}$ e $H_c>H_0>0$.

## 2. Ação quadrática escalar

Na escolha espacialmente plana, a perturbação escalar gauge-invariante $Q$ (coincidente com $\delta\phi$ nessa gauge) tem ação quadrática:
\[
S_Q^{(2)}=\frac12\int dt\,d^3x\,a^3\left[
\dot Q^2-\frac{(\nabla Q)^2}{a^2}-M_Q^2(t)Q^2
\right],
\]
\[
M_Q^2=V_{,\phi\phi}
-\frac{\kappa}{a^3}\frac{d}{dt}
\left(\frac{a^3\dot\phi^2}{H}\right)
=V_{,\phi\phi}-\kappa\left[
3\dot\phi^2+\frac{d}{dt}\left(\frac{\dot\phi^2}{H}\right)
\right].
\]
O coeficiente cinético é positivo e a velocidade quadrática de propagação é $c_s^2=1$. Portanto, no nível linear de altas frequências, não há fantasma nem instabilidade de gradiente no setor escalar canônico. Isso não exclui crescimento de modos de comprimento de onda grande por massa efetiva negativa.

## 3. Curvatura do potencial e massa efetiva

Com $u=\phi/C$:
\[
V_{,\phi\phi}=\frac{1}{T^2}\left[
-6H_0T\sin^2u+3H_0T+3H_cT\sin u-2\sin^2u+1
\right].
\]
Para o conjunto normalizado $H_c=0.3$, $H_0=0.2$, $T=\kappa=1$, obtemos:
- $M_Q^2(-5)\simeq-2.49985$;
- $M_Q^2(-1)\simeq-2.08016$;
- $M_Q^2(0)\simeq-0.48889$;
- $M_Q^2(1)\simeq1.01106$;
- $M_Q^2(2)\simeq-0.11752$;
- $M_Q^2(5)\simeq-0.69827$.

A massa efetiva é negativa em vários intervalos, inclusive nas duas assíntotas, onde tende a $V_{,\phi\phi}$. Isso é um setor potencialmente taquiônico para modos suficientemente longos; não significa por si só que todos os modos cresçam nem prova instabilidade cosmológica fatal. É necessário integrar os modos para cada $k$ e especificar estado inicial e observáveis.

## 4. Perturbações tensoriais

Para as duas polarizações tensoriais transversais e sem traço, a ação quadrática tem a forma
\[
S_T^{(2)}=\frac{1}{8\kappa}\int dt\,d^3x\,a^3
\left[\dot h_{ij}\dot h_{ij}
-\frac{\partial_\ell h_{ij}\partial_\ell h_{ij}}{a^2}\right].
\]
Como $\kappa>0$, o termo cinético é positivo e a velocidade de propagação é $c_T^2=1$. Não aparece massa taquiônica explícita no tensor no modelo de Einstein com escalar canônico.

## 5. Variável de curvatura e limites assintóticos

No intervalo em que $\dot\phi\neq0$ e $H\neq0$, a ação da curvatura comóvel $\mathcal R$ é
\[
S_{\mathcal R}^{(2)}=\int dt\,d^3x\,a^3\frac{\epsilon_H}{\kappa}
\left[\dot{\mathcal R}^2-\frac{(\nabla\mathcal R)^2}{a^2}\right],
\quad \epsilon_H=-\frac{\dot H}{H^2}>0.
\]
Mas $\epsilon_H\to0$ quando $t\to\pm\infty$, pois $\dot\phi\to0$. A variável comóvel perde sua função de relógio escalar nos limites assintóticos; o coeficiente cinético dessa representação tende a zero. Isso é uma degenerescência da gauge comóvel nos limites e um alerta para análise de interações/cubicidade. Não declaramos, sem calcular a ação cúbica e mudar de gauge, que isso prova acoplamento forte físico.

## 6. Conclusão

**Demonstrado pela ação quadrática:** o setor escalar canônico em gauge espacialmente plana tem sinal cinético correto e $c_s^2=1$; o setor tensorial também tem sinal cinético correto e $c_T^2=1$.

**Verificado para o conjunto numérico indicado:** $M_Q^2(t)$ assume valores negativos em vários tempos e positivos em outros. Portanto, ausência de fantasmas/gradientes não basta para concluir estabilidade completa.

**Em aberto:** evolução de modos $Q_k$ e $h_k$, crescimento super-Hubble, espectros, sensibilidade às condições iniciais, ação cúbica e estabilidade não linear. A geometria continua sendo um modelo alternativo de teste, não a hipótese nano-oscilante original.

## 7. Verificação

Execute:
\`python verificadores/estabilidade-linear-escalar-etapa191.py\`

O script usa apenas a biblioteca padrão e verifica positividade dos coeficientes cinéticos, $c_s^2=c_T^2=1$, expressão da massa efetiva, valores de referência e degenerescência assintótica de $\epsilon_H$.
