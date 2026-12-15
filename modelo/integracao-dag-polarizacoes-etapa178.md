# Etapa 178 — integração DAG de polarizações e produtos escalares

## Objetivo

Ampliar a validação da Etapa 177, reconstruindo no DAG independente os vetores de onda e as polarizações usados pela construção física da Etapa 154. A implementação canônica não é modificada.

## Método

A partir de x(u), y(z)=z ybar(u) e S0(u), são construídos p, q, s, r=p+q-s e q-s. As normas são obtidas pela raiz formal da parte par. As polarizações normalizadas são reconstruídas por divisão formal no par (f_e,f_o).

O teste compara os coeficientes das três componentes de cada vetor de onda e polarização dos lados esquerdo e direito com os objetos canônicos da Etapa 154. Em seguida compara, para todos os pares de ondas de cada lado, as contrações k_i·k_j, k_i·e_j e e_i·e_j.

## Escopo e limites

A comparação é algébrica e coeficiente a coeficiente até u^6, usando simplificação exata. A rotina canônica é importada com a opção de omitir os vértices matriciais, evitando repetir o gargalo já conhecido.

Esta etapa não testa frequências, duais angulares, (V_L,V_R), o produto físico F, nem desempenho. Um resultado aprovado não autoriza substituir o motor físico canônico.

## Auditoria das execuções anteriores

A execução 49608660357 terminou com conclusão `cancelled`, não com falha algébrica. O limite de cinco minutos encerrou o processo durante as comparações.

O workflow foi atualizado para timeout de 20 minutos no commit `1f1bb0f3aa09167d7576c535764ed3bcb85f93f4`. A execução 49611343734 também terminou como `cancelled`, após aproximadamente vinte minutos. O script emitiu PASS para os seis componentes dos vetores de onda dos dois lados, para as três componentes da polarização e_left_1 e para a componente par de e_left_2/componente-0. Não apareceu divergência algébrica antes do cancelamento, mas o processo não alcançou as demais polarizações nem as contrações de Gram e não imprimiu a mensagem final de aprovação.

A inspeção do código identificou materialização repetida de subárvores como otimização conservadora possível. O comparador original continua usando simplificação exata; não será substituída por tolerância numérica.

## Otimização experimental publicada

No commit `1c71fba718d04868834533d26b461a4af9693a3c`, o verificador isolado passou a memoizar por identidade os resultados de `Expr.materialize()` e `LazyJet.materialize()`. Como os nós são imutáveis durante a execução, reutilizar o resultado materializado é semanticamente seguro. O cache existe apenas no processo do verificador: nenhuma classe canônica ou arquivo do modelo físico é alterado.

A execução disparada por esse commit é a `49615904190`, atualmente enfileirada no momento do registro. Seu resultado precisa ser inspecionado antes de aceitar a otimização ou declarar equivalência.

## Próxima ação técnica

Inspecionar a execução 49615904190. Se concluir, auditar logs completos e mensagens finais; se ainda cancelar, obter profiling mais granular antes de qualquer nova alteração. A otimização deve preservar comparação exata e ser validada contra casos conhecidos. Não alterar o modelo físico canônico.

## Classificação

- **Demonstrado:** preparação correta do ambiente; PASS parciais para os componentes explicitamente listados nos logs das execuções 49608660357 e 49611343734.
- **Em teste:** memoização por identidade no verificador isolado.
- **Em aberto:** igualdade completa de todos os vetores, polarizações e contrações escalares até u^6.
- **Não demonstrado nesta etapa:** equivalência de frequências, duais angulares, amplitudes V_L/V_R e produto físico F.
- **Sem alegação de originalidade:** trata-se de integração e verificação computacional interna do modelo.
