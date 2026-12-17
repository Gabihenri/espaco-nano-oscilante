# Auditoria independente de reprodução — Etapa 185

**Data:** 17/12/2026  
**Escopo:** reprodução numérica independente do benchmark espectral e dos quatro critérios de teste.

## 1. Método

O código do repositório foi inspecionado e reproduzido em ambiente Python com NumPy e SciPy. A matriz de derivação espectral, o operador conservativo
\[
A_h=W^{-1}(-D^T K D),
\quad W=\operatorname{diag}(e^{3\phi}),
\quad K=\operatorname{diag}(e^\phi),
\]
e a evolução por scipy.sparse.linalg.expm_multiply foram reimplementados a partir do script versionado.

## 2. Reprodução dos quatro testes

Os quatro critérios do arquivo de testes foram executados novamente:

1. autoadjunção ponderada e conservação da massa ponderada;
2. razão de erro ao reduzir \(\varepsilon\) pela metade;
3. estabilidade entre \(N=64\) e \(N=128\);
4. presença dos modos laterais.

**Resultado nesta reprodução inicial:** 4/4 critérios aprovados. Em seguida, o teste de resto quadrático foi estendido a amplitudes menores; a execução remota dessa nova revisão aguarda confirmação.

Valores de controle para \((N,\varepsilon,q,k,s)=(64,0.02,3,2,0.03)\):
- razão entre erros para \(\varepsilon=0.04\) e \(0.02\): \(4.0008860079\);
- diferença relativa do erro entre \(N=64\) e \(N=128\): \(1.88997\times10^{-11}\);
- coeficiente do modo \(q-k=1\): \(0.006212602780\);
- coeficiente do modo central \(q=3\): \(0.763318260222\);
- coeficiente do modo \(q+k=5\): \(0.002182617604\).

## 3. Varredura de resolução

Para \(\varepsilon=0.02\), a reprodução em \(N=64,96,128,192\) confirmou:

| \((q,k,s)\) | Erro relativo |
|---|---:|
| (3,2,0.03) | \(1.25624645\times10^{-4}\) |
| (4,1,0.02) | \(1.15738461\times10^{-4}\) |
| (5,3,0.01) | \(1.14026647\times10^{-4}\) |

As variações entre as resoluções foram inferiores a \(1.4\times10^{-10}\) em termos relativos para esses três casos. A deriva da massa ponderada permaneceu abaixo de \(8.3\times10^{-15}\); o defeito de autoadjunção permaneceu abaixo de \(1.5\times10^{-16}\).

## 4. Conclusão e limites

A reprodução independente confirma a estabilidade numérica dos casos de baixa frequência testados e a escala quadrática do resto da aproximação de primeira ordem. Isso sustenta a implementação e o cálculo reportado, mas não constitui prova analítica de convergência para todos os modos, amplitudes ou parâmetros.

O resultado é matemático-numérico. Não estabelece origem física do parâmetro de difusão \(s\), oscilação métrica nanométrica, solução das equações de Einstein ou backreaction.

## 5. CI remota

O workflow específico da Etapa 185 foi adicionado ao repositório. A consulta aos status e às execuções de workflow não retornou registros para o commit consultado. Portanto, a CI remota permanece **não confirmada**; os quatro critérios acima foram reproduzidos localmente.

## 6. Extensão do teste de amplitude

O teste automatizado foi ampliado para verificar também \\(\\varepsilon=0.02,0.01,0.005\\), com \\(N=96,q=3,k=2,s=0.03\\). A reprodução local independente obteve:

| \\(\\varepsilon\\) | Erro relativo |
|---:|---:|
| 0,02 | \\(1.25624645\\times10^{-4}\\) |
| 0,01 | \\(3.14044193\\times10^{-5}\\) |
| 0,005 | \\(7.85099589\\times10^{-6}\\) |

As razões sucessivas são aproximadamente 4,00089 e 4,00022. Portanto, a escala quadrática permanece observável até \\(\\varepsilon=0.005\\) neste caso. O arquivo de testes passou a conter cinco testes nesta revisão intermediária e seis após a inclusão da expansão de segunda ordem. A execução GitHub Actions #2 (run ID 50152227746), disparada pelo commit de extensão dos testes `0aa665a69cd5ff21adb468b911dd3dd47481ae37`, terminou com conclusão `success`; o job `tests` e a etapa `Run Etapa 185 regression tests` também concluíram com sucesso.

## 7. Expansão de Duhamel até segunda ordem

A etapa foi ampliada para além da aproximação linear. Para \(f(x)=\cos(kx)\) e \(\phi=\varepsilon f\), a matriz do operador discreto admite a expansão
\[
A(\varepsilon)=A_0+\varepsilon A_1+\varepsilon^2 A_2+O(\varepsilon^3),
\]
com
\[
A_0=-D^TD,\quad B_1=-D^TFD,\quad B_2=-\tfrac12D^TF^2D,
\]
\[
A_1=B_1-3FA_0,\qquad
A_2=B_2-3FB_1+\tfrac92F^2A_0,
\]
onde \(F=\operatorname{diag}(f)\). A evolução perturbativa foi calculada simultaneamente pelo sistema triangular
\[
u_0'=A_0u_0,\quad
u_1'=A_0u_1+A_1u_0,\quad
u_2'=A_0u_2+A_1u_1+A_2u_0,
\]
e comparada com a evolução exata do operador \(A(\varepsilon)\). Assim, a aproximação de segunda ordem é \(u_0+\varepsilon u_1+\varepsilon^2u_2\).

Para \(N=64,q=3,k=2,s=0.03\), os erros relativos de segunda ordem foram:

| \(\varepsilon\) | Erro relativo |
|---:|---:|
| 0,04 | \(8.36073431\times10^{-6}\) |
| 0,02 | \(1.04527077\times10^{-6}\) |
| 0,01 | \(1.30664429\times10^{-7}\) |
| 0,005 | \(1.63332266\times10^{-8}\) |

As razões sucessivas são 7,99863; 7,99966; 7,99992, consistentes com resto cúbico \(O(\varepsilon^3)\) na faixa testada. A interpretação é numérica e local aos parâmetros amostrados; não substitui uma prova analítica uniforme.

O novo teste test_second_order_duhamel_remainder_is_cubic foi incorporado. A GitHub Actions #4, run ID 50152424273, concluiu com success: **6 testes executados, todos aprovados**. O log confirma explicitamente a aprovação do teste de resto cúbico.
