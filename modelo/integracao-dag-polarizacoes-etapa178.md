# Etapa 178 — integração DAG de polarizações e produtos escalares

## Objetivo

Ampliar a validação da Etapa 177, reconstruindo no DAG independente os vetores de onda e as polarizações usados pela construção física da Etapa 154. A implementação canônica não é modificada.

## Método

A partir de x(u), y(z)=z ybar(u) e S0(u), são construídos p, q, s, r=p+q-s e q-s. As normas são obtidas pela raiz formal da parte par. As polarizações normalizadas são reconstruídas por divisão formal no par (f_e,f_o).

O teste compara os coeficientes das três componentes de cada vetor de onda e polarização dos lados esquerdo e direito com os objetos canônicos da Etapa 154. Em seguida compara, para todos os pares de ondas de cada lado, as contrações k_i·k_j, k_i·e_j e e_i·e_j.

## Escopo e limites

A comparação é algébrica e coeficiente a coeficiente até u^6, usando simplificação exata. A rotina canônica é importada com a opção de omitir os vértices matriciais, evitando repetir o gargalo já conhecido.

Esta etapa não testa frequências, duais angulares, (V_L,V_R), o produto físico F, nem desempenho. Um resultado aprovado não autoriza substituir o motor físico canônico.

## Auditoria da execução anterior

A execução 49608660357 terminou com conclusão `cancelled`, não com falha algébrica. Os logs mostram que a instalação do SymPy terminou e que diversas comparações de componentes de vetores e polarizações produziram PASS. Contudo, o limite de cinco minutos encerrou o processo durante as comparações de polarizações; não chegou à conclusão global do script. Portanto, não se declara equivalência completa aprovada nem reprovada.

## Correção operacional

O workflow foi atualizado para timeout de 20 minutos no commit `1f1bb0f3aa09167d7576c535764ed3bcb85f93f4`. A alteração não modifica o verificador nem a construção física; apenas permite que a validação exata termine. A execução disparada por essa atualização deve ser inspecionada antes de qualquer declaração de equivalência.

## Classificação

- **Demonstrado:** a execução anterior iniciou corretamente o verificador e concluiu com sucesso várias comparações exatas parciais, conforme os logs.
- **Em aberto:** igualdade completa de todos os vetores, polarizações e contrações escalares até u^6.
- **Não demonstrado nesta etapa:** equivalência de frequências, duais angulares, amplitudes V_L/V_R e produto físico F.
- **Sem alegação de originalidade:** trata-se de integração e verificação computacional interna do modelo.
