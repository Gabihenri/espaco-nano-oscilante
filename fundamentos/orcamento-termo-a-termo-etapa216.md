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
