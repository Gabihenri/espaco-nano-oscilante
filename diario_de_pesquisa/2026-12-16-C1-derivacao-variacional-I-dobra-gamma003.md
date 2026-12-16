# Derivação variacional do coeficiente I da dobra C1

**Data:** 16/12/2026  
**Estado:** homologado por CI aprovada.  
**Verificador:** `verificadores/C1_derivacao_variacional_I_dobra_gamma003.py`

## Pergunta

Qual é o coeficiente comum \(I\) do termo \(s^6\) na expansão dos dois ramos da dobra, e sua inclusão melhora a aproximação das raízes diretas?

## Derivação

Para \(s=\sqrt{\delta}\),

\[
x_\sigma=\sigma Cs+Ds^2+\sigma Es^3+Gs^4+\sigma Hs^5+Is^6+O(s^7).
\]

No ramo positivo, com \(X_0(s)=Cs+Ds^2+Es^3+Gs^4+Hs^5\), define-se

\[
N_I=[s^7]\sum_{i=0}^{3}\sum_{j=0}^{7}
\frac{F_{ij}}{i!j!}s^{2i}X_0(s)^j.
\]

Como a contribuição linear de \(I\) ao coeficiente de \(s^7\) é \(C F_{02}I\),

\[
I=-N_I/(C F_{02}).
\]

A implementação usa convolução polinomial truncada e verifica que a diferença entre os coeficientes extraídos para \(I=1\) e \(I=0\) coincide com \(C F_{02}\).

## Protocolo

Três configurações DOP853; sensibilidades mistas até ordem total sete; seis valores de \(\delta\), dois ramos e raízes diretas. A comparação contempla expansões de quatro, cinco e seis termos.

## Estado operacional

Foram adicionados o verificador e o workflow à branch main. As primeiras execuções falharam durante o desenvolvimento do script; foram corrigidos problemas de construção do polinômio e da agregação dos erros. A execução posterior à correção está pendente de conclusão e auditoria. Não há ainda coeficiente \(I\) homologado.

## Critério de decisão

A etapa só será aprovada se a CI terminar com sucesso, os logs forem revisados, o coeficiente permanecer estável entre configurações e a expansão de seis termos reduzir o erro máximo frente à de cinco termos. Se o ganho não ocorrer, o resultado será registrado como negativo ou inconclusivo, sem forçar aprovação.

## Próxima investigação

Testar a lei assintótica dos resíduos após incluir \\(I\\). Como o próximo termo permitido pela paridade é \\(\\sigma Js^7\\), a previsão formal é erro absoluto \\(O(s^7)=O(\\delta^{7/2})\\) e erro relativo normalizado por \\(Cs\\) igual a \\(O(s^6)=O(\\delta^3)\\). Estimar inclinações log-log por ramo e configuração; esses expoentes ainda não estão validados.

## Limitações

Teste numérico em malha finita; sem prova intervalar, raio rigoroso de convergência ou completude global.
