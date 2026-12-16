# Comparação das cinco fases cíclicas em profundidade 5 — Etapa 285

## Configuração auditada

- Escala: s=12.
- Intervalo temporal: [-1,1].
- Partição inicial: 16 macrocélulas.
- Amplitudes: [-12,12]^4.
- Profundidade máxima: 5.
- Aritmética intervalar: Arb, 70 dígitos.
- Estratégia: seleção adaptativa cíclica, escore maximin e cache da Etapa 283.

## Resultados

| Fase | Chamadas | Macrocélulas cobertas | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 0 | 784 | 16/16 | 144 | 0 | 0,00007104861328709016 |
| 1 | 766 | 16/16 | 141 | 0 | 0,0012663706934121693 |
| 2 | 808 | 16/16 | 148 | 0 | 0,0012663706934121693 |
| 3 | 808 | 16/16 | 148 | 0 | 0,00007104861328709016 |
| 4 | 808 | 16/16 | 148 | 0 | 0,00007104861328709016 |

Fonte: log do job `phase-depth5-audit` da [CI 49716282546](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49716282546). Os limites completos foram calculados com Arb; os valores acima são apresentações decimais dos intervalos.

## Leitura metodológica

- **Cobertura:** todas as fases cobriram 16/16 macrocélulas sem inconclusivas. A cobertura total observada na profundidade 5 não dependeu da fase inicial.
- **Custo:** fase 1 minimizou as chamadas (766), seguida pela fase 0 (784); fases 2, 3 e 4 usaram 808.
- **Folhas:** fases 2, 3 e 4 produziram 148 folhas certificadas, mas isso não constitui isoladamente um critério de superioridade.
- **Folga:** fases 1 e 2 atingiram o maior menor-limite inferior, aproximadamente 0,00126637. A fase 1 alcançou esse valor com 42 chamadas a menos que a fase 2.

Assim, fase 1 é a escolha operacional mais econômica nesta configuração e empata com fase 2 na folga mínima. Não há vencedor absoluto em todos os indicadores.

## Escopo do certificado

A conclusão vale somente para o domínio, a escala, a partição, a profundidade, a precisão e o objeto intervalar especificados. Cobertura completa das macrocélulas significa que o verificador produziu certificados locais para as folhas da partição implementada; não demonstra positividade temporal global de uma teoria não truncada, nem validade fora do domínio examinado.

## Reprodutibilidade

- Verificador: `verificadores/etapa285_fases_profundidade5.py`.
- Workflow: `.github/workflows/etapa285.yml`.
- CI: [49716282546](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49716282546), sucesso, quatro testes aprovados.
