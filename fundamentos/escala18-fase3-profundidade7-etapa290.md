# Escala s=18 na fase 3 e profundidade 7 — Etapa 290

## Resultado intervalar

Configuração: s=18, fase 3, profundidade máxima 7, intervalo temporal [-1,1], 16 macrocélulas e Arb com 70 dígitos.

| Chamadas | Cobertura | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|
| 3724 | 9/16 | 534 | 100 | 0,001994006211831242026648963345527925145716051288902339099112469557100755 |

A execução [49718660937](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49718660937) foi concluída com sucesso e quatro testes aprovados.

## Comparação de escala

Em s=16, fase 3, profundidade 7, a Etapa 289 obteve 16/16 macrocélulas, 449 folhas certificadas e zero inconclusivas. Em s=18, a cobertura caiu para 9/16 e restaram 100 folhas inconclusivas.

## Interpretação

O procedimento intervalar não certificou integralmente o domínio em s=18 na profundidade 7. Isso não constitui contraexemplo à positividade nem demonstra instabilidade. O resultado aponta somente uma limitação de certificação para esta configuração.

O par de resultados em s=16 e s=18 não determina um limiar contínuo. A escala s=17 é um ponto de investigação intermediário, mantendo os mesmos parâmetros, para avaliar a variação da cobertura.

## Escopo

Não extrapolar os resultados para escalas não testadas, para o contínuo de escalas ou para positividade temporal global do modelo físico completo.
