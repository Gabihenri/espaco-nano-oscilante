# Comparação das cinco fases em s=20, profundidade 9 — Etapa 298

## Escopo

Comparação intervalar das fases cíclicas 0 a 4 para escala s=20, profundidade máxima 9, intervalo temporal [-1,1] e 16 macrocélulas iniciais. A rotina utilizada é `cover_phase`, importada de `verificadores/etapa283_fase_ciclica.py`, com aritmética Arb via `python-flint==0.9.0`.

## Resultados

| Fase | Chamadas | Raízes cobertas | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 0 | 7522 | 16/16 | 1267 | 0 | 0,00004126461941910122326343897627957810465634481311046928172746626574107760 |
| 1 | 7522 | 16/16 | 1267 | 0 | 0,002810000512626380543982897664207407706328604696869724341633433047397335 |
| 2 | 7798 | 16/16 | 1313 | 0 | 0,00004126461941910122326343897627957810465634481311046928172746626574107760 |
| 3 | 7954 | 16/16 | 1339 | 0 | 0,00004126461941910122326343897627957810465634481311046928172746626574107760 |
| 4 | 7918 | 16/16 | 1333 | 0 | 0,00004126461941910122326343897627957810465634481311046928172746626574107760 |

Todas as fases retornaram conjunto vazio de raízes pendentes. Os quatro testes da CI passaram.

## Leitura comparativa

- Cobertura: todas as fases atingiram 16/16 sem inconclusivas.
- Menor custo em chamadas: fases 0 e 1, com 7522 cada.
- Maior menor-limite: fase 1, aproximadamente 0,0028100005.
- As fases 0, 2, 3 e 4 compartilham o mesmo menor limite inferior, aproximadamente 0,0000412646.
- Nesta configuração, a fase 1 combina a maior folga mínima com o menor custo observado (empatada com a fase 0).

A fase 1 é uma candidata preferencial para a próxima profundidade em s=20, mas o resultado não estabelece dominância geral nem otimalidade fora desta configuração.

## Significado lógico

O certificado se refere exclusivamente às expressões intervalares, domínio, parâmetros, precisão e rotina computacional efetivamente executados. Cobertura integral significa que todas as 16 macrocélulas iniciais foram processadas e certificadas pelo procedimento, dentro da profundidade máxima.

O resultado não estabelece estabilidade física global, positividade do modelo não truncado, controle uniforme em tempo contínuo ou validade de derivações não auditadas independentemente. Os testes automatizados verificam configuração, contabilização das células, consistência das contagens e presença dos limites; não provam independentemente a correção matemática da rotina `cover_phase`.

## Reprodutibilidade

- Verificador: `verificadores/etapa298_fases_escala20_profundidade9.py`
- Workflow: `.github/workflows/etapa298.yml`
- CI: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49725960968
- HEAD auditado: `84266d088548212f4b9775bd400067a3ba9b80fa`
