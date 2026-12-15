# Resíduo das equações lineares e restrições — Etapa 220

## 1. Pergunta

A diferença persistente entre a fonte geométrica ADM e a fonte obtida da ação cúbica poderia ser explicada pelo erro numérico das soluções escalares ou por violações das restrições lineares?

Esta etapa testa essa possibilidade sem substituir o problema analítico de equivalência por um ajuste numérico.

## 2. Diagnóstico das equações de movimento

Para cada modo escalar:
\[
\mathcal E_k[Q]=\ddot Q_k+3H\dot Q_k+
\left(\frac{k^2}{a^2}+M_Q^2\right)Q_k.
\]
A derivada primeira e a segunda são estimadas independentemente da interpolação densa por fórmulas centradas de cinco pontos:
\[
D_5 f=\frac{f(t-2h)-8f(t-h)+8f(t+h)-f(t+2h)}{12h},
\]
\[
D_5^{(2)}f=\frac{-f(t+2h)+16f(t+h)-30f(t)+16f(t-h)-f(t-2h)}
{12h^2}.
\]
O resíduo é normalizado pela soma dos módulos dos três termos da EOM, não pela amplitude isolada de \(Q\).

## 3. Restrições lineares

Lapse:
\[
G_\alpha=\alpha_1-\frac{\kappa\dot{\bar\phi}}{2H}Q.
\]
Restrição de momento/shift, na convenção de Fourier \(\partial^2\to-k^2\):
\[
G_\chi=k^2\chi_1-\frac{\kappa a^2}{2H}
(\dot{\bar\phi}\dot Q+V_\phi Q+2V\alpha_1).
\]
Ambas são avaliadas modo a modo. A escala relativa de \(G_\chi\) é a soma dos módulos dos dois lados.

## 4. Comparação das fontes

Em cada tríade, comparamos a fonte geométrica da Etapa 214 com
\[
S_{\rm ação}=\frac{8\kappa}{a^3}(A-\dot B),
\]
usando \(\dot B\) analítico da Etapa 215. Assim, o teste não reutiliza a spline temporal da Etapa 212. O resíduo entre fontes é medido na mesma malha temporal e normalizado pelo máximo da fonte geométrica.

## 5. Escopo

O teste verifica se a discrepância é compatível com erro numérico do integrador ou com falha algébrica nas restrições lineares implementadas. Não demonstra, por si só, uma identidade analítica módulo equações de movimento: uma diferença proporcional a uma EOM exata pode desaparecer apenas após uma transformação de campo ou uma integração por partes, que requer derivação explícita.

## 6. Resultados da CI

Os valores quantitativos, os máximos e os tempos correspondentes são registrados no diário após a execução. Os testes não forçam a discrepância a zero; exigem apenas que as EOM e restrições fechem numericamente e que a diferença entre fontes permaneça mensurável.

## 7. Classificação

**Verificado numericamente:** fechamento das EOM por diferenças finitas independentes, fechamento das restrições lineares e persistência do resíduo ADM–ação.

**Não demonstrado:** identidade analítica entre as duas fontes, redução por redefinição de variável, equivalência de fronteira ou interpretação física do resíduo.


## 8. Resultados quantitativos e histórico de CI

A execução final da auditoria, CI \`49671269264\`, concluiu os três testes com sucesso.

Foram avaliados 20 pares modo-tempo (dois modos escalares em cinco instantes, para cada uma das duas configurações):
- resíduo relativo máximo da EOM escalar por diferenças finitas: \(4.21\times10^{-7}\);
- diferença relativa máxima entre \(\dot Q\) por diferenças finitas e a derivada fornecida pelo integrador: \(4.06\times10^{-8}\);
- resíduo da restrição de lapse: zero nos pontos testados, à precisão de máquina;
- resíduo relativo da restrição de shift: máximo \(2.54\times10^{-16}\).

A comparação das fontes, usando a malha comum \(t\in[-3,3]\), \(\Delta t=0.01\) e \(\dot B\) analítico, reproduziu:
- 90°: resíduo absoluto máximo \(1.6891530\times10^{-7}\), em \(t=0.26\), equivalente a \(0.9801743\%\) da escala máxima geométrica;
- 45°: resíduo absoluto máximo \(5.0389380\times10^{-8}\), em \(t=0.10\), equivalente a \(0.5847567\%\).

**Interpretação:** o resíduo das fontes é muitas ordens de grandeza maior que o erro numérico observado na EOM e nas restrições. Portanto, ele não é explicado por erro de integração ou por falha numérica no fechamento das restrições lineares. Isso ainda não exclui uma diferença analítica proporcional às EOM ou gerada por integração por partes/redefinição de variável; tal identidade precisa ser derivada, não inferida apenas por avaliação numérica.

**Histórico de validação:** as primeiras execuções falharam por problemas no próprio verificador (ordem de argumentos, intervalo temporal incompatível com a normalização de referência e quebra de linha literal na edição do Python). Esses problemas foram corrigidos; a execução final acima é a validação aprovada. Os resultados de execuções falhas não foram usados como evidência científica.
