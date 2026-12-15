# Etapa 158 — redução escalar exata do vértice

## Objetivo

Reduzir a contração matricial utilizada nas Etapas 133 e 153 a produtos escalares, sem alterar a definição do vértice nem a quantidade física expandida.

Para cada índice \(i\), sejam \(j,k\) os outros dois índices e
\[
A_i=i(k_i e_i^T+e_i k_i^T),\qquad
D_{jk}=C_i(e_j e_k^T+e_k e_j^T),
\]
com
\[
C_i=\omega_j\omega_k-k_j\cdot k_k.
\]
A parcela original é
\[
2\operatorname{tr}(A_i)\operatorname{tr}(D_{jk})
+2t\operatorname{tr}(A_iD_{jk}).
\]

## Identidade demonstrada

Usando \(\operatorname{tr}(ab^T)=b\cdot a\), obtemos
\[
\operatorname{tr}(A_i)=2i(k_i\cdot e_i),
\qquad
\operatorname{tr}(D_{jk})=2C_i(e_j\cdot e_k),
\]
e
\[
\operatorname{tr}(A_iD_{jk})
=2iC_i\left[
(e_i\cdot e_j)(k_i\cdot e_k)
+(e_i\cdot e_k)(k_i\cdot e_j)
\right].
\]
Portanto, a contribuição de cada índice é exatamente
\[
\boxed{
V_i=4iC_i\left[
2(k_i\cdot e_i)(e_j\cdot e_k)
+t\left((e_i\cdot e_j)(k_i\cdot e_k)
+(e_i\cdot e_k)(k_i\cdot e_j)\right)
\right].
}
\]
Somando em \(i=1,2,3\), recupera-se exatamente o vértice matricial das etapas anteriores. A identidade não depende de condições on-shell, de dimensão específica ou das escolhas físicas dos vetores.

## Verificação computacional

Foi criado `verificadores/reducao_escalar_vertice_etapa158.py`. O script constrói vetores simbólicos genéricos em três dimensões, calcula os traços matriciais e verifica que a diferença para a expressão escalar é identicamente zero em SymPy.

A identidade foi também verificada simbolicamente nesta sessão: a simplificação da diferença resultou em zero. O script publicado foi relido após o commit, mas não foi executado diretamente de um checkout GitHub nesta sessão.

## Consequência para a derivada angular

Como a redução é uma identidade algébrica, pode-se derivar sua forma escalar termo a termo. Para qualquer produto escalar dependente de \(\theta\),
\[
\frac{d}{d\theta}(a\cdot b)
=a'\cdot b+a\cdot b'.
\]
Assim, a derivada do vértice passa a envolver somente derivadas de \(C_i\) e dos produtos escalares entre momentos e polarizações. Isso evita a expansão de produtos de matrizes \(3\times3\) em cada coeficiente de jato.

## O que esta etapa não demonstra

- Não calcula novos valores de \(c_4,c_6,c_8\).
- Não identifica o corpo algébrico dos coeficientes.
- Não certifica a expansão completa de \(F=V_L'V_R\).
- Não altera os resultados numéricos nem as classificações anteriores.

## Classificação

- **Demonstrado exatamente:** redução do termo matricial a produtos escalares para vetores arbitrários.
- **Verificado simbolicamente:** diferença entre as duas expressões é zero em SymPy.
- **Em aberto:** aplicar a redução ao jato físico e obter certificados exatos para os coeficientes de \(F\).

## Próxima etapa

Implementar a versão escalar sobre jatos par/ímpar e duais angulares, comparando-a com o avaliador numérico da Etapa 156 em pontos de teste antes de tentar a extração simbólica de \(c_4,c_6,c_8\).
