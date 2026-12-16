# Sensibilidade à profundidade 11 da árvore adaptativa em s=21 — Etapa 304

## Pergunta

Ao elevar o limite máximo configurado da árvore adaptativa de 10 para 11, nas cinco fases em escala (s=21), surgem novos níveis, diminuem folhas inconclusivas ou mudam os resultados certificados?

## Protocolo

O verificador `etapa304_profundidade11_cinco_fases_s21.py` executa as fases 0–4, com 16 macrocélulas por fase e limite `DEPTH=11`. Registra nós e folhas por profundidade, coordenadas de divisão e chamadas ao certificador. Compara, por macrocélula, `complete`, `certified`, `unresolved`, `minimum` e chamadas com a rotina original `cover_phase`.

## Resultado

A execução [49736650297](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49736650297) foi aprovada; os cinco testes passaram.

| Métrica | Fases 0–4 |
|---|---:|
| Macrocélulas cobertas | 80/80 |
| Folhas certificadas | 9.270 |
| Folhas inconclusivas | 0 |
| Chamadas ao certificador | 55.220 |
| Profundidade efetiva máxima | 10 |
| Limite configurado | 11 |

Nenhuma fase alcançou o nível 11. Todas as folhas foram certificadas até, no máximo, o nível 10. Os resultados agregados reproduzem os obtidos nas Etapas 302–303 com limite configurado 10.

## Interpretação

Para a instância testada ((s=21), cinco fases, 16 macrocélulas por fase), o aumento do limite para 11 não alterou a árvore: a recursão já terminava por certificação no nível 10. Portanto, não há evidência de truncamento pelo limite 10 nessa instância específica.

Não se deve generalizar essa observação para outras escalas, fases, parâmetros ou versões do algoritmo. A comparação com `cover_phase` é uma verificação de consistência da instrumentação, não uma prova independente da correção matemática da rotina-base. Os valores numéricos de `minimum` não foram impressos no log, embora a igualdade desse campo tenha sido testada.

A CI não demonstra estabilidade física global, positividade da Hessiana completa, controle uniforme em tempo contínuo ou equivalência ADM completa–ação cúbica.

## Reprodutibilidade

- Verificador: `verificadores/etapa304_profundidade11_cinco_fases_s21.py`
- Workflow: `.github/workflows/etapa304.yml`
- Execução: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49736650297
- Commit executado: `a7d2ad6c8bd5c140ff0904d2ebc9306a92b5d12a`
- Resultados anteriores de referência: diários das Etapas 302 e 303.

## Pendências preservadas

Etapa 178 pendente; Etapa 179 bloqueada; equivalência entre ADM completa e ação cúbica em aberto.
