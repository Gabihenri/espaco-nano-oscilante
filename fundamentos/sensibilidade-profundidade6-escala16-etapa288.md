# Sensibilidade à profundidade 6 na escala s=16 — Etapa 288

## Configuração

- Escala: s=16.
- Intervalo temporal: [-1,1].
- Partição: 16 macrocélulas.
- Profundidade máxima: 6.
- Precisão: Arb, 70 dígitos.
- Algoritmo: seleção adaptativa cíclica das Etapas 283–287.

## Resultados

| Fase | Chamadas | Cobertura | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|---:|
| 0 | 2332 | 11/16 | 342 | 60 | 0,001581108080347989 |
| 1 | 2356 | 11/16 | 350 | 56 | 0,003432642997393533 |
| 2 | 2308 | 10/16 | 334 | 64 | 0,0003382307920006236 |
| 3 | 2254 | 11/16 | 329 | 60 | 0,003432642997393533 |
| 4 | 2380 | 11/16 | 350 | 60 | 0,001581108080347989 |

Fonte: log do job `depth6-scale16-audit` da [CI 49717770593](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49717770593).

## Efeito do aumento de profundidade

| Fase | Cobertura prof. 5 | Cobertura prof. 6 | Inconclusivas prof. 5 | Inconclusivas prof. 6 |
|---:|---:|---:|---:|---:|
| 0 | 9/16 | 11/16 | 120 | 60 |
| 1 | 8/16 | 11/16 | 132 | 56 |
| 2 | 9/16 | 10/16 | 128 | 64 |
| 3 | 9/16 | 11/16 | 124 | 60 |
| 4 | 9/16 | 11/16 | 132 | 60 |

Todas as fases melhoraram a cobertura e reduziram o número de folhas inconclusivas. Ainda assim, nenhuma cobriu 16/16 macrocélulas.

## Critérios operacionais

- Menor custo entre as fases com cobertura 11/16: fase 3 (2254 chamadas).
- Menor número de inconclusivas: fase 1 (56).
- Maior menor-limite inferior: empate entre fases 1 e 3 (aproximadamente 0,00343264).

A escolha depende do critério; não existe dominância total.

## Limitação e escopo

As folhas inconclusivas indicam ausência de certificado até profundidade 6, não instabilidade matemática ou física. A certificação permanece limitada ao objeto intervalar, domínio e truncagem implementados. Não estabelece positividade temporal global do modelo físico completo.

## Reprodutibilidade

- Verificador: `verificadores/etapa288_profundidade6_escala16.py`.
- Workflow: `.github/workflows/etapa288.yml`.
- CI: [49717770593](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49717770593), sucesso, quatro testes aprovados.
