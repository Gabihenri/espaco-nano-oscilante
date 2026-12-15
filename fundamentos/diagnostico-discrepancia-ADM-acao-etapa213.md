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
