# Etapa 143 — segunda implementação simbólica por séries duais matriciais

## 1. Estado inicial

HEAD inicial confirmado em \`main\`: \`8c8dd5a1b4892422dda2e64dc70c4fd1eb8a5b9b\`.
Relido o verificador da Etapa 140 e o avaliador matricial de referência da Etapa 133.

## 2. Método independente implementado

Foi criada uma segunda implementação que representa cada quantidade como dois vetores finitos de coeficientes:
\[
(f_0,f_1,f_2,f_3),\qquad
(\partial_\theta f_0,\partial_\theta f_1,
\partial_\theta f_2,\partial_\theta f_3).
\]
Produtos são calculados por convolução; inversos, por recorrência triangular; raízes, pela comparação coeficiente a coeficiente de \(g^2=f\). A derivada dual usa as regras exatas de produto, inverso e raiz.

Diferentemente da Etapa 140, esta rotina não chama \`sp.series\` após cada operação. A expansão em série é feita uma vez nas funções cinemáticas fechadas; as operações seguintes ocorrem no anel truncado de coeficientes.

O vértice é reconstruído diretamente com matrizes \(3\times3\):
\[
A_i=i(k_i e_i^T+e_i k_i^T),\qquad
D_{jk}=(\omega_j\omega_k-k_j\cdot k_k)
(e_j e_k^T+e_k e_j^T),
\]
\[
V_L=\sum_i\left[
2\operatorname{tr}(A_i)\operatorname{tr}(D_{jk})
+2t\operatorname{tr}(A_iD_{jk})\right].
\]
Não é utilizada a identidade escalar da Etapa 139.

## 3. Comparação exigida

O novo verificador calcula separadamente:
\[
c_0=[z^0]V'_L,\quad
c_1=[z^1]V'_L,\quad
c_2=[z^2]V'_L.
\]
As asserções exigem:
\[
c_0=0,\qquad c_1=0,\qquad
\frac{c_2}{i}=
-\frac{1094656}{2645}+\frac{391424\sqrt3}{1587}.
\]
A comparação é exata em \(\mathbb Q(\sqrt3)\), não uma tolerância numérica.

## 4. Classificação

- **Implementado:** segunda rotina de séries duais, com convolução e recorrências independentes da estratégia \`sp.series\` da Etapa 140.
- **Implementado:** reconstrução matricial explícita por traços \(3\times3\), sem a redução escalar da Etapa 139.
- **Critério de validação:** as três igualdades simbólicas \(c_0=0,c_1=0,c_2=iA\) estão codificadas como asserções.
- **Limite desta sessão:** o arquivo foi publicado, mas não foi executado no ambiente do repositório. Portanto, não classifico a segunda rotina como execução aprovada; a validação ficará estabelecida quando o script for executado e todas as asserções passarem.

## 5. Próxima etapa

Executar e depurar a nova rotina no ambiente Python disponível, registrar o resultado real de cada asserção e, se houver divergência, localizar o primeiro coeficiente e operação responsáveis. Não substituir a comparação termo a termo por mera coincidência decimal.
