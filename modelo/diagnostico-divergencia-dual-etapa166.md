# Etapa 166 — diagnóstico e correção da divergência do avaliador dual

## Objetivo

Investigar a divergência entre o avaliador angular por duais numéricos introduzido na Etapa 165 e a referência matricial aninhada da Etapa 156.

## Resultado decisivo

A divergência não era causada pela regra de propagação dual. A implementação escalar do vértice usava, em dois termos, produtos entre dois vetores de momento onde a identidade exige um produto momento–polarização.

A expressão correta para cada parcela do vértice é

\[
V_i=4iC_i\left[
2(k_i\cdot e_i)(e_j\cdot e_k)
+t\left((e_i\cdot e_j)(k_i\cdot e_k)
+(e_i\cdot e_k)(k_i\cdot e_j)\right)
\right],
\]
com
\[
C_i=\omega_j\omega_k-k_j\cdot k_k.
\]

O erro de implementação era usar \((k_i\cdot k_k)\) e \((k_i\cdot k_j)\) no lugar de \((k_i\cdot e_k)\) e \((k_i\cdot e_j)\). O verificador simbólico genérico da Etapa 158 já usava as polarizações corretamente; a implementação física das Etapas 156/159 e a notação do relatório da Etapa 158 não estavam alinhadas com ele.

## Evidência antes da correção

No diagnóstico inicial, em \(z=0.1\), a diferença entre o produto dual e a referência matricial era aproximadamente
\[
3.37958273746528.
\]
A decomposição confirmou que os próprios vértices escalares não reproduziam os matriciais:
- erro em \(V_L\): aproximadamente \(0.5588182\);
- erro em \(V_R\): aproximadamente \(1.0212257\);
- erro na derivada angular de \(V_L\): aproximadamente \(3.2162002\).

Isso localizou o defeito na contração escalar, não no mecanismo dual.

## Correção aplicada

Foram corrigidos:
- `verificadores/comparacao_numerica_assinada_etapa156.py`;
- `verificadores/vertice_escalar_jatos_etapa159.py`;
- `verificadores/diagnostico_tempos_etapa166.py`;
- a notação da identidade em `modelo/reducao-escalar-vertice-etapa158.md`.

A correção substitui as contrações momento–momento indevidas por momento–polarização nos dois termos indicados.

## Validação numérica isolada

O workflow de diagnóstico `49583211716` terminou com sucesso. Em precisão de 75 dígitos, observou-se:

| Grandeza | z = 0.1 | z = 0.3 |
|---|---:|---:|
| Erro \(V_L\) escalar/matricial | \(1.73\times10^{-76}\) | \(4.84\times10^{-76}\) |
| Erro \(V_R\) escalar/matricial | \(1.64\times10^{-76}\) | \(1.90\times10^{-76}\) |
| Erro derivada angular escalar/matricial | 0 | 0 |
| Erro produto dual/escalar | \(7.31\times10^{-77}\) | \(6.91\times10^{-77}\) |
| Erro produto escalar/matricial | \(2.05\times10^{-77}\) | \(1.38\times10^{-76}\) |
| Erro produto dual/matricial | \(5.26\times10^{-77}\) | \(6.91\times10^{-77}\) |

Os erros são compatíveis com arredondamento em precisão finita. A rotina dual e a derivada angular escalar por `mp.diff` também concordaram nesses dois pontos.

## Estado da validação integrada

A execução integrada `49583202211`, acionada após a correção do verificador Etapa 159, ainda estava em andamento no momento da redação. Portanto, ainda não há conclusão sobre:
- igualdade simbólica completa dos jatos escalares e matriciais;
- paridade de \(F(z)\) no jato;
- confronto dos coeficientes \(c_4,c_6,c_8\).

A validação isolada em dois pontos não substitui esses testes.

## Classificação científica

- **Diagnóstico identificado:** erro de implementação na contração escalar, com troca de polarização por momento.
- **Corrigido no código:** avaliadores numérico e de jatos e notação do relatório.
- **Verificado numericamente:** equivalência escalar/matricial e dual/aninhada em \(z=0.1\) e \(z=0.3\), com 75 dígitos de precisão.
- **Pendente:** validação simbólica integrada e confronto de \(c_4,c_6,c_8\).
- **Não demonstrado nesta etapa:** fórmulas exatas para os coeficientes ou identificação do corpo algébrico.

## Próximo passo

Fechar a execução integrada da Etapa 159 corrigida. Somente depois disso reavaliar os coeficientes e decidir se é seguro prosseguir para extração por jatos externos em \(u=z^2\).
