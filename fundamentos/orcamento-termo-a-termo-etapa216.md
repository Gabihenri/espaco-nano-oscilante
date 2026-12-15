# Orçamento termo a termo do resíduo ADM–ação — Etapa 216

## 1. Pergunta

A Etapa 215 mostrou que \(\dot B\) analítico e numérico coincidem, mas não explicou o resíduo subpercentual. Nesta etapa, sem ajustar fatores, decompomos as fontes instantâneas em todos os blocos implementados e isolamos o controle direto.

## 2. Decomposição comparada

Fonte geométrica, já convertida para a normalização da equação tensorial:
\[
S_{\rm geom}=S_{\rm Lie}+S_{\rm ext}+S_{\rm mat}.
\]
Os três termos são, respectivamente, a derivada de Lie quadrática do shift, os produtos quadráticos da curvatura extrínseca e o estresse anisotrópico do escalar.

Fonte variacional:
\[
S_{\rm ação}=\frac{8\kappa}{a^3}
(A_{\rm dir}+A_{\rm shift}+A_{\rm grav}-\dot B).
\]
A derivada \(\dot B\) é a expressão analítica validada na Etapa 215.

A contribuição direta geométrica \(S_{\rm mat}\) é confrontada separadamente com \(8\kappa A_{\rm dir}/a^3\), que já possuía controle independente desde as Etapas 199–201.

## 3. Identidade de fechamento

Definindo:
\[
\Delta_{\rm total}=S_{\rm geom}-S_{\rm ação},
\]
\[
\Delta_{\rm não-dir}=(S_{\rm Lie}+S_{\rm ext})
-\frac{8\kappa}{a^3}(A_{\rm shift}+A_{\rm grav}-\dot B),
\]
e
\[
\Delta_{\rm dir}=S_{\rm mat}-\frac{8\kappa}{a^3}A_{\rm dir},
\]
temos por construção:
\[
\Delta_{\rm total}=\Delta_{\rm não-dir}+\Delta_{\rm dir}.
\]
O verificador exige fechamento numérico e testa separadamente o controle direto. Não exige que \(\Delta_{\rm não-dir}\) seja nulo.

## 4. Escopo

Mesmas tríades planares da Etapa 214, fundo FLRW fixo, gauge espacialmente plano, modos escalares clássicos e intervalo temporal \([-3,3]\). O verificador reporta o máximo absoluto de cada parcela e o resíduo não direto normalizado pelo máximo da fonte geométrica total. Picos individuais podem ocorrer em tempos distintos e não devem ser somados como frações.

## 5. Classificação

**Verificado numericamente:** fechamento da decomposição e controle independente do vértice direto.

**Diagnóstico:** a discrepância total fica inteiramente localizada no setor não direto, dentro da precisão do controle direto.

**Ainda não demonstrado:** qual termo individual do setor não direto está incorreto, ou se a diferença é uma identidade proporcional às equações de movimento, restrições ou termos de fronteira. A decomposição é um orçamento dos kernels implementados, não uma derivação simbólica independente da ação. Nenhuma conclusão física adicional é inferida.


## 6. Resultados da CI

A execução \`49668835110\` concluiu com sucesso (3 testes). Em ambos os triângulos, o vértice direto geométrico e o vértice direto da ação coincidem em precisão de máquina. O fechamento \(\Delta_{\rm total}=\Delta_{\rm não-dir}+\Delta_{\rm dir}\) foi melhor que \(6\times10^{-21}\) em unidades absolutas da fonte.

| Parcela (máximo absoluto no intervalo) | 90° | 45° |
|---|---:|---:|
| Geométrica: Lie | \(4.45833\times10^{-8}\) | \(2.60743\times10^{-8}\) |
| Geométrica: extrínseca | \(1.34505\times10^{-7}\) | \(1.17246\times10^{-7}\) |
| Geométrica: matéria | \(1.72388\times10^{-5}\) | \(8.61939\times10^{-6}\) |
| Ação: direto | \(1.72388\times10^{-5}\) | \(8.61939\times10^{-6}\) |
| Ação: matéria–shift | \(8.91666\times10^{-8}\) | \(2.94447\times10^{-8}\) |
| Ação: gravitação \(A\) | \(1.05421\times10^{-7}\) | \(6.73894\times10^{-8}\) |
| Ação: gravitação \(-\dot B\) | \(1.84595\times10^{-7}\) | \(5.24105\times10^{-8}\) |

O erro relativo do controle direto foi \(2.95\times10^{-16}\) (90°) e \(1.97\times10^{-16}\) (45°). O resíduo relativo total e não direto coincide, respectivamente, em \(0.9801743\%\) e \(0.5847567\%\), confirmando que o resíduo está no conjunto não direto.

**Cuidado:** máximos absolutos de parcelas distintas ocorrem em tempos diferentes; não podem ser somados nem comparados como frações da fonte. A decomposição localiza o resíduo no setor não direto, mas ainda não identifica qual termo individual ou convenção o origina.
