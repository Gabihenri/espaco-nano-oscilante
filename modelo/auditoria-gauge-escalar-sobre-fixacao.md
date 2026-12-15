# Auditoria de gauge da perturbação escalar: sobre-fixação identificada

**Etapa 34 — auditoria estrutural antes da redução física do setor escalar.**

## 1. Questão examinada

O cálculo anterior adotou simultaneamente
\[
\chi^I=qx^I
\]
e
\[
h_{ij}=a^2e^{2\zeta}\delta_{ij}.
\]
A primeira é a escolha de gauge unitário dos três campos sólidos; a segunda remove o cisalhamento escalar espacial. É necessário verificar se ambas podem ser impostas ao mesmo tempo.

## 2. Contagem das difeomorfias espaciais

Escreva, antes da fixação,
\[
\chi^I=qx^I+\partial^I\pi+\pi_T^I,
\qquad \partial_I\pi_T^I=0,
\]
e decomponha a métrica espacial em setores escalar, vetorial e tensorial. Uma transformação espacial infinitesimal
\[
x^i\mapsto x^i+\xi^i
\]
tem uma parte longitudinal \(\xi^i=\partial^i L\) e uma parte transversal. A transformação longitudinal altera simultaneamente a perturbação escalar dos campos e o cisalhamento escalar da métrica.

O gauge unitário fixa as três perturbações \(\delta\chi^I\) usando as três funções espaciais \(\xi^i\). Depois dessa escolha, não resta uma difeomorfia espacial longitudinal independente para impor também \(E=0\) na métrica. A condição sem cisalhamento escalar é, portanto, uma condição de gauge adicional incompatível em geral com o gauge unitário completo.

A difeomorfia temporal não resolve esse problema: ela não fornece uma transformação espacial longitudinal adicional.

## 3. Consequência para as etapas 30–33

A expansão material da etapa 30 é feita em gauge unitário. A expansão gravitacional das etapas 31–32 pode ser calculada para a parametrização conformemente plana da métrica espacial. Porém, a soma interpretada como sistema físico completamente fixado não é válida enquanto não for incluído o cisalhamento escalar da métrica em gauge unitário.

As restrições que resultam da ação somada anterior são, por isso, apenas equações variacionais formais daquela parametrização sobre-fixada. Não devem ser usadas para inferir:
- ausência ou presença de um modo escalar;
- coeficiente cinético físico;
- velocidade de propagação;
- ghost, instabilidade de gradiente ou estabilidade cosmológica.

A aparente anulação do termo cinético após substituição das restrições formais não é um resultado físico. É um alerta de que o sistema reduzido não foi construído em uma parametrização de gauge consistente.

## 4. Formulação correta a adotar

A rota escolhida para a continuação será o **gauge unitário**, preservando as perturbações escalares permitidas na métrica espacial:
\[
\chi^I=qx^I,
\]
\[
h_{ij}=a^2\left[
(1+2\mathcal R)\delta_{ij}
+2\partial_i\partial_j E
\right]
\]
na parametrização linear, ou uma parametrização exponencial equivalente, mantendo \(E\) até que as restrições e variáveis residuais sejam tratadas corretamente.

A alternativa é trabalhar em gauge sem cisalhamento, mas manter a perturbação longitudinal \(\pi\) dos campos. Não se misturarão as duas escolhas.

## 5. Estado epistemológico

**Resultado estabelecido:** foi identificada uma incompatibilidade de fixação de gauge na construção anterior. A conclusão é estrutural e independe dos valores dos coeficientes \(c_1,c_2\).

**Não estabelecido:** a ação escalar física corrigida, as restrições corretas após a nova parametrização, o espectro de modos e a estabilidade cosmológica.

**Correções publicadas nesta etapa de auditoria:** as etapas 32 e 33 foram atualizadas para corrigir o fator \(H\) no acoplamento lapse–shift e remover o termo espúrio \(H\zeta L\). A etapa 33 também foi reclassificada como soma formal não física até a correção de gauge.

## 6. Próxima etapa

Refazer a expansão ADM escalar em gauge unitário mantendo \(E\), calcular \(B^{IJ}\), \(K_{ij}\), \(K\), \({}^{(3)}R\) e a ação material na mesma parametrização. Só então variar lapse, shift e a variável escalar independente da métrica. A análise de estabilidade será retomada após a obtenção de uma ação reduzida sem sobre-fixação.
