# Diagnóstico do piso numérico do resíduo após o coeficiente I — janela detectável, lei ainda não provada

**Data:** 16/12/2026  
**Estado:** CI aprovada; diagnóstico do piso homologado como evidência operacional. A lei assintótica permanece não demonstrada.  
**Verificador:** `verificadores/C1_diagnostico_piso_numerico_residuo_I_gamma003.py`  
**Workflow:** `.github/workflows/C1-diagnostico-piso-numerico-residuo-I-gamma003.yml`

## Pergunta

A sensibilidade das regressões log-log após incluir o coeficiente (I) pode ser explicada por um piso numérico que domina o resíduo nas menores amplitudes? Para responder, comparamos as raízes diretas obtidas por três configurações DOP853 e o afastamento entre a raiz direta e o centro previsto pela expansão de seis termos.

## Execução auditada

- CI `49892422797`, job `153756672821`: `success`.
- Commit testado: `e318560b067be1fc4cc23c852e178f1c1696c426`.
- Três configurações DOP853, dez valores de (delta), dois ramos: 60 raízes diretas.
- Resíduo máximo de Liouville: (9,658940\times10^{-15}).
- A dispersão entre configurações é usada apenas como **estimador operacional** do piso; não é limite rigoroso do erro numérico.
- Os cortes da razão sinal/dispersão são diagnósticos de sensibilidade, não critérios de prova assintótica.

## Sinal em relação à dispersão

| (delta) | Ramo − | Ramo + |
|---:|---:|---:|
| (10^{-4}) | 0,598 | 0,250 |
| (1,4\times10^{-4}) | 0,409 | 1,762 |
| (2\times10^{-4}) | 3,441 | 1,585 |
| (2,8\times10^{-4}) | 0,863 | 1,473 |
| (4\times10^{-4}) | 15,765 | 2,688 |
| (5,6\times10^{-4}) | 38,253 | 188,625 |
| (8\times10^{-4}) | 98,219 | 376,185 |
| (1,1\times10^{-3}) | 248,374 | 414,068 |
| (1,5\times10^{-3}) | 1586,400 | 1548,724 |
| (2\times10^{-3}) | 11411,720 | 8693,393 |

Nas menores amplitudes, o sinal medido é menor que a dispersão entre configurações ou da mesma ordem. A partir de (4\times10^{-4}), o ramo negativo já ultrapassa a dispersão por fator aproximado 15,8, enquanto o positivo ainda apresenta fator 2,69. A partir de (5,6\times10^{-4}), ambos os ramos têm sinal claramente acima da dispersão operacional, embora a razão ainda dependa de (delta) e do ramo.

## Regressões condicionadas ao corte operacional

As inclinações abaixo usam apenas pontos cuja razão sinal/dispersão supera o corte indicado:

| Corte | Ramo | Pontos | Intervalo de (delta) | Erro absoluto | Erro relativo normalizado |
|---:|---:|---:|---:|---:|---:|
| 10 | − | 6 | (4\times10^{-4}) a (2\times10^{-3}) | 3,486778 | 2,986778 |
| 10 | + | 5 | (5,6\times10^{-4}) a (2\times10^{-3}) | 3,451991 | 2,951991 |
| 20 | − | 5 | (5,6\times10^{-4}) a (2\times10^{-3}) | 3,533309 | 3,033309 |
| 20 | + | 5 | (5,6\times10^{-4}) a (2\times10^{-3}) | 3,451991 | 2,951991 |
| 50 | − | 4 | (8\times10^{-4}) a (2\times10^{-3}) | 3,533074 | 3,033074 |
| 50 | + | 5 | (5,6\times10^{-4}) a (2\times10^{-3}) | 3,451991 | 2,951991 |

Os expoentes formais esperados para o resíduo absoluto e para o resíduo relativo normalizado são, respectivamente, (7/2=3,5) e (3). Os ajustes condicionados são próximos desses valores. A concordância melhora em alguns cortes e ramos, mas não é uniforme: o ramo positivo mantém inclinações em torno de 3,452 e 2,952, enquanto o negativo varia de acordo com o corte.

## Decisão científica

O diagnóstico sustenta que a janela inferior da regressão anterior é contaminada por resolução numérica: em (delta\le2,8\times10^{-4}), a razão sinal/dispersão é geralmente inferior a 3,5. Há uma janela detectável, aproximadamente de (5,6\times10^{-4}) a (2\times10^{-3}), em que os ajustes condicionados se aproximam das previsões formais.

**Isso não prova** (O(\delta^{7/2})) nem (O(\delta^3)). A dispersão entre três integrações não é um bound rigoroso, os cortes são operacionais e a janela disponível é finita. O resultado deve ser classificado como evidência numérica sugestiva, mais forte que a regressão global anterior, mas ainda insuficiente para homologar a lei assintótica.

## Próximo passo

Executar um teste independente em precisão estendida (por exemplo, `mpmath`) para a função de neutralidade e a localização das raízes, evitando que o diagnóstico dependa exclusivamente de três configurações em aritmética dupla. Comparar a precisão estendida com DOP853 nas duas raízes e verificar se a janela detectável e as inclinações persistem. Se a precisão estendida não confirmar o comportamento, manter a conclusão inconclusiva.

## Limitações

A análise cobre somente a dobra C1 com (gamma=0,03), os dez valores de (delta) da malha e os dois ramos. Não estabelece limite rigoroso para o erro de integração, convergência da série, raio de convergência, completude de raízes ou lei assintótica no limite (delta\to0).
