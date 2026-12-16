# Evolução temporal da Hessiana truncada \(QQQ+hQQ\) — Etapa 256

## Pergunta

A positividade observada na Etapa 254 em \(t=0\) persiste quando os coeficientes de fundo evoluem segundo a solução exata da Etapa 196?

Esta etapa não altera o modelo nem completa a Hessiana física. Ela substitui os valores instantâneos do fundo pelos valores temporais exatos no mesmo truncamento modal \(QQQ+hQQ\), na mesma tríade planar de \(90^\circ\), na polarização \(+\) e com as mesmas amplitudes de referência.

## Fundo usado

Com \(H_c=0.3\), \(H_0=0.2\), \(T=\kappa=a_0=1\):
\[
H(t)=0.3-0.2\tanh t,\qquad
a(t)=e^{0.3t}\cosh(t)^{-0.2},
\]
\[
\dot{\bar\phi}(t)=\sqrt{0.4}\,\operatorname{sech}t.
\]
O potencial e suas derivadas são obtidos da solução de fundo da Etapa 196:
\[
V(t)=3(0.3-0.2\tanh t)^2-0.2\operatorname{sech}^2t,
\]
\[
V_\phi=\frac{\dot V}{\dot{\bar\phi}},\quad
V_{\phi\phi}=(3H_0T+1)(1-2\tanh^2t)+3H_cT\tanh t,
\]
\[
V_{\phi\phi\phi}=\operatorname{sech}t
\frac{3H_cT-(12H_0T+4)\tanh t}{\sqrt{2H_0T}}.
\]
As restrições lineares e os coeficientes geométricos \(m,g_1,g_2,b\) são recalculados em cada instante, não congelados nos valores de \(t=0\).

## Procedimento

Para cada \(t\), o verificador constrói
\[
W(t)=W^{(2)}(t)+\frac1{\sqrt2}
\left[W_{QQQ}^{(3)}(t)+W_{hQQ}^{(3)}(t)\right]
\]
com a base \((\dot Q_p,\dot Q_q,\dot Q_r,\dot h_g)\). A geometria e as amplitudes nominais são mantidas como na Etapa 254. São amostrados \(t=-2,-1,0,1,2\), além de testes estruturais no intervalo \([-3,3]\) para \(H(t)>0\).

## Interpretação obrigatória

Os autovalores de \(W(t)\) dependem tanto dos termos cúbicos como da normalização do bloco livre \(a^3(t)\). Uma variação de \(a(t)\) altera a escala numérica dos autovalores; portanto, a comparação direta de seus valores em épocas distintas não é, isoladamente, uma comparação invariante de estabilidade. O sinal dos autovalores é o diagnóstico de positividade da matriz na base modal adotada.

A varredura é discreta. Mesmo que todos os pontos amostrados sejam positivos, isso não prova positividade contínua entre eles. Se surgir autovalor não positivo, a conclusão será localizada no instante e na truncagem, sem extrapolação para a teoria completa.

## Classificação

**Verificado numericamente:** reconstrução temporal dos coeficientes de fundo e das restrições; simetria e finitude da Hessiana nos instantes amostrados; reprodução do resultado da Etapa 254 em \(t=0\); positividade ou perda de positividade nos pontos efetivamente avaliados, conforme a saída do verificador.

**Não demonstrado:** positividade para todo \(t\), toda amplitude ou toda geometria; estabilidade dinâmica das equações de movimento; positividade da Hessiana completa incluindo \(Qhh\), \(hhh\), outros setores e a rede total de Fourier; compatibilidade FLRW completa do programa nano-oscilante.

## Reprodução

\`python verificadores/avaliacao-hessiana-truncada-QQQ-hQQ-etapa254.py\`.
