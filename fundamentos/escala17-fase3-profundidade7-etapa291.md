# Escala s=17, fase 3, profundidade 7 — Etapa 291

## Resultado

Configuração: escala s=17, fase 3, profundidade 7, tempo [-1,1], 16 macrocélulas, Arb 70 dígitos.

| Chamadas | Cobertura | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|
| 3172 | 13/16 | 510 | 32 | 0,002665616288532563690574028470819384638355414924776822205030136236240611 |

Fonte: [CI 49719006620](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49719006620), sucesso, quatro testes aprovados. Raio Arb aproximado: 4,36×10^-73.

## Comparação local em escala

| Escala | Cobertura na fase 3, profundidade 7 | Inconclusivas |
|---:|---:|---:|
| 16 | 16/16 | 0 |
| 17 | 13/16 | 32 |
| 18 | 9/16 | 100 |

A cobertura diminui nos três pontos testados conforme a escala aumenta. Trata-se de evidência numérica intervalar localizada, não de prova de monotonicidade nem de determinação de um limiar matemático.

## Interpretação e escopo

As 32 folhas inconclusivas em s=17 não provam instabilidade ou negatividade; apenas não foram certificadas até profundidade 7. O resultado vale para o domínio e o modelo intervalar efetivamente processados. Próximo experimento: profundidade 8 em s=17, mantendo fase 3.
