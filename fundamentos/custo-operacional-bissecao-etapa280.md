# Etapa 280 — custo operacional da bisseção

## Pergunta
A cobertura obtida pela heurística adaptativa da Etapa 279 compensa o custo de avaliar as cinco divisões candidatas, quando comparada às cinco ordens fixas?

## Protocolo pareado
- Mesmo domínio: tempo [-1,1] em 16 macrocélulas.
- Mesma caixa de amplitudes: [-12,12]^4.
- Mesma profundidade máxima: 4.
- Mesma precisão Arb: 70 dígitos.
- Cinco rotações fixas e uma estratégia adaptativa.
- Instrumentação direta do número de chamadas a `certify_cell` e tempo de parede com `perf_counter`.
- A instrumentação compartilha explicitamente as instâncias dos módulos para contar também as avaliações das divisões candidatas feitas pela política adaptativa.

## Resultado homologado
CI: [49712843227](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49712843227), sucesso, três testes aprovados. Commit avaliado: `ef2e2faabdfbb73608d7a2bcb74213f08611de6b`.

| Estratégia | Chamadas ao certificador | Tempo (s) | Cobertura | Folhas certificadas | Inconclusivas | Menor limite inferior |
|---|---:|---:|---:|---:|---:|---:|
| Fixa 01234 | 250 | 3,407394 | 10/16 | 37 | 96 | 0,0041464603 |
| Fixa 12340 | 272 | 3,700315 | 8/16 | 24 | 120 | 0,0044017270 |
| Fixa 23401 | 292 | 3,962136 | 8/16 | 26 | 128 | 0,0330937975 |
| Fixa 34012 | 272 | 3,705876 | 10/16 | 48 | 96 | 0,0247036192 |
| Fixa 40123 | 264 | 3,554425 | 8/16 | 20 | 120 | 0,0041464601 |
| Adaptativa | 1.312 | 17,766328 | 14/16 | 112 | 12 | 0,0000710486 |

## Interpretação
- A política adaptativa alcançou a maior cobertura: 14/16 macrocélulas, contra no máximo 10/16 nas ordens fixas.
- O ganho de cobertura veio com custo algorítmico maior: 1.312 chamadas, cerca de 4,5 a 5,2 vezes o intervalo observado nas estratégias fixas (250–292 chamadas).
- O tempo medido no runner também foi maior para a adaptativa (17,77 s contra 3,41–3,96 s), mas é uma métrica secundária e dependente do ambiente.
- A adaptativa deixa 12 folhas inconclusivas; portanto, não cobre integralmente o domínio.
- A ordem fixa 34012 oferece 10/16 de cobertura, 48 folhas certificadas e menor limite inferior 0,02470. A fixa 01234 também cobre 10/16, com menos chamadas (250) e menor limite 0,00415. Há trade-off entre custo, número de folhas e folga certificada.
- O menor limite da adaptativa é positivo, mas muito menor que os mínimos reportados pelas ordens fixas. Isso não invalida a cobertura parcial nem transforma folhas inconclusivas em evidência de instabilidade.

## Critério de interpretação
Chamadas ao certificador são a medida primária de trabalho algorítmico; tempo de parede é secundário e depende do ambiente CI. Cobertura, folhas e menor limite são reportados junto do custo. Não declarar uma estratégia superior se houver trade-off entre cobertura, custo e folgas.

## Limites
A comparação avalia apenas as políticas de subdivisão para certificar a Hessiana truncada da Etapa 254, no domínio e parâmetros acima. Não é uma prova de positividade fora do domínio coberto nem de estabilidade dinâmica completa.
