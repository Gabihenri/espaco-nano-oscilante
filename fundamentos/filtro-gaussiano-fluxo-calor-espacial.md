# Interpretação do filtro gaussiano como fluxo de calor espacial

**Etapa:** 183  
**Estado:** identidade espectral demonstrada; origem dinâmica do parâmetro continua em aberto.

## 1. Definição do filtro

O benchmark usa

\[
f_k=\exp[-(k/k_c)^2].
\]

Para uma função espacial \(\phi(\mathbf{x})\), adote a convenção de Fourier em que o Laplaciano euclidiano satisfaz
\[
\mathcal F[\nabla^2\phi](\mathbf{k})=-k^2\tilde\phi(\mathbf{k}).
\]
O semigrupo de calor \(e^{s\nabla^2}\) atua no espaço de Fourier por
\[
\mathcal F[e^{s\nabla^2}\phi](\mathbf{k})
=e^{-s k^2}\tilde\phi(\mathbf{k}).
\]
Logo, com
\[
\boxed{s=k_c^{-2}},
\]
temos a identidade exata
\[
\boxed{f_k=e^{-s k^2}
\quad\Longleftrightarrow\quad
\phi_s=e^{s\nabla^2}\phi.}
\]
O filtro não é, por si, uma oscilação nem um modo com número de onda único: é uma operação de suavização espacial.

## 2. Núcleo no espaço real

Em três dimensões, o núcleo de calor é
\[
K_s(\mathbf r)=\frac{1}{(4\pi s)^{3/2}}
\exp\!\left(-\frac{r^2}{4s}\right),
\qquad
\phi_s(\mathbf x)=\int d^3y\,K_s(\mathbf x-\mathbf y)\phi(\mathbf y).
\]
Para \(s=k_c^{-2}\), o raio no qual o núcleo cai por um fator \(e^{-1}\) é
\[
r_e=2\sqrt{s}=\frac{2}{k_c}.
\]
A variância por coordenada é \(2s=2/k_c^2\), e o raio RMS tridimensional é \(\sqrt{6}/k_c\). Portanto, nem mesmo no núcleo gaussiano há uma única “largura” sem especificar a convenção. O valor \(1/k_c\) é a escala inversa espectral; \(2/k_c\) é o raio e-fold do núcleo espacial.

Se o filtro atua sobre um espectro de potência por meio de \(|f_k|^2\), então
\[
|f_k|^2=e^{-2k^2/k_c^2},
\]
que corresponde ao parâmetro de fluxo \(s_{\rm power}=2/k_c^2\). É necessário conferir se o código aplica \(f_k\) a amplitudes ou a potências antes de interpretar uma largura real.

## 3. Generalização em FLRW

Em uma hipersuperfície espacial FLRW, o Laplaciano físico é
\[
D^2=a^{-2}(t)\nabla_{\rm com}^2.
\]
O filtro comóvel do benchmark pode ser escrito como
\[
e^{\nabla_{\rm com}^2/k_c^2}
=e^{s_{\rm phys}(t)D^2},
\qquad
s_{\rm phys}(t)=\frac{a^2(t)}{k_c^2}.
\]
Assim, o raio e-fold físico da suavização é
\[
r_{e,\rm phys}(t)=\frac{2a(t)}{k_c}.
\]
Isto é uma interpretação geométrica da operação espectral, não uma identificação observacional. A normalização de \(a\), a dimensão de \(k_c\) e a massa de referência ainda precisam ser fixadas para expressar esse raio em SI.

## 4. O que seria necessário para tornar o corte dinâmico

A equação auxiliar de fluxo
\[
\partial_s\phi_s=D^2\phi_s,
\qquad \phi_{s=0}=\phi
\]
gera matematicamente o filtro para um valor final \(s_*=a^2/k_c^2\). Mas, se \(s_*\) for simplesmente escolhido, o corte continua sendo um parâmetro externo.

Uma origem física exigiria pelo menos uma destas construções, ainda não adotadas:

1. derivar \(s_*\) de um campo ou grau de liberdade dinâmico;
2. obter o fator de forma de uma ação efetiva não local, com estabilidade e causalidade analisadas;
3. derivar o filtro de graus de liberdade integrados, demonstrando o regime de validade e a dependência de escala.

Há uma cautela adicional: usar \(D^2\) seleciona as hipersuperfícies espaciais e, portanto, uma foliação temporal preferida. Uma formulação covariante precisaria justificar essa estrutura ou substituir o operador por um objeto covariante sem introduzir instabilidades.

## 5. Consequências para o projeto

- O filtro gaussiano é exatamente um fluxo de calor espacial em parâmetro fictício.
- O parâmetro \(k_c\) controla a resolução espectral; não é automaticamente frequência de oscilação, massa ou comprimento de onda de uma excitação.
- A interpretação em espaço real depende de se o filtro age sobre amplitudes ou potências.
- A escala física associada à suavização comóvel evolui como \(a(t)/k_c\), mas sua conversão para metros continua condicional.
- Nenhuma ação do Espaço Nano-Oscilante foi derivada por esta identidade.

## 6. Classificação epistemológica

**Demonstrado matematicamente:** equivalência do multiplicador gaussiano ao semigrupo de calor; forma do núcleo; raio e-fold e raio RMS; fator de escala na versão FLRW espacial.

**Condicional:** interpretação como largura física, pois depende da convenção espectral, da ação do filtro no código e da normalização dimensional.

**Em aberto:** mecanismo que fixa \(s_*\) ou \(k_c\), covariância, causalidade, estabilidade, acoplamento à geometria e backreaction.

**Não demonstrado:** existência de uma estrutura métrica oscilante em escala nanométrica.

## 7. Próxima verificação

Auditar o ponto exato do código em que \(f_k\) entra no cálculo para decidir se ele multiplica amplitude modal, integrando espectral ou potência. Em seguida, comparar o operador de suavização com a definição da variável física usada no ansatz geométrico. Não identificar os dois setores sem derivação.


## 8. Auditoria do ponto de aplicação no código

A inspeção dos scripts confirma a distinção entre amplitude e potência:

- Em `verificadores/estados_hadamard_excitados_flrw.py`, a transformação de Bogoliubov usa
  `beta = amplitude * exp(-(ks/KC)**2) * exp(1j*phase)`. Portanto, o fator gaussiano multiplica a **amplitude modal** \(\beta_k\).
- Em `verificadores/media_fase_estados_hadamard.py` e `verificadores/escala_media_fase_hadamard.py`, o peso quadrático é explicitamente \(f_k^2=\exp[-2(k/k_c)^2]\), como esperado para observáveis quadráticos após a média de fase.
- Em `verificadores/assintotica_uv_media_fase_hadamard.py`, o código usa diretamente `f2=np.exp(-2*(ks/kc)**2)` no peso de tensão.

Assim, a leitura correta do benchmark é: o fluxo de calor com \(s=1/k_c^2\) descreve a forma espectral da amplitude \(\beta_k\); os observáveis quadráticos carregam o multiplicador \(e^{-2sk^2}\), equivalente ao semigrupo com parâmetro \(2s\). Não se deve interpretar a largura de potência como se fosse a largura da amplitude.

Esta auditoria é específica dos scripts citados. Ela não transforma o filtro em dinâmica nem prova que o parâmetro \(k_c\) seja um comprimento físico do setor geométrico.
