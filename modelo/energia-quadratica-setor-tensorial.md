# Energia quadrática do setor tensorial: teste de cancelamento

**Estado:** derivação padrão de teoria perturbativa; teste de controle, não uma nova teoria.

## 1. Ação quadrática

Considere relatividade geral em fundo FLRW espacialmente plano, com unidades naturais \(c=\hbar=1\), assinatura \((-+++ )\), e perturbação tensorial TT definida por

\[
ds^2=a^2(\eta)[-d\eta^2+(\delta_{ij}+\gamma_{ij})dx^i dx^j].
\]

Após usar as equações de fundo e descartar termos de fronteira, a ação de segunda ordem para os modos tensoriais é

\[
S_T^{(2)}=\frac{M_{\rm Pl}^2}{8}
\int d\eta\,d^3x\,a^2
\left[\gamma'_{ij}\gamma'_{ij}
-\partial_k\gamma_{ij}\partial_k\gamma_{ij}\right],
\]

onde \(M_{\rm Pl}^2=(8\pi G)^{-1}\) é a massa de Planck reduzida. Os índices espaciais são contraídos com \(\delta_{ij}\). Esta normalização corresponde à definição da perturbação na métrica acima.

Variando a ação em relação a \(\gamma_{ij}\), com condições de contorno apropriadas, recupera-se

\[
\gamma_{ij}''+2\mathcal H\gamma_{ij}'-\nabla^2\gamma_{ij}=0.
\]

## 2. Hamiltoniano quadrático

O momento canônico conjugado é

\[
\pi_{ij}=\frac{\partial\mathcal L}{\partial\gamma'_{ij}}
=\frac{M_{\rm Pl}^2a^2}{4}\gamma'_{ij}.
\]

A densidade Hamiltoniana em relação ao tempo conforme, no setor tensorial livre, é

\[
\mathcal H_T^{(2)}
=\frac{M_{\rm Pl}^2a^2}{8}
\left[\gamma'_{ij}\gamma'_{ij}
+\partial_k\gamma_{ij}\partial_k\gamma_{ij}\right].
\]

Como os termos são somas de quadrados reais, esta expressão é não negativa. Ela é a densidade Hamiltoniana canônica em coordenadas conformes; não deve ser confundida sem conversões com uma densidade de energia local medida por qualquer observador em espaço-tempo curvo. No regime de alta frequência, a interpretação física efetiva é dada pelo tensor de Isaacson, sob as hipóteses de validade correspondentes.

## 3. Onda monocromática local

Em uma região pequena comparada com a escala de evolução de \(a(\eta)\), considere um modo sub-Hubble aproximado

\[
\gamma_{ij}=A e_{ij}\cos(\mathbf k\cdot\mathbf x-k\eta),
\]

onde \(e_{ij}\) é uma polarização TT constante, \(A\) é amplitude pequena e \(k=|\mathbf k|\). A normalização de \(e_{ij}\) pode ser absorvida em \(A\).

Média sobre muitas fases fornece

\[
\langle\gamma'_{ij}\gamma'_{ij}\rangle
=\frac12 A^2 k^2 e_{ij}e_{ij},
\]

\[
\langle\partial_m\gamma_{ij}\partial_m\gamma_{ij}\rangle
=\frac12 A^2 k^2 e_{ij}e_{ij}.
\]

Logo,

\[
\boxed{
\langle\mathcal H_T^{(2)}\rangle
=\frac{M_{\rm Pl}^2a^2}{8}
A^2k^2 e_{ij}e_{ij}>0
}
\]

para amplitude não nula e polarização física não nula. O valor exato da energia efetiva gravitacional deve ser expresso com a convenção de média e tensor efetivo apropriados; o resultado robusto aqui é a positividade do Hamiltoniano quadrático tensorial e a sobrevivência de termos quadráticos.

## 4. Por que a fase não cancela a energia

Para uma oscilação real \(q=A\cos\phi\),

\[
\langle q\rangle=0,
\qquad
\langle q^2\rangle=\frac{A^2}{2}.
\]

Trocar \(\phi\) por \(\phi+\pi\) inverte o sinal de \(q\), mas não altera \(q^2\). Assim, ondas de fases opostas podem cancelar a média linear ou o fluxo vetorial de momento em uma configuração simétrica, enquanto suas contribuições energéticas quadráticas se somam.

Uma distribuição aleatória de fases também pode produzir \(\langle\gamma_{ij}\rangle=0\), mas em geral mantém variância e espectro de potência não nulos. Para um conjunto de modos físicos independentes, a energia quadrática soma contribuições não negativas no regime de validade desta descrição.

## 5. Resultado e alcance

**Resultado do teste:** no setor tensorial TT da relatividade geral, uma perturbação não trivial não consegue eliminar sua contribuição quadrática apenas por cancelamento de fase ou média linear nula.

Isso não prova um teorema universal sobre todos os setores, estados quânticos, teorias modificadas ou definições de energia gravitacional. Em particular, modos cosmológicos super-Hubble, variáveis escalares, termos de interação, escolhas de observadores e esquemas de média exigem análise própria. A aproximação de Isaacson é adequada a ondas de comprimento muito menor que a escala de curvatura do fundo, não a todos os modos cosmológicos.

## 6. Implicação para a hipótese

Para manter a proposta, não basta postular oscilações simétricas. Será necessário especificar uma dinâmica física e demonstrar uma das possibilidades seguintes:

1. a amplitude é suficientemente pequena para que a contribuição quadrática esteja abaixo dos limites relevantes;
2. o modo não é um grau de liberdade tensorial radiativo convencional, e sua dinâmica e energia efetiva são derivadas de uma teoria explícita;
3. contribuições adicionais cancelam a energia efetiva sem introduzir instabilidades, graus de liberdade fantasmas ou violar conservação;
4. a variável oscilatória não representa uma perturbação física independente da métrica, mas uma parametrização redundante/gauge — caso em que não constitui efeito geométrico observável.

Nenhuma dessas possibilidades está demonstrada para o Espaço Nano-Oscilante.
