# Rastreamento adaptativo em s=21 — Etapa 303 (fases 3 e 4)

## Questão

As fases 3 e 4 completam a cobertura das cinco fases cíclicas em escala s=21, com 16 macrocélulas e limite de profundidade 10?

## Procedimento

O verificador `etapa303_rastreamento_s21_fases34.py` instrumenta a recursão adaptativa para as fases 3 e 4. Registra nós e folhas por profundidade, coordenadas de divisão e chamadas ao certificador. Para cada macrocélula, confronta os campos `complete`, `certified`, `unresolved`, `minimum` e a contagem de chamadas com a rotina original `cover_phase`.

## Resultado

As execuções [49733991499](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49733991499) e [49734022269](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49734022269) foram aprovadas, com cinco testes cada e resultados idênticos.

| Métrica | Fase 3 | Fase 4 |
|---|---:|---:|
| Cobertura | 16/16 | 16/16 |
| Folhas certificadas | 1.895 | 1.893 |
| Inconclusivas | 0 | 0 |
| Chamadas | 11.290 | 11.278 |
| Profundidade máxima | 10 | 10 |

O total das duas fases é de 3.788 folhas certificadas e 22.568 chamadas. Os histogramas completos e os resultados por macrocélula estão no diário da Etapa 303.

## Fechamento das cinco fases

Somando os resultados da Etapa 302 (fases 0–2), as cinco fases em s=21 cobrem 80/80 macrocélulas, com 9.270 folhas certificadas, zero inconclusivas e 55.220 chamadas. Todas alcançam a profundidade efetiva 10.

Esse fechamento é restrito à configuração executada. Como a profundidade máxima efetiva coincide com o limite configurado, não se pode concluir que o limite seja suficiente em outras escalas, fases ou parâmetros.

## Interpretação permitida

A instrumentação coincide com a rotina-base nos campos comparados, inclusive `minimum`, por macrocélula. Os valores numéricos de `minimum` não foram impressos no log e, portanto, não são reproduzidos aqui.

As duas execuções são reproduções operacionais do mesmo cálculo, não confirmações independentes. A concordância com `cover_phase` não prova independentemente a correção matemática da rotina-base.

## Limitações

A certificação computacional finita não demonstra estabilidade física global, positividade da Hessiana completa, controle uniforme em tempo contínuo ou equivalência entre ADM completa e ação cúbica. A Etapa 178 continua pendente e a Etapa 179 bloqueada.

## Reprodutibilidade

- Verificador: `verificadores/etapa303_rastreamento_s21_fases34.py`
- Workflow: `.github/workflows/etapa303.yml`
- Execução 1: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49733991499
- Execução 2: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49734022269
- Etapa anterior (fases 0–2): `diario_de_pesquisa/2026-12-16-etapa-302.md`
