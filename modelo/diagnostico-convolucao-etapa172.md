# Etapa 172 — diagnóstico mínimo da convolução preguiçosa

## Motivação

O workflow da Etapa 171 falhou antes de iniciar o benchmark dos vértices. A exceção ocorreu no teste unitário que deveria conferir a convolução de duas séries curtas. O log disponível não exibiu os coeficientes efetivamente produzidos.

## Procedimento

Esta etapa isola a classe `Jet` original e reproduz soma e produto sem carregar a construção física completa. O script imprime classe, ordem, comprimento, coeficientes brutos, coeficientes expandidos e diferenças exatas em relação aos valores esperados.

## Critério

A etapa só passa se:
- a convolução truncada produzir exatamente (4, 13, 28);
- a soma produzir exatamente (5, 7, 9);
- os comprimentos dos jatos forem preservados.

## Limites epistemológicos

Este teste é exclusivamente algébrico e unitário. Não mede desempenho, não valida os vértices físicos e não demonstra equivalência escalar/matricial. O benchmark da Etapa 171 permanece inconclusivo até a causa da falha ser esclarecida.
