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


## Resultados da CI 49702178001

A execução concluiu com sucesso; cinco testes passaram. Foram testadas as 24 permutações simétricas possíveis da matriz 4x4, em precisão Arb de 70 dígitos.

| Escala | Células temporais | Gershgorin | LDL com permutações |
|---:|---:|---:|---:|
| 4 | 16 | 16/16 | 0/16 |
| 4 | 32 | 32/32 | 0/32 |
| 8 | 16 | 9/16 | 0/16 |
| 8 | 32 | 21/32 | 0/32 |
| 12 | 16 | 6/16 | 0/16 |
| 12 | 32 | 15/32 | 0/32 |
| 16 | 16 | 4/16 | 0/16 |
| 16 | 32 | 11/32 | 0/32 |

Nenhuma permutação certificou células adicionais. A busca exaustiva de ordenamentos, portanto, não resolveu a limitação observada na Etapa 271. O resultado sugere que a largura/dependência dos intervalos, e não apenas a ordem fixa dos pivôs, é um obstáculo relevante. Isso é diagnóstico, não prova de indefinição.

CI: https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49702178001
