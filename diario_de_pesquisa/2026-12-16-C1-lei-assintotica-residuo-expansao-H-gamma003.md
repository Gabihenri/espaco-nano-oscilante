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

## Resultados auditados

A CI 49870917385 (job 153680577354) concluiu com `success`; os logs completos foram revisados. Commit testado: `5c52c58c6012477c93b6f76d1f6ca8be9110ddd9`.

As três configurações DOP853 reproduziram:

- \(\varepsilon_c=0{,}71207572948338\), \(\Omega_c=0{,}638124856774670\);
- \(C=0{,}05725133012512\), \(D=-0{,}08995695476375\);
- \(E=0{,}09524954217961\), \(G=-0{,}08270241182835\), \(H=0{,}06866250048427\).

Foram calculadas 90 raízes diretas (15 valores de \(\delta\), dois ramos, três configurações). Na faixa \(\delta\ge5\times10^{-4}\), as inclinações log-log foram:

| Configuração | Ramo | Erro absoluto | Erro relativo normalizado |
|---|---:|---:|---:|
| 1 | − | 3,06524945 | 2,56524945 |
| 1 | + | 2,93000274 | 2,43000274 |
| 2 | − | 3,06949031 | 2,56949031 |
| 2 | + | 2,92717226 | 2,42717226 |
| 3 | − | 3,06633793 | 2,56633793 |
| 3 | + | 2,93041884 | 2,43041884 |

Os expoentes observados são compatíveis com as previsões formais 3 e 2,5, dentro da banda operacional predefinida. A diferença entre ramos é sistemática na faixa ajustada e deve ser preservada, em vez de ocultada por agregação.

Controles: deriva do ponto crítico \(1{,}221245\times10^{-14}\); deriva relativa dos coeficientes \(6{,}139533\times10^{-14}\); deriva das raízes entre configurações \(6{,}317169\times10^{-14}\); resíduo máximo de Liouville \(7{,}327472\times10^{-15}\). A mediana das inclinações locais relativas foi 2,49696877, com intervalo observado [2,40347044; 2,59107849].

## Conclusão e limites

A auditoria numérica sustenta, na faixa e nas configurações testadas, a lei observada \(|\Omega_\pm-\Omega_\pm^{(5)}|\) com inclinação próxima de 3 e o erro relativo normalizado com inclinação próxima de 2,5. Isso é evidência computacional consistente com \(O(\delta^3)\) e \(O(\delta^{5/2})\), não uma demonstração matemática dessas ordens no limite \(\delta\to0\).

As regressões são em malha finita; a faixa inferior sofre sensibilidade ao piso numérico, e a dispersão entre configurações não é um limite certificado de erro. Não há prova intervalar, raio rigoroso de convergência, analiticidade global ou completude das raízes.

## Limitações previstas

A regressão finita não prova convergência da série nem estabelece raio de convergência. A dispersão entre configurações é um diagnóstico, não um limite rigoroso de erro.
