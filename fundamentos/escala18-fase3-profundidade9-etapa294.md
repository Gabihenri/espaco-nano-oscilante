# Certificação integral em s=18, fase 3, profundidade 9 — Etapa 294

## Configuração

- Escala: s=18.
- Fase cíclica: 3.
- Profundidade máxima: 9.
- Intervalo temporal: t=[-1,1].
- Macrocélulas iniciais: 16.
- Aritmética: Arb, 70 dígitos.
- Rotina de cobertura: `cover_phase`, da Etapa 283.

## Resultado da execução

| Chamadas | Cobertura | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|
| 4372 | 16/16 | 742 | 0 | 0,001994006211831242026648963345527925145716051288902339112469557100755 |

O raio intervalar reportado é aproximadamente 2,56×10^-73. A lista de raízes pendentes é vazia. CI [49721216080](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49721216080), quatro testes aprovados.

## Comparação com a profundidade 8

| Profundidade | Chamadas | Cobertura | Certificadas | Inconclusivas |
|---:|---:|---:|---:|---:|
| 8 | 4324 | 15/16 | 726 | 8 |
| 9 | 4372 | 16/16 | 742 | 0 |

A profundidade 9 acrescentou 48 chamadas (cerca de 1,11%) e fechou a cobertura nesta configuração.

## Conclusão delimitada

Há certificação integral das 16 macrocélulas para o domínio e o modelo codificados nesta execução. O resultado não prova estabilidade física global, não se estende automaticamente ao modelo completo e não estabelece monotonicidade ou limiar em escala. A aprovação dos testes também não substitui uma auditoria independente das expressões e da partição herdadas.

Próximo teste recomendado: comparação das fases cíclicas em s=18, profundidade 9.
