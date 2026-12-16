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

## Execução e auditoria

- CI `49879205583`, job `153709928766`: `success`.
- Commit testado: `be5897fc0259f4d25af48e8291ed5386a103ce6f`.
- Três configurações DOP853, seis valores de δ, dois ramos: 36 raízes diretas.
- I = 0,01911903351928; valores calculados separadamente nos ramos coincidem até as casas exibidas.
- Deriva do ponto crítico: 8,215650×10⁻¹⁵; deriva relativa máxima dos coeficientes: 2,746692×10⁻¹³.
- Deriva máxima das raízes: 4,796163×10⁻¹⁴; resíduo máximo de Liouville: 8,770762×10⁻¹⁵.
- Erro absoluto máximo com cinco termos: 2,185319×10⁻¹¹; com seis termos: 2,734146×10⁻¹², redução por fator 7,992691.

**Decisão:** etapa aprovada para a malha auditada.

## Critério de decisão

A etapa só será aprovada se a CI terminar com sucesso, os logs forem revisados, o coeficiente permanecer estável entre configurações e a expansão de seis termos reduzir o erro máximo frente à de cinco termos. Se o ganho não ocorrer, o resultado será registrado como negativo ou inconclusivo, sem forçar aprovação.

## Próxima investigação

Testar a lei assintótica dos resíduos após incluir \\(I\\). Como o próximo termo permitido pela paridade é \\(\\sigma Js^7\\), a previsão formal é erro absoluto \\(O(s^7)=O(\\delta^{7/2})\\) e erro relativo normalizado por \\(Cs\\) igual a \\(O(s^6)=O(\\delta^3)\\). Estimar inclinações log-log por ramo e configuração; esses expoentes ainda não estão validados.

## Limitações

Teste numérico em malha finita; sem prova intervalar, raio rigoroso de convergência ou completude global.
