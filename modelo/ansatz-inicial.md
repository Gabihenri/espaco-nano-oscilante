# Formulação inicial do ansatz métrico

**Estado:** exploratório; não constitui solução das equações de Einstein.

## 1. Fundo cosmológico

Adotamos provisoriamente assinatura \((-+++)) e unidades explícitas. Um fundo FLRW espacialmente plano pode ser escrito em coordenadas comóveis como

\[
 ds_0^2=-c^2dt^2+a^2(t)\delta_{ij}dx^i dx^j.
\]

Para curvatura espacial não nula, substituir \(\delta_{ij}dx^i dx^j\) pela métrica espacial apropriada. O fator de escala \(a(t)\) e o parâmetro de Hubble \(H=\dot a/a\) descrevem o fundo, não a perturbação proposta.

## 2. Perturbação

Considerar

\[
g_{\mu\nu}=\bar g_{\mu\nu}+\varepsilon h_{\mu\nu}+O(\varepsilon^2),
\]

com \(\varepsilon\ll1\) como hipótese de regime perturbativo. A decomposição é formal: sob uma transformação infinitesimal de coordenadas, a perturbação muda; portanto, observáveis e condições de gauge deverão ser tratados explicitamente.

Um ansatz de fase rápida é

\[
h_{\mu\nu}(x)=\operatorname{Re}\left[A_{\mu\nu}(x)e^{i\Phi(x)/\delta}\right],
\]

onde \(A_{\mu\nu}\) varia lentamente em comparação com a fase, \(0<\delta\ll1\) é um parâmetro formal de separação de escalas e \(k_\mu=\nabla_\mu\Phi\) é o covetor de onda. Essa forma é uma ferramenta de análise assintótica, não uma equação de movimento.

O comprimento nanométrico deve ser definido como comprimento próprio medido por observadores especificados. A condição \(\ell\sim10^{-9}\,\mathrm m\) não determina sozinha a frequência: será necessária uma relação de dispersão derivada da dinâmica.

## 3. Média e a armadilha da média nula

Para uma média definida por um operador \(\langle\cdot\rangle_L\) numa janela de escala \(L\), pode-se investigar a condição

\[
\langle h_{\mu\nu}\rangle_L\simeq0,\qquad L\gg\ell.
\]

Isso não implica

\[
\langle G_{\mu\nu}[g]\rangle_L
=G_{\mu\nu}[\bar g],
\]

pois o tensor de Einstein é não linear na métrica e em suas derivadas. Em geral, aparecem termos quadráticos e de ordem superior, esquematicamente

\[
\langle G[g]\rangle_L
=G[\bar g]+\langle G^{(2)}[h,h]\rangle_L+\cdots.
\]

A contribuição efetiva de backreaction, sua definição e sua dependência do procedimento de média são parte central do problema, não podem ser descartadas por simetria oscilatória sem demonstração.

## 4. Equações de campo e conservação

O ponto de partida relativístico é

\[
G_{\mu\nu}[g]+\Lambda g_{\mu\nu}
=\frac{8\pi G}{c^4}T_{\mu\nu}.
\]

A identidade de Bianchi implica conservação covariante compatível,

\[
\nabla^\mu G_{\mu\nu}=0,
\]

e, para \(\Lambda\) constante, exige \(\nabla^\mu T_{\mu\nu}=0\). Se houver novos campos ou acoplamentos, suas contribuições e leis de conservação devem ser especificadas. Não se pode inserir uma oscilação arbitrária na métrica e presumir que ela satisfaça essas condições.

## 5. Condições mínimas a demonstrar

1. Existência de uma dinâmica para \(h_{\mu\nu}\), incluindo fonte ou ação efetiva.
2. Consistência de gauge e identificação de graus de liberdade físicos.
3. Solução das equações de campo na ordem perturbativa utilizada.
4. Estabilidade e ausência de modos patológicos no regime considerado.
5. Definição geométrica da média, janela e observadores.
6. Controle dos termos não lineares e da backreaction.
7. Recuperação de FLRW e de sua expansão efetiva dentro dos limites observacionais.

## 6. Próxima derivação

Expandir o tensor de Einstein em ordens de \(\varepsilon\):

\[
G_{\mu\nu}[\bar g+\varepsilon h]
=G^{(0)}_{\mu\nu}[\bar g]
+\varepsilon G^{(1)}_{\mu\nu}[h]
+\varepsilon^2G^{(2)}_{\mu\nu}[h,h]+\cdots.
\]

A primeira tarefa técnica será explicitar \(G^{(1)}\) no fundo FLRW, escolher um setor de perturbações com significado físico e derivar a equação dinâmica correspondente. Em seguida, calcular a média dos termos de segunda ordem. Só então será possível avaliar se a condição de média zero preserva o fundo cosmológico.
