# Etapa 176 — operações formais adicionais no DAG

## Escopo

Continuação do protótipo independente da Etapa 175. A implementação mantém árvores imutáveis próprias para coeficientes e não modifica classes globais do motor original.

Foram acrescentadas operações lazy:
- divisão de expressões por meio de nós `div`;
- raiz quadrada por meio de nós `sqrt`;
- inverso de séries pela recorrência formal;
- divisão de séries via produto pelo inverso;
- raiz formal pela recorrência de coeficientes;
- derivada formal em (u), reduzindo a ordem em uma unidade.

A materialização em SymPy continua explícita e ocorre apenas em `materialize()`.

## Verificação

O workflow da Etapa 176 executa comparações exatas, coeficiente a coeficiente, com a implementação `Jet` da Etapa 151 para:
1. soma e convolução;
2. produto de partes par e ímpar;
3. regra do produto para o dual;
4. inverso e divisão;
5. raiz formal em ramo com termo constante não nulo;
6. derivada formal.

Os testes usam coeficientes racionais e em (\mathbb Q(\sqrt 3)), com truncamentos finitos.

## Limites e interpretação

Mesmo que todos os testes passem, isso demonstra apenas equivalência algébrica das operações implementadas nos casos cobertos. Não demonstra compatibilidade com toda a cinemática, com a construção dos vértices físicos ou com as estruturas matriciais. Não há benchmark nem evidência de aceleração.

A etapa seguinte deve testar a integração controlada do DAG com as expressões cinemáticas da Etapa 152, sem alterar o cálculo físico canônico. A condição é equivalência exata ou simbólica coeficiente a coeficiente em casos pequenos e bem delimitados.
