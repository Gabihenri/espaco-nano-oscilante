# Diagnóstico da discrepância não direta ADM–ação — Etapa 213

## 1. Estado inicial

HEAD confirmado antes da etapa: \`6ceb3d34f30939f234ce0fb6808c9b785c9243bf\`. A CI da Etapa 212 (\`49665988740\`) terminou com sucesso; esse resultado valida o critério diagnóstico de 3%, não equivalência matemática. O termo direto foi confirmado com erro relativo \(3.93\times10^{-16}\), enquanto as fontes totais diferiram em 2.4398% (90°) e 1.8286% (45°).

## 2. Objetivo

Separar as contribuições geométricas
\[
(J_{\rm Lie},J_{\rm ext},J_{\rm mat})
\]
das contribuições variacionais
\[
(S_{\rm direto},S_{\rm shift},S_{\rm grav,estático},S_{\rm grav,velocidade}),
\]
sem ajustar fatores. O termo de velocidade corresponde a \(-\dot B\), com a mesma conversão \(8\kappa/a^3\) usada na Etapa 212.

## 3. Hipóteses de correspondência a testar

A auditoria mede, separadamente:
- \(J_{\rm Lie}\) versus o termo de shift da ação;
- \(J_{\rm Lie}\) versus shift mais termos gravitacionais sem \(\dot\gamma\);
- \(J_{\rm ext}\) versus \(-\dot B\);
- \(J_{\rm ext}\) versus os termos gravitacionais completos;
- soma geométrica não direta versus soma variacional não direta.

Essas comparações são diagnósticas: os blocos individuais não precisam corresponder um a um, pois integrações por partes e uso das restrições podem redistribuir contribuições. A comparação física final é a soma total.

## 4. Controle numérico

Repetir para as tríades de 90° e 45°, com passo temporal reduzido de 0.02 para 0.01. O código reporta erros relativos máximos sem recalibrar coeficientes. A normalização do termo direto da Etapa 212 permanece como controle independente.

## 5. Limites

Uma diferença que persiste sob refinamento temporal aponta para discrepância algébrica, convenção ou omissão; uma diferença que diminui indica erro numérico na derivada temporal de \(B\). A comparação planar não prova equivalência em três dimensões, nem calcula observáveis ou backreaction. O resultado final depende da CI e deve preservar qualquer discrepância residual.


## 6. Resultados da execução

A CI \`49666456879\` terminou com sucesso. Os erros relativos máximos das comparações exploratórias de blocos foram:

| Diagnóstico | 90° | 45° |
|---|---:|---:|
| Lie versus shift da ação | 0.5000 | 1.5477 |
| Lie versus shift + gravidade estática | 0.8051 | 1.2825 |
| Extrínseco versus termo \(-\dot B\) | 2.8353 | 5.0437 |
| Extrínseco versus gravidade estática + \(-\dot B\) | 3.9732 | 2.9791 |
| Soma geométrica não direta versus soma variacional não direta | 2.1075 | 1.6286 |

Esses números são razões de discrepância normalizadas pelo máximo do bloco variacional comparado. Não são percentuais de contribuição física. Eles mostram que não existe correspondência simples, bloco a bloco, entre as decomposições escolhidas; integrações por partes e rearranjos via restrições podem misturar os termos.

A comparação total reproduz os desvios da Etapa 212:
- 90°: \(2.4403\%\);
- 45°: \(1.8286\%\).

O refinamento temporal \(0.02\to0.01\) altera o desvio total em apenas \(1.04\times10^{-6}\) (90°) e \(6.15\times10^{-9}\) (45°). A diferença total, portanto, não é explicada pela resolução temporal usada para diferenciar \(B(t)\). A comparação do vértice direto permanece dentro de \(10^{-9}\).

## 7. Conclusão

**Confirmado:** o controle direto continua consistente; a discrepância total não desaparece com o refinamento temporal; a decomposição escolhida não permite identificar uma equivalência simples entre blocos individuais.

**Não localizado:** ainda não foi demonstrado se a origem está numa omissão da fonte geométrica, numa convenção/normalização do funcional variacional, ou numa implementação incorreta de algum termo não direto. Os testes de blocos são diagnósticos, não uma prova algébrica.

A etapa seguinte deve derivar a projeção TT da equação ADM e a variação da ação em notação Fourier simbólica, mantendo os mesmos pares ordenados \((\mathbf p,\mathbf q)\), antes de qualquer integração temporal. Não promover equivalência total até a identidade dos kernels ser demonstrada.


## 8. Errata da Etapa 214

Os números desta etapa foram calculados usando o verificador-base da Etapa 212, que continha o mesmo erro de implementação no bloco extrínseco: a subtração de \(-\operatorname{tr}(X)X_{ij}\) era repetida três vezes. A Etapa 214 corrigiu a indentação e reconstruiu os kernels em Fourier. Assim, os desvios de 2.4403% e 1.8286% aqui registrados são históricos e estão superados. Com o código corrigido, os desvios totais são 0.9840739% (90°) e 0.5870830% (45°). A conclusão de que o refinamento temporal não explicava o desvio continua sendo uma observação do cálculo antigo, mas a investigação numérica deve prosseguir usando o verificador corrigido.
