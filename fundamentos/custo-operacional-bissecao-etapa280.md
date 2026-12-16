# Etapa 280 — custo operacional da bisseção

## Pergunta
A cobertura obtida pela heurística adaptativa da Etapa 279 compensa o custo de avaliar todas as cinco divisões candidatas, quando comparada às cinco ordens fixas?

## Protocolo pareado
- Mesmo domínio: tempo [-1,1] em 16 macrocélulas.
- Mesma caixa de amplitudes: [-12,12]^4.
- Mesma profundidade máxima: 4.
- Mesma precisão Arb: 70 dígitos.
- Cinco rotações fixas e uma estratégia adaptativa.
- Instrumentação direta do número de chamadas a `certify_cell` e tempo de parede com `perf_counter`.

## Critério de interpretação
Chamadas ao certificador são a medida primária de trabalho algorítmico; tempo de parede é secundário e depende do ambiente CI. Cobertura, folhas e menor limite são reportados junto do custo. Não declarar uma estratégia superior se houver trade-off entre cobertura, custo e folgas.

## Estado
Aguardando CI e inspeção dos logs.

## Limites
A comparação avalia apenas as políticas de subdivisão para certificar a Hessiana truncada da Etapa 254. Não é uma prova de positividade fora do domínio amostrado nem de estabilidade dinâmica completa.
