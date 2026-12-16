# Rastreamento adaptativo da fase 2 em s=20 — Etapa 301

## Questão

A profundidade máxima efetiva 9 observada nas fases 0 e 1 também ocorre na fase 2, quando o limite configurado é 10?

## Método

O verificador `etapa301_rastreamento_fase2_s20.py` instrumenta a recursão adaptativa da fase 2 em s=20. Registra a distribuição de nós e folhas por profundidade, coordenadas de subdivisão, profundidade máxima e contagens por macrocélula. Os resultados instrumentados são comparados com a rotina original `cover_phase`.

## Resultado computacional

A CI [49729464196](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49729464196) foi aprovada, com cinco testes concluídos com sucesso.

Foram cobertas 16/16 macrocélulas, com 1313 folhas certificadas, zero folhas inconclusivas, 7798 chamadas ao certificador e profundidade máxima efetiva 9.

Nós por profundidade (0–9): `[16,26,48,96,176,312,504,600,584,248]`.

Folhas por profundidade (0–9): `[3,2,0,8,20,60,204,308,460,248]`.

Divisões por coordenada: `{0:391,1:435,3:471}`.

A tabela por macrocélula e os dados completos estão no diário da Etapa 301.

## Comparação restrita

As fases 0 e 1, auditadas na Etapa 300, também alcançaram profundidade máxima 9, mas tiveram 1267 folhas certificadas e 7522 chamadas cada. A fase 2, portanto, reproduz a profundidade máxima, mas não a mesma árvore nem os mesmos totais.

## Interpretação permitida

Nas três fases examinadas em s=20, a árvore adaptativa não alcançou o nível 10. Isso sugere uma regularidade empírica para este conjunto específico de cálculos, mas não estabelece que profundidade 10 seja dispensável em outras escalas, fases, partições ou parâmetros.

A comparação com `cover_phase` verifica equivalência observacional nos campos implementados; não é uma prova independente da correção da rotina-base nem uma demonstração de estabilidade física global.

## Reprodutibilidade

- Verificador: `verificadores/etapa301_rastreamento_fase2_s20.py`
- Workflow: `.github/workflows/etapa301.yml`
- CI: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49729464196
- Commit executado: `1a15efc465adb006326a9c3f75029e2d9d3cb1c5`
