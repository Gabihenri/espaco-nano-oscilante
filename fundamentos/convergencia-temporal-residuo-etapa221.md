# Convergência temporal do resíduo ADM–ação — Etapa 221

## 1. Objetivo
Testar se a discrepância entre a fonte geométrica ADM e a fonte derivada da ação cúbica é artefato da resolução temporal usada na comparação anterior.

## 2. Observável numérico
Para cada configuração, usa-se o resíduo relativo
\[
\epsilon_{\rm rel}(\Delta t)=
\frac{\max_{t\in[-3,3]}|S_{\rm geom}(t)-S_{\rm ação}(t)|}
{\max_{t\in[-3,3]}|S_{\rm geom}(t)|}.
\]
O resíduo absoluto máximo e o instante em que ocorre também são registrados.

## 3. Refinamento
São comparados \(\Delta t=0.02,0.01,0.005\), mantendo fixos os demais ingredientes do verificador da Etapa 220. As tríades são:
\[
(p,q)=((2,0,0),(0,1,0)),\qquad
(p,q)=((2,0,0),(1,1,0)).
\]
A comparação usa a derivada analítica de \(B\), e não uma spline temporal.

## 4. Fronteiras
Os valores de \(B(-3)\) e \(B(3)\) são registrados como controle. Não se presume que sejam nulos. A interpretação de um termo de fronteira depende das condições variacionais impostas ao campo tensorial.

## 5. Interpretação permitida
Estabilidade sob refinamento temporal enfraquece a hipótese de que o resíduo observado decorra apenas da malha temporal escolhida. Não prova identidade nem inequivalência analítica das formulações: ainda pode existir uma diferença proporcional às equações de movimento, uma integração por partes espacial/temporal ou uma transformação de variável.

## 6. Classificação
- **Demonstrado por derivação:** a definição do observável e a necessidade de manter explícitas as condições de fronteira.
- **Verificado numericamente, se a CI aprovar:** estabilidade do resíduo nas malhas testadas.
- **Em aberto:** limite contínuo rigoroso, identidade funcional ADM–ação e interpretação física.
