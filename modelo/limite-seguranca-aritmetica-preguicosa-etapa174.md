# Etapa 174 — limite de segurança da aritmética preguiçosa

## Estado verificado

HEAD de referência antes desta etapa: `f49a37ea8da01677745aec35de73ed8c3fac78f1`.

O workflow da Etapa 173 (`49603323317`) terminou com `failure`. A instalação do SymPy e o teste unitário corrigido de soma/convolução passaram. A construção física chegou à primeira parcela de (V_L), calculou (C_i) e iniciou os produtos de polarização.

## Falha observada

A exceção ocorreu durante a multiplicação de jatos dentro de `Dual.__mul__` e `PJet.__mul__`, após a substituição global de `Jet.__mul__`. O traceback atravessa a construção de expressões SymPy e termina em `ZeroDivisionError` no método interno `Add.primitive()`, durante consultas de propriedades simbólicas.

O fato observado é que as árvores não avaliadas introduzidas pelo benchmark não foram compatíveis com o fluxo algébrico completo executado pela classe Dual/PJet. Não está demonstrado que toda expressão `evaluate=False` seja problemática, nem que a causa seja exclusivamente uma falha do SymPy; o acoplamento concreto entre os tipos e as operações precisa ser isolado.

## Decisão de engenharia

1. Não usar monkey-patching global de `Jet` em cálculos físicos.
2. Não considerar os tempos parciais como benchmark de desempenho.
3. Não reutilizar quaisquer coeficientes ou expressões produzidos por essa execução.
4. Preservar a implementação canônica de referência, sem modificar os verificadores físicos validados.
5. Antes de nova otimização, desenhar um protótipo isolado que mantenha coeficientes como objetos próprios e só materialize expressões SymPy canônicas em fronteiras explícitas. O protótipo deverá testar soma, convolução, produto por escalares, interação com `Dual` e `PJet`, derivada e equivalência exata em ordens pequenas antes de ser conectado à física.

## Próximo protocolo de validação

- Testes unitários do novo tipo de coeficiente sem alterar classes globais.
- Testes de integração com `Dual` e `PJet`.
- Comparação exata, coeficiente a coeficiente, com a aritmética original em séries pequenas.
- Só então benchmark comparativo eager/lazy com mesma entrada e mesma ordem de truncamento.
- Só depois, confronto escalar/matricial independente e checagem de paridade.

## Classificação

- **Demonstrado por execução:** o teste unitário corrigido da convolução preguiçosa passa.
- **Observado:** o monkey-patching global falha na primeira parcela de (V_L) no fluxo Dual/PJet.
- **Não demonstrado:** ganho de desempenho, equivalência física global, paridade e novos coeficientes.
- **Em aberto:** implementação segura de coeficientes preguiçosos e sua utilidade computacional.

Esta etapa é um registro de diagnóstico e uma decisão de engenharia; não é um resultado físico novo.
