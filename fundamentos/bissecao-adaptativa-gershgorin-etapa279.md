# Bisseção adaptativa guiada pela folga de Gershgorin — Etapa 279

## Pergunta
Uma regra adaptativa que testa as cinco coordenadas e escolhe a bisseção cujo pior limite inferior entre os filhos é maior melhora a cobertura sob orçamento de profundidade uniforme?

## Protocolo
- Escala s=12; domínio temporal [-1,1] em 16 macrocélulas.
- Caixa inicial de amplitudes independentes [-12,12]^4.
- Profundidade máxima 4.
- Arb/python-flint 0.9.0, precisão de 70 dígitos.
- Em cada nó inconclusivo, avaliar os dois filhos para cada uma das cinco coordenadas (tempo,x,y,z,h) e escolher a divisão que maximiza o menor limite inferior de Gershgorin entre os dez filhos avaliados.
- Empates resolvidos deterministicamente pela ordem tempo,x,y,z,h.

## Comparadores
As Etapas 276 e 277 avaliaram ordens fixas sob outras profundidades. A Etapa 279 deve ser interpretada como um experimento de política adaptativa, não como comparação de custo CPU direta. O número de avaliações internas por nó é maior que em uma ordem fixa.

## Resultado
Pendente da execução e inspeção dos logs da CI.

## Limites
Gershgorin é um critério suficiente, não necessário, para positividade. Folhas inconclusivas não demonstram instabilidade. A análise refere-se somente à Hessiana truncada da Etapa 254. O menor limite reportado é local às folhas certificadas e não o mínimo espectral global exato.
