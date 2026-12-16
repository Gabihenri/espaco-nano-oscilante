# Mapa conjunto tempo–amplitude da Hessiana truncada — Etapa 257

## Objetivo

A Etapa 256 verificou positividade em cinco instantes para uma única escolha de amplitudes. Esta etapa amplia o diagnóstico em duas direções: varia simultaneamente o tempo cosmológico e a escala comum das perturbações, e remove a escala trivial do bloco cinético livre antes de comparar espectros em épocas diferentes.

## Normalização apropriada

Seja \(W(t,\lambda)\) a Hessiana truncada \(QQQ+hQQ\), com amplitudes de referência multiplicadas por \(\lambda\). O bloco cinético livre é
\[
D(t)=\operatorname{diag}\left(a^3,a^3,a^3,\frac{a^3}{16\kappa}\right).
\]
Como \(D(t)\) é positivo definido no fundo considerado, definimos a matriz adimensional por congruência:
\[
\widehat W(t,\lambda)=D(t)^{-1/2}W(t,\lambda)D(t)^{-1/2}.
\]
Pela lei de inércia de Sylvester, \(W\) e \(\widehat W\) têm o mesmo número de autovalores positivos, negativos e nulos. Assim, a normalização remove a escala do bloco livre sem alterar o diagnóstico de positividade.

Em \(\lambda=0\), \(\widehat W=I_4\). A variação de \(\lambda\) escala conjuntamente \(Q_p,Q_q,Q_r,h_g\), mantendo suas proporções de referência.

## Plano de amostragem

- Tempos: \(t=-2,-1,0,1,2\).
- Escalas de amplitude: \(\lambda=0,0.5,1,2,5,10\).
- Busca adicional: em cada tempo, duplicação progressiva de \(\lambda\) até 32, seguida de bisseção da primeira faixa amostrada que contenha perda de positividade.
- Métrica principal: menor autovalor de \(\widehat W\).

A busca de primeira perda é operacionalmente definida pela primeira mudança de sinal encontrada na sequência de escalas testadas. Ela não exclui reentrâncias entre pontos da busca geométrica nem substitui uma análise algébrica global.

## Resultado

A saída da CI registra a tabela completa de 30 pares \((t,\lambda)\), os extremos espectrais normalizados e, para cada tempo, o resultado da busca de primeira perda até \(\lambda=32\). O teste automatizado exige positividade nos 30 pontos da grade nominal até \(\lambda=10\), além de verificar que a normalização por congruência preserva a inércia da Hessiana original.

A conclusão quantitativa deve ser lida estritamente como mapa amostrado do modelo modal truncado, não como limite universal de amplitude.

## Resultados CI

Os 30 pontos da grade nominal foram positivos. O menor autovalor normalizado em \(\lambda=10\), para cada tempo, foi:

| \(t\) | \(\lambda_{\min}(\widehat W)\), \(\lambda=10\) |
|---:|---:|
| -2 | 0.9533223 |
| -1 | 0.8841654 |
| 0 | 0.8201294 |
| 1 | 0.8140969 |
| 2 | 0.8319456 |

A busca progressiva até \(\lambda=32\) não encontrou perda de positividade em nenhum dos cinco tempos. Os menores autovalores normalizados em \(\lambda=32\) foram, respectivamente:
\[
(0.8506314,\ 0.6293293,\ 0.4244141,\ 0.4051100,\ 0.4622258).
\]
A CI executou 13 testes e todos passaram. O menor valor nessa amostra ampliada foi aproximadamente \(0.40511\), em \(t=1,\lambda=32\).

Esse resultado é mais forte que a grade nominal, mas continua sendo uma busca discreta e limitada a \(\lambda\leq32\). Não foi encontrada uma fronteira crítica de amplitude no domínio investigado.

## Classificação

**Verificado numericamente pela CI:** positividade da Hessiana normalizada nos 30 pontos da grade \(t\in\{-2,-1,0,1,2\}\), \(\lambda\in\{0,0.5,1,2,5,10\}\); equivalência de inércia entre \(W\) e \(\widehat W\) nos casos testados; busca de primeira faixa de perda até \(\lambda=32\).

**Não demonstrado:** positividade contínua em \(t\) ou \(\lambda\); ausência de reentrâncias; estabilidade para outras tríades, polarizações, proporções de amplitudes ou geometrias; positividade da Hessiana completa; estabilidade dinâmica não linear; compatibilidade FLRW completa.

## Reprodução

\`python verificadores/avaliacao-hessiana-truncada-QQQ-hQQ-etapa254.py\`.
