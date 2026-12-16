# Certificação integral em s=16 na profundidade 7 — Etapa 289

## Configuração certificada

- Escala: s=16.
- Intervalo temporal: [-1,1].
- Partição inicial: 16 macrocélulas.
- Profundidade máxima: 7.
- Precisão Arb: 70 dígitos.
- Fases examinadas: 1 e 3.
- Algoritmo: subdivisão adaptativa maximin, com regra de desempate e cache das Etapas 283–288.

## Resultados

| Fase | Chamadas | Cobertura | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 1 | 2692 | 16/16 | 462 | 0 | 0,003432642997393532860714273503048820370511540149107143772206187838243569 |
| 3 | 2614 | 16/16 | 449 | 0 | 0,003432642997393532860714273503048820370511540149107143772206187838243569 |

Fonte: log do job `depth7-scale16-focused-audit` da [CI 49718392615](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49718392615). Arb reportou raio de arredondamento aproximado de 4,06×10^-73.

## Comparação com profundidade 6

Na Etapa 288, as fases 1 e 3 cobriram 11/16 macrocélulas, com 56 e 60 inconclusivas, respectivamente. Na profundidade 7, ambas atingiram 16/16, com zero inconclusivas.

## Critério operacional

A fase 3 reduziu chamadas em 78 (2,90%) em relação à fase 1 e manteve exatamente o mesmo menor limite inferior registrado. Para esta configuração, fase 3 é a opção mais econômica entre as duas examinadas, sem perda observada na folga mínima.

## Escopo lógico

O certificado é válido para o domínio, escala, partição, profundidade, truncagem e expressão intervalar processados pelo verificador. A eliminação de inconclusivas significa que cada macrocélula inicial foi inteiramente coberta por folhas certificadas dentro do procedimento. Não se deve extrapolar para outras escalas ou para positividade temporal global do modelo físico completo.

## Reprodutibilidade

- Verificador: `verificadores/etapa289_profundidade7_escala16.py`.
- Workflow: `.github/workflows/etapa289.yml`.
- CI: [49718392615](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49718392615), sucesso, quatro testes aprovados.
