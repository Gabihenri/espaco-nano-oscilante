# Etapa 157 — busca controlada de reconhecimento algébrico

## Objetivo

Investigar se os coeficientes
\[
c_4=-13.00344113016202424218948145525152309689308909\ldots,
\]
\[
c_6=37.12092286741205573945111579987521385494922519\ldots,
\]
\[
c_8=-50.38702734023984932863461557878601906818895160\ldots
\]
da expansão de
\[
F(z)=\left.\frac{\partial V_L}{\partial\theta}\right|_{\theta=0}V_R(0,z)
\]
admitem reconhecimento em \(\mathbb Q(\sqrt3)\), sem confundi-los com os coeficientes da derivada isolada \(V_L'\).

## Procedimento

Foi publicado `verificadores/reconhecimento_algebrico_F_etapa157.py`. O programa importa o avaliador da Etapa 156, eleva a precisão para 100 dígitos, recalcula os coeficientes por diferenciação de alta precisão e usa PSLQ em duas buscas:

1. Relações lineares inteiras \(A c_n+B+C\sqrt3=0\), com altura máxima de \(10^6,10^8,10^{10},10^{12}\).
2. Relações quadráticas inteiras \(A c_n^2+B c_n+C=0\), com altura máxima de \(10^{12}\).

Nesta sessão, o núcleo numérico foi reproduzido independentemente com 100 dígitos e produziu:
\[
\begin{aligned}
c_4={}&-13.00344113016202424218948145525152309689308909347636319670400482289475946868712047\ldots,\\
c_6={}&37.12092286741205573945111579987521385494922518703279645326958936148534922437605032\ldots,\\
c_8={}&-50.38702734023984932863461557878601906818895160344256531917560086486052440493484451\ldots.
\end{aligned}
\]

A reprodução local foi feita a partir das fórmulas e do algoritmo relidos das Etapas 133 e 156. O arquivo publicado da Etapa 157 foi relido após o commit, mas não foi executado diretamente a partir de um checkout GitHub nesta sessão. Portanto, a evidência de execução refere-se ao núcleo numérico independente, não ao script publicado como artefato executado.

## Resultado da busca

Com tolerância de \(10^{-80}\), nenhuma relação linear em \(\mathbb Q(\sqrt3)\) foi encontrada para qualquer um dos três coeficientes dentro dos limites de altura testados até \(10^{12}\). Também não foi encontrada relação quadrática inteira de altura até \(10^{12}\) na busca especificada.

Em uma busca exploratória com limite muito maior, o PSLQ devolveu relações com coeficientes enormes. Essas relações não foram aceitas: relações de altura elevada podem ajustar numericamente aproximações finitas e não constituem evidência suficiente de uma identidade algébrica. Nenhuma delas foi promovida a fórmula.

## Interpretação e limites

- **Verificado numericamente:** os três coeficientes foram recalculados com 100 dígitos no núcleo independente.
- **Busca negativa limitada:** não apareceu representação linear em \(1,\sqrt3\) com altura até \(10^{12}\), nem relação quadrática inteira dentro do limite declarado.
- **Não demonstrado:** que algum coeficiente esteja fora de \(\mathbb Q(\sqrt3)\).
- **Em aberto:** identificar o corpo algébrico correto e obter certificados exatos por redução simbólica, polinômio mínimo certificado ou identidade algébrica.

A ausência de uma relação PSLQ em um limite finito não prova transcendência, não exclui \(\mathbb Q(\sqrt3)\) e não determina o grau algébrico. A próxima etapa deve atacar a estrutura algébrica das expressões de jatos físicos, em vez de aumentar indiscriminadamente os limites de PSLQ.

## Arquivo

- `verificadores/reconhecimento_algebrico_F_etapa157.py`

## Próxima etapa

Derivar uma representação algébrica exata e compacta dos jatos de normas, polarizações e contrações matriciais, procurando eliminar radicais intermediários antes da expansão. O objetivo é construir uma expressão simbólica exata para os primeiros coeficientes de \(F\), sem assumir antecipadamente o corpo \(\mathbb Q(\sqrt3)\).
