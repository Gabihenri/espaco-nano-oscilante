# Hessiana truncada com amplitudes independentes — Etapa 258

## Pergunta

A positividade observada nas Etapas 256–257 depende da imposição de uma escala comum às três amplitudes escalares e à amplitude tensorial? Esta etapa remove essa restrição e varia os quatro multiplicadores de forma independente.

## Parametrização

As amplitudes de referência são
\[
(Q_p,Q_q,Q_r,h_g)=(0.020,-0.015,0.010,0.008).
\]
Introduzimos o vetor adimensional
\[
\boldsymbol\mu=(\mu_p,\mu_q,\mu_r,\mu_h),\qquad
(Q_p,Q_q,Q_r,h_g)=
(0.020\mu_p,-0.015\mu_q,0.010\mu_r,0.008\mu_h).
\]
O restante do fundo, da tríade de Fourier \(90^\circ\), da polarização \(+\), da base modal e da truncagem \(QQQ+hQQ\) é mantido.

A Hessiana é normalizada pela mesma congruência da Etapa 257:
\[
\widehat W(t,\boldsymbol\mu)=D(t)^{-1/2}W(t,\boldsymbol\mu)D(t)^{-1/2}.
\]

## Experimentos reprodutíveis

1. Quatro varreduras axiais independentes em \(t=0\), com os outros três multiplicadores nulos e o multiplicador ativo em \(-32,-16,-8,0,8,16,32\).
2. Grade cartesiana \(3^4=81\) pontos em \(t=0\), com cada multiplicador em \(\{-10,0,10\}\).
3. Teste de reprodução do vetor nominal \((1,1,1,1)\) contra a Etapa 257, nos tempos \(t=-2,0,2\).
4. Teste do limite livre \(\boldsymbol\mu=0\), para o qual a Hessiana normalizada deve ser a identidade.

A grade 4D é uma amostragem finita; não é uma otimização global nem uma prova sobre todo o hipercubo contínuo.

## Resultados

A CI imprime os menores autovalores das quatro varreduras axiais e o menor autovalor encontrado na grade 4D, acompanhado do vetor \(\boldsymbol\mu\) correspondente. Os valores numéricos definitivos devem ser lidos do log da execução indicada no diário, não inferidos apenas da aprovação dos testes.

## Resultados numéricos da primeira execução

As quatro varreduras axiais em \(t=0\) permaneceram positivas em todos os sete valores testados. O menor autovalor nos extremos \(\mu_i=\pm32\) foi:

| Canal variado | Menor autovalor em \(|\mu_i|=32\) |
|---|---:|
| \(Q_p\) | 0.4805697 |
| \(Q_q\) | 0.6461374 |
| \(Q_r\) | 0.5494737 |
| \(h_g\) | 0.9644444 |

Na grade cartesiana de 81 pontos \(\{-10,0,10\}^4\), o menor autovalor observado foi
\[
\lambda_{\min}=0.7195808672
\]
no vetor \(\boldsymbol\mu=(-10,-10,-10,-10)\). A execução inicial aprovou 17 testes. O teste da grade foi então fortalecido para exigir positividade, não apenas finitude, em cada um dos 81 pontos; a CI subsequente verifica essa condição reforçada.

Esses números são evidência amostrada. A grade axial e os 81 pontos não cobrem o hipercubo contínuo nem amplitudes fora dos intervalos considerados.

## Classificação

**Testes estruturais:** recuperação do caso nominal da Etapa 257; limite livre normalizado igual à identidade; finitude e simetria da matriz nas varreduras axiais; finitude dos espectros nos 81 pontos da grade.

**Ainda em aberto:** positividade em todo o hipercubo contínuo; localização rigorosa de fronteiras de degenerescência; otimização global do menor autovalor; generalização a outras geometrias e polarizações; estabilidade dinâmica completa e compatibilidade FLRW global.

## Reprodução

\`python verificadores/avaliacao-hessiana-truncada-QQQ-hQQ-etapa254.py\`.
