# Validação em precisão estendida da expansão de seis termos após o coeficiente I

**Data:** 16/12/2026  
**Estado:** CI aprovada; validação numérica homologada para a malha testada. As leis assintóticas continuam sem prova rigorosa.  
**Verificador:** `verificadores/C1_validacao_precisao_estendida_residuo_I_gamma003.py`  
**Workflow:** `.github/workflows/C1-validacao-precisao-estendida-residuo-I-gamma003.yml`

## Objetivo e execução

A etapa confronta a expansão de seis termos da dobra C1 com raízes diretas da condição de neutralidade, usando integração de precisão estendida independente da bateria DOP853. A integração usa (u=\Omega t), período (2\pi), e a matriz fundamental da equação amortecida.

- CI válida: `49901771561`, job `153790487475`, conclusão `success`.
- Commit testado: `425e5f2c98400f55af5fcf71a8c820c0df190ae3`.
- Python 3.12, mpmath 1.4.1; 40 e 60 casas decimais, tolerância (10^{-28}), grau 20.
- Seis valores de (delta): (4\times10^{-4}, 5,6\times10^{-4}, 8\times10^{-4}, 1,1\times10^{-3}, 1,5\times10^{-3}, 2\times10^{-3}).
- Dois ramos, total de 12 raízes diretas em cada precisão.

## Resultados

A maior deriva entre as raízes calculadas a 40 e 60 dps foi (5,5436213\times10^{-45}). O maior resíduo da condição de neutralidade foi da ordem de (2,3\times10^{-41}) (40 dps) e (1,6\times10^{-61}) (60 dps). Os resíduos de Liouville ficaram próximos de (4,95\times10^{-35}), refletindo a tolerância configurada para a integração.

O maior erro absoluto entre a raiz direta e o centro da expansão de seis termos foi (3,1673973\times10^{-11}), na malha avaliada.

Regressões log-log globais, separadas por ramo:

| Ramo | Erro absoluto | Erro relativo normalizado |
|---|---:|---:|
| − | 3,49506292198 | 2,99506292198 |
| + | 3,43886582775 | 2,93886582775 |

Os valores são próximos das previsões formais (7/2=3,5) para o erro absoluto e (3) para o erro relativo normalizado. A diferença entre ramos é mantida no registro, em vez de ser ocultada por uma média.

## Interpretação e ressalvas

O teste sustenta, para esta janela finita, que o resíduo da expansão de seis termos segue inclinações log-log compatíveis com as ordens formais. Isso reforça o diagnóstico anterior do piso numérico: a regressão em precisão estendida não depende exclusivamente da dispersão entre três configurações DOP853.

**Não é uma prova de** (O(\delta^{7/2})), (O(\delta^3)), convergência da série, raio de convergência, completude das raízes ou limite quando (delta\to0). As regressões são ajustes em seis pontos, e a precisão 40/60 dps não constitui aritmética intervalar nem um bound rigoroso.

Além disso, os valores numéricos de (arepsilon_c,Omega_c,C,D,E,G,H,I) usados no verificador estão registrados com cerca de 14 casas decimais. A concordância entre 40 e 60 dps demonstra estabilidade da integração e localização de raízes para esses dados fixados; não transforma os coeficientes truncados em constantes conhecidas com 40 ou 60 dígitos. A precisão efetiva da comparação da expansão continua limitada pela precisão dos coeficientes fornecidos.

## Decisão

Homologar a validação numérica em precisão estendida e as inclinações observadas como evidência computacional consistente na malha testada. Manter a lei assintótica como **compatível com os dados, mas não demonstrada**. Próxima etapa recomendada: aumentar a precisão dos próprios coeficientes por derivação variacional em precisão arbitrária ou por certificação intervalar, e só então repetir o estudo de inclinações com janelas aninhadas e controle explícito do erro dos coeficientes.
