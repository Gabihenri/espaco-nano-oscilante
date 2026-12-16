# Etapa 281 — reutilização de avaliações na bisseção adaptativa

## Objetivo
Eliminar recálculos de certificação dos dois filhos da divisão escolhida pela política adaptativa da Etapa 279, sem alterar a regra de seleção, a ordem de desempate ou o domínio.

## Método
Para cada nó inconclusivo abaixo da profundidade máxima:
1. Avaliar os dois filhos de cada uma das cinco coordenadas candidatas.
2. Calcular o escore de cada divisão pelo menor limite inferior de Gershgorin entre seus dois filhos.
3. Selecionar a divisão pela mesma regra da Etapa 279: maior pior limite, desempate pela ordem tempo, x, y, z, h.
4. Repassar à recursão os resultados já calculados dos dois filhos escolhidos, sem chamar novamente `certify_cell`.

As avaliações dos filhos não escolhidos continuam necessárias para comparar as cinco divisões. A otimização elimina apenas a duplicação dos dois filhos selecionados.

## Resultado homologado
CI: [49713891262](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49713891262), sucesso, quatro testes aprovados.

| Métrica | Etapa 279 (sem cache) | Etapa 281 (com cache) |
|---|---:|---:|
| Chamadas a `certify_cell` | 1.312 | 1.096 |
| Macrocélulas cobertas | 14/16 | 14/16 |
| Folhas certificadas | 112 | 112 |
| Folhas inconclusivas | 12 | 12 |
| Menor limite inferior | 0,0000710486132871 | 0,0000710486132871 |

Foram evitadas 216 chamadas, redução de 16,463415%, mantendo cobertura, contagem de folhas, folhas inconclusivas e menor limite inferior exatamente iguais na execução.

## Interpretação
A cache remove trabalho redundante sem mudar o certificado produzido pela política. Não resolve as duas macrocélulas incompletas: o gargalo remanescente é o custo de avaliar as cinco divisões candidatas, não a reavaliação dos filhos escolhidos.

## Limites
A redução de chamadas é uma métrica operacional do verificador; não equivale automaticamente à mesma redução percentual de tempo de CPU. O resultado continua limitado à Hessiana truncada da Etapa 254, à escala 12, tempo [-1,1], 16 macrocélulas, profundidade 4 e precisão Arb de 70 dígitos. Não demonstra positividade no domínio inteiro nem estabilidade dinâmica completa.
