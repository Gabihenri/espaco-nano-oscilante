# Auditoria temporal independente do coeficiente B — Etapa 219

## 1. Objetivo

A Etapa 218 confirmou a variação funcional espacial, enquanto a Etapa 215 verificou uma expressão analítica para \(\dot B\). Nesta etapa, construímos um caminho independente em espaço real para extrair \(B(t)\) diretamente da densidade ADM cúbica e comparamos:
1. o coeficiente real-espacial com a convolução de modos assinados;
2. a derivada temporal de cinco pontos do coeficiente real-espacial com a expressão analítica de \(\dot B\).

## 2. Definição variacional

A parcela que contém a velocidade tensorial é
\[
L_B(t)=-\frac{a^3}{\kappa}
\int d^3x\,\alpha_1\operatorname{tr}(T S),
\qquad
T^i{}_j=\frac12\dot\gamma^i{}_j.
\]
Para uma amplitude tensorial \(h(t)\) com perfil fixo \(e_{ij}\cos(\mathbf k\cdot\mathbf x)\), escrevemos
\[
L_B=B(t)\dot h(t).
\]
A equação de Euler–Lagrange recebe a contribuição
\[
\frac{\partial L_B}{\partial h}
-\frac{d}{dt}\frac{\partial L_B}{\partial\dot h}
=-\dot B(t).
\]
A derivada é da função completa \(B(t)\), incluindo fatores de \(a^3\), lapse e shift. Não se pode descartar \(-\dot B\) como uma fronteira temporal sem simultaneamente transformar a ação e seus dados de fronteira.

## 3. Dois caminhos de cálculo

**Caminho A — espaço real:** extrai \(B(t)\) como o quarto coeficiente da densidade ADM cúbica, usando os campos escalares na caixa periódica, \(T_{ij}=\dot\gamma_{ij}/2\), e a projeção no modo tensorial de saída.

**Caminho B — Fourier:** calcula \(B(t)\) e \(\dot B(t)\) por soma explícita dos modos assinados \(\pm p,\pm q\), com as amplitudes de Fourier correspondentes.

A derivada numérica independente do caminho A usa a fórmula centrada de cinco pontos:
\[
\dot B(t)\simeq
\frac{B(t-2h)-8B(t-h)+8B(t+h)-B(t+2h)}{12h}.
\]
Ela é comparada com a derivada analítica que usa as equações lineares dos modos e as restrições lineares. Nenhum coeficiente é calibrado.

## 4. Configurações

Duas tríades planares não colineares:
- 90°: \(p=(2,0,0)\), \(q=(0,1,0)\);
- 45°: \(p=(2,0,0)\), \(q=(1,1,0)\).

Cinco instantes interiores no intervalo \([-3,3]\), com \(h=2\times10^{-4}\). O verificador também registra os valores de \(B\) nos extremos temporais, sem assumir que a fronteira desaparece.

## 5. Classificação

**Derivado:** a contribuição temporal à equação de Euler–Lagrange é \(-\dot B\), e a integração por partes temporal altera a ação por um termo de fronteira que deve ser acompanhado.

**Verificado numericamente:** concordância entre a extração real-espacial e a convolução Fourier para \(B\), e entre a derivada de cinco pontos e a expressão analítica para \(\dot B\), conforme resultados da CI.

**Em aberto:** a discrepância total ADM–ação; a redução dessa discrepância módulo equações lineares; e a comparação das fronteiras temporais sob as mesmas condições variacionais. O teste não demonstra equivalência completa nem descarta termos de fronteira em outros setores.


## 6. Resultados da CI

Execução \`49670402351\`: três testes concluídos com sucesso.

Em ambas as tríades e nos cinco instantes:
- \(B_{\rm real}\) concorda com a convolução Fourier com erro relativo máximo da ordem de \(4.5\times10^{-16}\);
- a derivada centrada de cinco pontos concorda com \(\dot B\) analítico com erro relativo máximo observado \(4.90\times10^{-9}\).

Alguns exemplos:
- 90°, \(t=0.3\): \(B=-5.5042362682\times10^{-9}\), \(\dot B=-2.9425907037\times10^{-8}\);
- 45°, \(t=0.3\): \(B=1.8088884062\times10^{-9}\), \(\dot B=7.4727912686\times10^{-9}\).

No controle de fronteira para a tríade de 90°:
\[
B(-3)=5.8821315009\times10^{-12},\qquad
B(3)=2.9458110049\times10^{-9}.
\]
Logo, \(B\) não é identicamente nulo nos extremos escolhidos. Ao integrar \(B\dot h\) por partes, surge \([Bh]_{-3}^{3}\). Esse termo só pode ser omitido sob condições de fronteira apropriadas para a variação e para a equivalência entre ações; não deve ser descartado apenas por conveniência algébrica.

## 7. Conclusão

A contribuição temporal \(-\dot B\) foi confirmada por uma extração real-espacial independente e por diferenciação numérica de cinco pontos. Portanto, a implementação de \(B\) e sua derivada analítica não explicam o resíduo subpercentual anterior.

O resultado de fronteira é uma cautela variacional concreta, não a identificação da origem do resíduo: com \(\delta h=0\) nas extremidades, o termo de fronteira não altera as equações de Euler–Lagrange, embora permaneça na relação entre os funcionais de ação. A discrepância entre as fontes ADM e variacional continua em aberto e exige comparação sob condições de contorno explicitamente fixadas.
