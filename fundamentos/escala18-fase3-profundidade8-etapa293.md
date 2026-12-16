# Profundidade 8 em s=18 — Etapa 293

## Configuração
s=18; fase 3; profundidade máxima 8; t=[-1,1]; 16 macrocélulas; Arb 70 dígitos.

## Resultado reproduzido

| Chamadas | Cobertura | Certificadas | Inconclusivas | Menor limite inferior |
|---:|---:|---:|---:|---:|
| 4324 | 15/16 | 726 | 8 | 0,001994006211831242026648963345527925145716051288902339099112469557100755 |

Raio Arb aproximado: 2,56×10^-73. CI [49720155802](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49720155802), quatro testes aprovados.

## Comparação em profundidade 8

| Escala | Chamadas | Cobertura | Certificadas | Inconclusivas |
|---:|---:|---:|---:|---:|
| 17 | 3364 | 16/16 | 574 | 0 |
| 18 | 4324 | 15/16 | 726 | 8 |

## Conclusão delimitada

A profundidade 8 não basta para cobertura integral em s=18 nesta configuração, embora tenha bastado em s=17. Inconclusivas não são contraexemplos nem evidência de instabilidade. Não há inferência de limiar ou monotonicidade em escala.

Próximo teste: profundidade 9 em s=18, identificando as macrocélulas incompletas.
