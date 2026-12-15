# Etapa 163 — observabilidade do verificador integrado

## Estado de entrada

HEAD confirmado antes das alterações: `52a81c275fc7e84b47d57b525bdc25936cba7ecd`.

A execução `49580215152` ainda estava `in_progress`. O endpoint de jobs indicava que o único passo ativo era a execução integrada; o endpoint de logs do job retornou 404 enquanto a execução permanecia ativa. Isso não equivale a falha matemática nem a conclusão.

## Alterações

Instrumentei `verificadores/vertice_escalar_jatos_etapa159.py` com mensagens de progresso e `flush=True` nos limites dos blocos custosos:
- construção matricial;
- construção escalar;
- comparação de (V_L);
- comparação de (V_R);
- comparação de (F) e paridade;
- confronto numérico independente.

Atualizei o workflow para executar o script com `python -u`, evitando que o buffer de saída esconda mensagens de progresso durante a execução.

Commits:
- instrumentação do verificador: `f12c1cf3836273ed45e45ccaa152d96a16adcbed`;
- saída não bufferizada no workflow: `365bfd60f82c68cfed0d48701841ad52637fb093`.

## Interpretação

Esta etapa melhora a observabilidade, não altera as fórmulas nem os critérios matemáticos. Não é uma correção do custo algorítmico e não resolve, por si só, a diferenciação numérica aninhada identificada na Etapa 162.

A nova execução disparada pelo commit deverá permitir localizar o bloco que consome tempo. Até a conclusão e leitura dos logs, equivalência completa e comparação de (c_4,c_6,c_8) continuam **não certificadas pelo CI**.
