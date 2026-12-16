# Busca de ordenamento para LDL intervalar — Etapa 272

## Motivação
A Etapa 271 mostrou que a fatoração LDL^T intervalar sem pivoteamento não certificou nenhuma célula da Hessiana truncada, apesar de Gershgorin certificar algumas. Uma possível causa é a ordem fixa das coordenadas na eliminação.

## Método
Para cada matriz intervalar 4x4, testar as 24 permutações simultâneas de linhas e colunas. Uma única ordem com todos os limites inferiores dos pivôs estritamente positivos é suficiente para certificar positividade definida da matriz representada. A busca não altera a matriz física nem os intervalos de entrada.

## Domínio de teste
Precisão Arb de 70 dígitos; tempo em [-1,1], subdividido em 16 e 32 células; escalas conjuntas de amplitude s=4,8,12,16, isto é, quatro amplitudes independentes em [-s,s].

## Estado
Aguardando execução e inspeção da CI 49702178001. Nenhum resultado numérico é considerado homologado antes da conclusão.

## Limites
A busca de 24 ordens é um critério suficiente, não necessário. Se nenhuma ordem certificar, o resultado é inconclusivo; não demonstra autovalor negativo. O objeto continua sendo a Hessiana truncada, não a estabilidade dinâmica completa.
