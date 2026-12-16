# Certificação integral em s=17 na profundidade 8 — Etapa 292

## Configuração

- Escala: s=17.
- Fase de bisseção: 3.
- Profundidade máxima: 8.
- Intervalo temporal: [-1,1].
- Macrocélulas iniciais: 16.
- Aritmética intervalar: Arb, 70 dígitos.
- Rotina de cobertura: `cover_phase`, reutilizada de `etapa283_fase_ciclica.py`.

## Resultado

| Chamadas | Cobertura | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|
| 3364 | 16/16 | 574 | 0 | 0,002665616288532563690574028470819384638355414924776822205030136236240611 |

Raio Arb aproximado: 4,36×10^-73. Fonte: [CI 49719251886](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49719251886), sucesso, quatro testes aprovados.

## Comparação controlada em s=17

| Profundidade | Chamadas | Cobertura | Certificadas | Inconclusivas |
|---:|---:|---:|---:|---:|
| 7 | 3172 | 13/16 | 510 | 32 |
| 8 | 3364 | 16/16 | 574 | 0 |

A profundidade 8 acrescentou 192 chamadas (cerca de 6,05%) e cobriu as três macrocélulas que permaneciam incompletas na profundidade 7.

## Escopo lógico

A cobertura integral refere-se apenas ao domínio particionado, às expressões intervalares, aos parâmetros e à rotina efetivamente executados. As folhas inconclusivas da etapa anterior não eram contraexemplos; foram resolvidas pela subdivisão adicional. O resultado não prova estabilidade do modelo físico completo, positividade global em tempo contínuo irrestrito ou monotonicidade com a escala.

## Próximo teste

Repetir a configuração em s=18, fase 3, profundidade 8, preservando os demais parâmetros para uma comparação controlada.
