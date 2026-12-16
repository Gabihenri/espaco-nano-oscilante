# Lei assintótica do resíduo da expansão de cinco termos C1

**Data:** 16/12/2026  
**CI:** 49870917385 — aprovada; job 153680577354; commit testado `5c52c58c6012477c93b6f76d1f6ca8be9110ddd9`  
**Verificador:** `verificadores/C1_lei_assintotica_residuo_H_gamma003.py`

## Pergunta

O erro após truncar a expansão de cinco termos obedece, na faixa numérica observável, às ordens esperadas \(\delta^3\) para o erro absoluto e \(\delta^{5/2}\) para o erro relativo normalizado por \(C\sqrt{\delta}\)?

## Hipótese formal

Como o primeiro termo omitido é \(O(s^6)\), com \(s=\sqrt{\delta}\), espera-se erro absoluto \(O(\delta^3)\) e erro relativo normalizado \(O(\delta^{5/2})\).

## Protocolo

A análise usa os dois ramos, 15 valores de \(\delta\), três configurações DOP853 e 90 raízes diretas. Os ajustes log-log são separados por ramo e configuração. A faixa principal é \(\delta\ge5\times10^{-4}\); a dispersão entre configurações em cada ponto é registrada para identificar sensibilidade ao piso numérico.

## Estado

Verificador e workflow adicionados à branch main. A execução 49870917385 foi iniciada; ainda não há resultados. Nenhum expoente será homologado antes da conclusão e auditoria dos logs.

## Limitações previstas

A regressão finita não prova convergência da série nem estabelece raio de convergência. A dispersão entre configurações é um diagnóstico, não um limite rigoroso de erro.
