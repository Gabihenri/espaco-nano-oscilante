# Bisseção adaptativa guiada pela folga de Gershgorin — Etapa 279

## Pergunta
Uma regra adaptativa que testa as cinco coordenadas e escolhe a bisseção cujo pior limite inferior entre os filhos melhora a cobertura sob orçamento de profundidade uniforme?

## Protocolo
- Escala s=12; domínio temporal [-1,1] em 16 macrocélulas.
- Caixa inicial de amplitudes independentes [-12,12]^4.
- Profundidade máxima 4.
- Arb/python-flint 0.9.0, precisão de 70 dígitos.
- Em cada nó inconclusivo, avaliar os dois filhos para cada uma das cinco coordenadas (tempo,x,y,z,h) e escolher a divisão que maximiza o menor limite inferior de Gershgorin entre os dez filhos avaliados.
- Empates resolvidos deterministicamente pela ordem tempo,x,y,z,h.

## Resultado homologado
CI: [execução 49711065060](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49711065060), conclusão success, commit `68d699b10b48c66b77cda31d56b3445cb56c4a58`.

Os cinco testes passaram. Resultado da auditoria:
- Macrocélulas integralmente cobertas: 14/16.
- Folhas certificadas: 112.
- Folhas inconclusivas: 12.
- Menor limite inferior reportado entre as folhas certificadas: aproximadamente 7.104861328709016×10^-5.

A regra adaptativa certificou positividade de Gershgorin nas folhas aceitas, mas não fechou a cobertura completa do domínio inicial: duas macrocélulas permaneceram incompletas. O valor mínimo é um limite local das folhas certificadas, não o mínimo espectral global exato.

## Comparadores e interpretação
As Etapas 276–278 avaliaram ordens fixas sob profundidades distintas. O resultado 14/16 é encorajador, mas não autoriza concluir superioridade computacional: cada nó adaptativo avalia cinco divisões candidatas (dez filhos), portanto seu custo por nó é maior. Cobertura e número de folhas não substituem medições de chamadas ao certificador e tempo de CPU.

## Limites
Gershgorin é um critério suficiente, não necessário, para positividade. Folhas inconclusivas não demonstram instabilidade. A análise refere-se somente à Hessiana truncada da Etapa 254; não prova estabilidade dinâmica completa, nem positividade fora do domínio temporal e das amplitudes especificados.
