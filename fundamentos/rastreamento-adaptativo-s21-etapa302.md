# Rastreamento adaptativo em s=21 — Etapa 302

## Questão

A estrutura da árvore adaptativa observada em s=20 persiste em s=21? As fases 0, 1 e 2 cobrem as 16 macrocélulas quando o limite de profundidade é 10?

## Procedimento

O verificador `etapa302_rastreamento_s21.py` instrumenta a recursão adaptativa para as fases 0, 1 e 2, registra nós, folhas, coordenadas de divisão e chamadas ao certificador. Em cada macrocélula, compara a saída instrumentada com a rotina original `cover_phase`, inclusive o campo `minimum` e a contagem de chamadas.

## Resultado

As duas execuções da CI — [49730206336](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49730206336) e [49730217042](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49730217042) — foram aprovadas, com cinco testes cada.

| Métrica | Fase 0 | Fase 1 | Fase 2 |
|---|---:|---:|---:|
| Cobertura | 16/16 | 16/16 | 16/16 |
| Folhas certificadas | 1.850 | 1.794 | 1.838 |
| Inconclusivas | 0 | 0 | 0 |
| Chamadas | 11.020 | 10.684 | 10.948 |
| Profundidade máxima | 10 | 10 | 10 |

As três fases totalizam 5.482 folhas certificadas e 32.652 chamadas ao certificador. Os histogramas completos e a distribuição por macrocélula estão no diário da Etapa 302.

## Comparação com s=20

Nas etapas 300–301, as fases examinadas em s=20 alcançaram profundidade máxima 9. Em s=21, todas as três fases aqui testadas alcançaram profundidade 10, que é o limite configurado. Portanto, a observação anterior de profundidade efetiva 9 não se estende automaticamente à escala seguinte.

## Interpretação permitida

Para esta configuração finita, a certificação intervalar cobriu as 48 macrocélulas das três fases, sem inconclusivas, e a instrumentação coincidiu com a rotina-base nos campos verificados.

O resultado não prova que profundidade 10 seja suficiente para outras escalas, fases ou parâmetros. Como o nível máximo foi atingido, permanece importante verificar se um limite maior altera a cobertura, a árvore ou os mínimos certificados.

As duas execuções produziram resultados idênticos e devem ser tratadas como reprodução do mesmo cálculo, não como experimentos independentes.

## Limitações

A comparação com a rotina-base não é uma prova independente da correção dela. CI aprovada não demonstra estabilidade física global, positividade da Hessiana completa, controle uniforme em tempo contínuo ou equivalência entre ADM completa e ação cúbica. Os valores numéricos de `minimum` não foram impressos no log, embora a igualdade desse campo tenha sido testada internamente.

## Reprodutibilidade

- Verificador: `verificadores/etapa302_rastreamento_s21.py`
- Workflow: `.github/workflows/etapa302.yml`
- Execução 1: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49730206336
- Execução 2: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49730217042
