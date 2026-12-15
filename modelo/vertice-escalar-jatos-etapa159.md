# Etapa 159 — vértice escalar sobre jatos e plano de confronto

## Objetivo

Aplicar a identidade escalar demonstrada na Etapa 158 à representação física em jatos pares/ímpares e duais angulares das Etapas 151–154. O propósito é evitar produtos matriciais (3\times3) durante a expansão formal, preservando exatamente o vértice.

## Implementação

Foi criado:

- `verificadores/vertice_escalar_jatos_etapa159.py`

A rotina importa a construção cinemática e os vetores físicos da Etapa 154, mas calcula cada vértice pela expressão escalar
\[
V=\sum_{i=1}^3 4i C_i\left[
2(k_i\cdot e_i)(e_j\cdot e_k)
+t\left((e_i\cdot e_j)(k_i\cdot k_k)
+(e_i\cdot e_k)(k_i\cdot k_j)\right)
\right],
\]
com
\[
C_i=\omega_j\omega_k-k_j\cdot k_k.
\]

A rotina preserva a estrutura dual (X=X_0+\theta X_1), com (\theta^2=0), e a decomposição de paridade (f(z)=f_e(z^2)+zf_o(z^2)). Ela contém três níveis de verificação:

1. igualdade coeficiente a coeficiente entre os vértices escalares e matriciais para os jatos físicos esquerdo e direito;
2. igualdade entre os produtos (F=V_L'V_R) calculados pelas duas representações;
3. comparação de (c_4,c_6,c_8) do jato escalar com diferenciação de alta precisão do avaliador independente em mpmath da Etapa 156.

## Estado da verificação nesta etapa

A implementação foi publicada, mas **não foi executada nesta sessão**. Portanto, não registro os testes do script como aprovados, não afirmo que a comparação numérica foi concluída e não apresento novos valores de coeficientes.

A igualdade matemática entre as fórmulas matricial e escalar é consequência exata da identidade geral da Etapa 158. Isso justifica a substituição algébrica no código, mas não substitui a execução do verificador integrado: erros de montagem, indexação, truncagem ou interface entre módulos ainda precisam ser excluídos por execução.

## O que foi estabelecido e o que permanece em aberto

- **Demonstrado na Etapa 158:** a contração matricial de cada parcela é idêntica à expressão em produtos escalares para vetores arbitrários.
- **Implementado nesta etapa:** a versão escalar opera sobre os mesmos objetos de jato e duais angulares usados na construção física da Etapa 154.
- **Ainda não verificado por execução nesta etapa:** igualdade dos coeficientes físicos gerados pelas duas implementações e concordância numérica independente para (c_4,c_6,c_8).
- **Em aberto:** reconhecimento algébrico exato desses coeficientes. Nenhuma conjectura de pertencimento a (\mathbb Q(\sqrt3)) deve ser promovida a resultado sem certificado.

## Próxima etapa

Executar o verificador integrado em ambiente com SymPy e mpmath, corrigir eventuais incompatibilidades e registrar os resíduos de cada comparação. Somente após esses testes será apropriado usar a implementação escalar para buscar expressões exatas dos coeficientes.
