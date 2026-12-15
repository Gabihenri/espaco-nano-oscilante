# Derivada funcional espacial independente do vértice hQQ — Etapa 218

## 1. Questão

A comparação anterior usou kernels de Fourier para avaliar a ação, mas ainda era necessário auditar explicitamente a variação dos termos que contêm derivadas espaciais do tensor. A Etapa 218 calcula a derivada de Euler–Lagrange espacial em espaço real, integrando por partes, e a confronta com o kernel de Fourier publicado na Etapa 214.

## 2. Parte gravitacional

A parte da ação que depende de \(R^i{}_j\) pode ser escrita como
\[
\mathcal L_R=\frac{a^3}{2\kappa}C^j{}_iR^i{}_j,\qquad
C^j{}_i=4H\alpha_1\delta^j_i+2S^j{}_i-2(\operatorname{tr}S)\delta^j_i.
\]
Com
\[
R^i{}_j=a^{-2}\left[
\gamma^{ik}\partial_k\partial_j\chi_1+
\delta^{i\ell}\Gamma^{m(1)}{}_{\ell j}\partial_m\chi_1
\right],
\]
e
\[
\delta\Gamma^m{}_{\ell j}
=\frac12(\partial_\ell\delta\gamma_{mj}
+\partial_j\delta\gamma_{m\ell}
-\partial_m\delta\gamma_{\ell j}),
\]
a variação espacial contém uma parte algébrica e uma parte de integração por partes. Para \(\gamma_{ab}=\gamma_{ba}\), o coeficiente de Euler–Lagrange é a simetrização em \(a,b\) de
\[
\frac{a^3}{2\kappa a^2}\left\{
C^j{}_a\,\partial_b\partial_j\chi_1
+\frac12\left[
-\partial_\ell(C^b{}_\ell\partial_a\chi_1)
-\partial_j(C^j{}_b\partial_a\chi_1)
+\partial_m(C^b{}_a\partial_m\chi_1)
\right]\right\}.
\]
A fórmula foi implementada diretamente com derivadas espectrais em uma caixa periódica. O termo temporal \(-2\alpha_1\operatorname{tr}(TS)\) não entra nesta variação espacial; sua contribuição \(-\dot B\) continua tratada pela derivada analítica da Etapa 215.

## 3. Parte matéria–shift

Como não há derivada de \(\gamma_{ij}\) nesse termo,
\[
\mathcal L_{\rm shift}
=a\dot{\bar\phi}\gamma_{ij}\partial_j\chi_1\partial_iQ,
\]
a derivada funcional é a parte simétrica de
\(a\dot{\bar\phi}\partial_j\chi_1\partial_iQ\).
O vértice direto é incluído como controle.

## 4. Comparação

Para duas tríades não colineares (90° e 45°), em seis instantes do intervalo temporal, comparamos:
1. derivada funcional espacial em espaço real;
2. coeficientes independentes dos kernels de Fourier da Etapa 214.

Nenhum fator de calibração é introduzido. O teste compara separadamente o vértice direto, matéria–shift e gravitação dependente de \(R^i{}_j\).

## 5. Classificação

**Derivado:** expressão de Euler–Lagrange espacial para os termos \(R^i{}_j\), com simetrização do tensor variado.

**Verificado numericamente:** concordância ou discrepância entre essa expressão independente e os kernels Fourier, conforme relatório da CI.

**Ainda em aberto:** o termo temporal \(B\), a identidade completa ADM–ação, a análise de fronteiras temporais e a eventual equivalência módulo equações lineares. Esta etapa não prova estabilidade física nem backreaction.


## 6. Resultados da CI

Execução \`49669870026\`: dois testes aprovados. Para cada tríade, seis instantes foram comparados. Em todos os três blocos (direto, matéria–shift e gravitação dependente de \(R^i{}_j\)), a derivada funcional espacial em espaço real coincide com o kernel de Fourier.

Maior erro relativo observado:
- 90°: direto \(2.86\times10^{-16}\); matéria–shift \(3.05\times10^{-16}\); gravitação \(7.90\times10^{-16}\).
- 45°: direto \(6.15\times10^{-16}\); matéria–shift \(3.99\times10^{-16}\); gravitação \(1.81\times10^{-15}\).

Os resultados são compatíveis com precisão de máquina. Isso verifica, neste truncamento e nas configurações testadas, que as derivadas espaciais de \(\gamma_{ij}\) e as integrações por partes da conexão linear foram incluídas corretamente no kernel \(A_{\rm grav}\). A contribuição temporal \(-\dot B\) não foi rederivada nesta etapa.

## 7. Consequência para a discrepância ADM–ação

A hipótese de que o resíduo das Etapas 212–217 seja causado simplesmente pela omissão da derivada espacial de Euler–Lagrange no kernel Fourier fica **desfavorecida**: o operador espacial independente reproduz o kernel existente em precisão de máquina.

O resíduo total anterior continua sem explicação. A próxima auditoria deve se concentrar na contribuição temporal \(B\), nas convenções entre \(E_{ij}\) e \(E^i{}_j\), e na redução da diferença a combinações das equações lineares dos modos e das restrições. A equivalência completa ainda não foi demonstrada.
