# Triagem limitada da ordem de bisseção — Etapa 276

## Motivação
A Etapa 275 mantém cinco ordens cíclicas, duas escalas e profundidade máxima 10. A execução publicada permaneceu sem conclusão observável e sem logs recuperáveis. A Etapa 276 cria uma triagem menor para comparar ordens sob o mesmo orçamento, sem substituir nem reinterpretar os resultados pendentes da Etapa 275.

## Protocolo
- Escala única: s=12.
- 16 macrocélulas temporais em [-1,1].
- Cinco rotações cíclicas da ordem (tempo, x, y, z, h).
- Profundidade máxima: 4.
- Mesmo backend Arb/python-flint e mesmo critério Gershgorin da Etapa 275.
- Limite teórico: até 31 nós por macrocélula; 496 nós por ordem, 2.480 nós nas cinco ordens.

## Métricas
Para cada ordem: macrocélulas integralmente cobertas, folhas certificadas, folhas inconclusivas e menor limite inferior entre folhas aceitas. A triagem não escolhe automaticamente uma ordem vencedora: custo, cobertura e qualidade do limite são dimensões distintas.

## Interpretação
Uma folha só conta como certificada quando todos os limites inferiores intervalares de Gershgorin são estritamente positivos. Folhas inconclusivas permanecem inconclusivas; não são evidência de instabilidade. O menor limite reportado é o menor limite inferior entre folhas aceitas, não o menor autovalor global exato.

## Escopo
O experimento avalia apenas a Hessiana truncada herdada da Etapa 254, no domínio e nas escalas declarados. Não demonstra estabilidade dinâmica completa, nem positividade fora da cobertura certificada. A triagem limitada não substitui a execução integral da Etapa 275.
