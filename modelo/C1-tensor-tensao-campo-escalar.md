# C1 a partir do tensor de tensão de um campo escalar real

**Estado:** derivação e benchmark no limite local de Minkowski/WKB. Não é solução Einstein–Klein-Gordon cosmológica.

## 1. Campo e convenções

Assinatura \((-+++ )\), campo escalar canônico real e potencial arbitrário:
\[
T_{\mu\nu}=\partial_\mu\phi\partial_\nu\phi
-g_{\mu\nu}\left[\frac12(\partial\phi)^2+V(\phi)\right].
\]
Para as componentes espaciais, a parte sem traço é
\[
\boxed{\Pi_{ij}=(\partial_i\phi\partial_j\phi)^{TF}},
\qquad X_{ij}^{TF}=X_{ij}-\frac13\delta_{ij}X_{kk}.
\]
O potencial e os termos proporcionais a \(\delta_{ij}\) não contribuem diretamente para essa parte sem traço.

Considere uma superposição local de ondas planas:
\[
\phi(t,\mathbf x)=\sum_{a=1}^N A_a
\cos(\mathbf k_a\cdot\mathbf x-\omega_a t+\theta_a).
\]
Este ansatz é local/WKB quando o fundo cosmológico varia pouco durante um período; aqui não se resolve a evolução de \(a(t)\).

## 2. Gradiente e média de fases

Escrevendo \(\mathbf k_a=k_a\mathbf n_a\):
\[
\partial_i\phi=-\sum_a A_a k_a n_{ai}\sin\psi_a.
\]
Se as fases \(\theta_a\) forem independentes e uniformes, a média sobre fases elimina os termos cruzados:
\[
\left\langle\partial_i\phi\partial_j\phi\right\rangle_\theta
=\frac12\sum_a A_a^2 k_a^2 n_{ai}n_{aj}.
\]
Definindo pesos positivos \(w_a=A_a^2k_a^2\), \(p_a=w_a/\sum_b w_b\), resulta
\[
\frac{\langle\partial_i\phi\partial_j\phi\rangle_\theta}
{\operatorname{tr}\langle\partial_i\phi\partial_j\phi\rangle_\theta}
=\sum_a p_a n_{ai}n_{aj}.
\]
Portanto, a razão de anisotropia da tensão espacial coarse-grained é exatamente o proxy ponderado C1, mas agora derivado do tensor de tensão do campo escalar sob a hipótese explícita de fases independentes.

## 3. Segundo momento do ensemble direcional

Para direções independentes e uniformes em \(S^2\), a parte sem traço normalizada \(Q_{ij}\) obedece:
\[
\mathbb E\|Q\|_F^2=\frac23\sum_a p_a^2
=\frac{2}{3N_{\rm ef}},
\qquad
N_{\rm ef}=\frac{1}{\sum_a p_a^2}.
\]
Esta identidade não requer pesos iguais. Ela requer independência direcional e média de fase que elimine os termos cruzados.

## 4. Distinção crucial: ponto local versus média

Em um ponto, defina \(g_i=\partial_i\phi\). O tensor local de gradientes é o produto externo \(g_i g_j\), de posto um. Se \(g\ne0\):
\[
\frac{\|(g_i g_j)^{TF}\|_F}{g_kg_k}
=\sqrt{\frac23}.
\]
Assim, o aumento de \(N\) não torna a tensão local isotrópica por si só. A redução estatística ocorre na média sobre fases/espaço-tempo e/ou no ensemble de direções, não ponto a ponto. Para uma configuração finita de modos, mesmo a média de fase pode permanecer anisotrópica; a isotropização adicional é uma afirmação estatística sobre o ensemble direcional.

## 5. Verificação numérica

Script: `verificadores/C1_tensao_campo_escalar.py`; workflow: `.github/workflows/C1-tensao-campo-escalar.yml`.
- 32 modos com \(w_a=0.72^a\), 4000 ensembles direcionais.
- Comparação do RMS da anisotropia com \(\sqrt{2/(3N_{ef})}\).
- Para uma configuração fixa, amostragem de 32768 conjuntos de fases e comparação do tensor amostrado com a média de fase analítica.
- O script também registra a anisotropia local de posto um, \(\sqrt{2/3}\).

## 6. Alcance e limitações

**DERIVADO:** a parte sem traço do tensor canônico espacial reduz-se ao produto dos gradientes; para fases independentes, a média de fase produz o tensor ponderado.

**TESTÁVEL:** convergência da média de fase e escala do ensemble de direções, nos parâmetros do script.

**NÃO demonstrado:** que fases físicas do Espaço Nano-Oscilante sejam independentes; que o ensemble de direções seja isotrópico; que a média escolhida seja a média gravitacionalmente relevante; que a aproximação local/WKB permaneça válida em toda a evolução.

Não foram incluídos os vínculos de Einstein, perturbações métricas, backreaction, renormalização, interações, nem evolução FLRW autoconsistente. A conclusão não promove C1 a lei cosmológica.
