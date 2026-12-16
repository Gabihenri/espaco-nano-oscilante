# Comparação das cinco fases em s=19, profundidade 9 — Etapa 297

## Escopo

Comparação intervalar das fases cíclicas 0 a 4 para escala s=19, profundidade máxima 9, intervalo temporal [-1,1] e 16 macrocélulas iniciais. A rotina utilizada é `cover_phase`, importada do módulo `verificadores/etapa283_fase_ciclica.py`, com aritmética Arb via `python-flint==0.9.0`.

## Resultados

| Fase | Chamadas | Raízes cobertas | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 0 | 5614 | 16/16 | 949 | 0 | 0,001043043112833946322632133085156127909313708448151037036963014583968929 |
| 1 | 5614 | 16/16 | 949 | 0 | 0,001188348150052625840427678351364011711333605411416995552135305179900099 |
| 2 | 5806 | 16/16 | 981 | 0 | 0,004356297247269727245673997645151570299335290821266805753454267234580840 |
| 3 | 5758 | 16/16 | 973 | 0 | 0,001035316216525224479762865537356217344884859437141204994984584770120658 |
| 4 | 5758 | 16/16 | 973 | 0 | 0,001035316216525224479762865537356217344884859437141204994984584770120658 |

Todas as fases retornaram conjunto vazio de raízes pendentes. Os quatro testes da CI passaram.

## Leitura comparativa

- Cobertura: todas as fases atingiram 16/16 sem inconclusivas.
- Menor custo em chamadas: fases 0 e 1, com 5614 cada.
- Maior menor-limite: fase 2, aproximadamente 0,0043562972, com 5806 chamadas.
- Fases 3 e 4: métricas agregadas idênticas, 5758 chamadas e 973 folhas.

A fase 2 oferece maior folga intervalar mínima entre os resultados observados, não sendo a mais econômica. Não há dominância total de uma fase nos dois critérios.

## Significado lógico

O certificado se refere exclusivamente às expressões intervalares, domínio, parâmetros, precisão e rotina computacional efetivamente executados. Cobertura integral significa que todas as 16 macrocélulas iniciais foram processadas e certificadas pelo procedimento, dentro da profundidade máxima.

O resultado não estabelece estabilidade física global, positividade do modelo não truncado, controle uniforme em tempo contínuo ou validade de derivações não auditadas independentemente. Os testes automatizados verificam configuração, contabilização das células, consistência das contagens e presença dos limites; não provam independentemente a correção matemática da rotina `cover_phase`.

## Reprodutibilidade

- Verificador: `verificadores/etapa297_fases_escala19_profundidade9.py`
- Workflow: `.github/workflows/etapa297.yml`
- CI: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49724144572
- HEAD auditado: `fe6ec2418ad764378e5070133e708ac4b5382096`
