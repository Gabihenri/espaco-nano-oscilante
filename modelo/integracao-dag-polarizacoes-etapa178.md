# Etapa 178 — integração DAG de polarizações e produtos escalares

## Objetivo

Ampliar a validação da Etapa 177, reconstruindo no DAG independente os vetores de onda e as polarizações usados pela construção física da Etapa 154. A implementação canônica não é modificada.

## Método

A partir de x(u), y(z)=z ybar(u) e S0(u), são construídos p, q, s, r=p+q-s e q-s. As normas são obtidas pela raiz formal da parte par. As polarizações normalizadas são reconstruídas por divisão formal no par (f_e,f_o).

O teste compara os coeficientes das três componentes de cada vetor de onda e polarização dos lados esquerdo e direito com os objetos canônicos da Etapa 154. Em seguida compara, para todos os pares de ondas de cada lado, as contrações k_i·k_j, k_i·e_j e e_i·e_j.

## Escopo e limites

A comparação é algébrica e coeficiente a coeficiente até u^6, usando simplificação exata. A rotina canônica é importada com a opção de omitir os vértices matriciais, evitando repetir o gargalo já conhecido.

Esta etapa não testa frequências, duais angulares, (V_L,V_R), o produto físico F, nem desempenho. Um resultado aprovado não autoriza substituir o motor físico canônico.

## Auditoria das execuções

A execução 49608660357 terminou com conclusão `cancelled`, não com falha algébrica. Os logs mostram que a instalação do SymPy terminou e que diversas comparações de componentes de vetores e polarizações produziram PASS. O limite de cinco minutos encerrou o processo durante as comparações; não chegou à conclusão global do script.

O workflow foi atualizado para timeout de 20 minutos no commit `1f1bb0f3aa09167d7576c535764ed3bcb85f93f4`. A execução 49611343734 também terminou como `cancelled`, após aproximadamente vinte minutos. O ambiente e as dependências foram preparados corretamente. O script emitiu PASS para os seis componentes dos vetores de onda dos dois lados e para as três componentes da polarização e_left_1; em seguida emitiu PASS para a componente par de e_left_2/componente-0. Não apareceu divergência algébrica antes do cancelamento, mas o processo não alcançou as demais polarizações nem as contrações de Gram e não imprimiu a mensagem final de aprovação.

A leitura do verificador identifica como ponto de custo o caminho `compare_pjet → compare_jet → sp.simplify(sp.sqrtdenest(x-y))`, aplicado a coeficientes já materializados a partir da árvore simbólica. O log isolado não prova que esse seja o único gargalo, mas a interrupção ocorreu nessa comparação, após os PASS indicados. Aumentar novamente o timeout sem alterar o método não é uma correção justificada.

## Próxima ação técnica

Antes de declarar equivalência, instrumentar/profiling por coeficiente e estudar uma estratégia de comparação exata que preserve a semântica algébrica, reduza a materialização repetida e evite simplificação simbólica genérica desnecessária. A otimização deve ser validada contra casos exatos conhecidos e não pode substituir igualdade por tolerância numérica. Não alterar o modelo físico canônico. Só depois executar novamente o conjunto integral.

## Classificação

- **Demonstrado:** preparação do ambiente; PASS parcial para os componentes listados nos logs das execuções 49608660357 e 49611343734.
- **Em aberto:** igualdade completa de todos os vetores, polarizações e contrações escalares até u^6.
- **Não demonstrado nesta etapa:** equivalência de frequências, duais angulares, amplitudes V_L/V_R e produto físico F.
- **Sem alegação de originalidade:** trata-se de integração e verificação computacional interna do modelo.
