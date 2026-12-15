# Etapa 178 — integração DAG de polarizações e produtos escalares

## Objetivo

Ampliar a validação da Etapa 177, reconstruindo no DAG independente os vetores de onda e as polarizações usados pela construção física da Etapa 154. A implementação canônica não é modificada.

## Método

A partir de (x(u)), (y(z)=z\bar y(u)) e (S_0(u)), são construídos (p,q,s,r=p+q-s) e (q-s). As normas são obtidas pela raiz formal da parte par. As polarizações normalizadas são reconstruídas por divisão formal no par ((f_e,f_o)).

O teste compara os coeficientes das três componentes de cada vetor de onda e polarização dos lados esquerdo e direito com os objetos canônicos da Etapa 154. Em seguida compara, para todos os pares de ondas de cada lado, as contrações (k_i\cdot k_j), (k_i\cdot e_j) e (e_i\cdot e_j).

## Escopo e limites

A comparação é algébrica e coeficiente a coeficiente até (u^6), usando simplificação exata. A rotina canônica é importada com a opção de omitir os vértices matriciais, evitando repetir o gargalo já conhecido.

Esta etapa não testa frequências, duais angulares, (V_L,V_R), o produto físico (F), nem desempenho. Um resultado aprovado não autoriza substituir o motor físico canônico.


## Estado da execução

O verificador e o workflow foram publicados. A execução GitHub Actions `49608660357` foi iniciada no commit `25edbf344e4d38c055db6a06c223c6852b741549`; na última consulta permanecia `in_progress), ainda na instalação do SymPy. Os logs do job ainda não estavam disponíveis (resposta temporária `BlobNotFound`). Portanto, **nenhuma equivalência desta etapa é declarada aprovada neste momento**. A aprovação depende da conclusão do job e da inspeção de seus logs.
