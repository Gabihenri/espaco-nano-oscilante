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

## 7. Resultado da CI

Execução 49671725347: quatro testes aprovados. Para a tríade de 90°, o resíduo relativo foi 0,9801743369% nas três malhas, com máximo absoluto 1,6891530261×10⁻⁷ em t=0,26. Para a tríade de 45°, foi 0,5847566666% em Δt=0,02 e 0,01, e 0,5847714892% em Δt=0,005; o máximo absoluto refinado foi 5,0390656825×10⁻⁸ em t=0,095.

O controle de fronteira retornou B(-3)=5,8821315009×10⁻¹² e B(3)=2,9458110049×10⁻⁹ para a configuração de 90°.

## 8. Conclusão limitada

O resíduo permaneceu subpercentual, finito e praticamente inalterado nas três malhas testadas. Isso sustenta estabilidade numérica temporal no intervalo e nas configurações examinadas. Não constitui prova de convergência uniforme, identidade funcional, inequivalência analítica ou interpretação física. O valor não nulo de B na fronteira direita reforça que a análise variacional deve declarar as condições de contorno.