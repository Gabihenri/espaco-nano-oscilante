# Decomposição escalar-vetorial-tensorial da métrica

**Estado:** estrutura cinemática padrão da teoria de perturbações cosmológicas lineares. Não constitui, por si só, uma dinâmica para o Espaço Nano-Oscilante.

## 1. Convenções e métrica

Consideramos fundo FLRW espacialmente plano, assinatura \((-+++ )\), tempo conforme \(\eta\), fator de escala \(a(\eta)\), e perturbações de primeira ordem:

\[
ds^2=a^2(\eta)\left[
-(1+2\phi)d\eta^2+2B_i d\eta dx^i+
\big((1-2\psi)\delta_{ij}+2E_{ij}\big)dx^i dx^j
\right].
\]

A decomposição de Helmholtz do vetor deslocamento é

\[
B_i=\partial_i B+S_i,\qquad \partial_iS_i=0.
\]

A decomposição do tensor espacial simétrico é

\[
E_{ij}=\partial_i\partial_j E+
\frac12(\partial_iF_j+\partial_jF_i)+\frac12h_{ij},
\]

com

\[
\partial_iF_i=0,\qquad
\partial_i h_{ij}=0,\qquad h_{ii}=0.
\]

Portanto:
- setor escalar: \(\phi,\psi,B,E\);
- setor vetorial: \(S_i,F_i\), cada um transversal;
- setor tensorial: \(h_{ij}\), transversal e sem traço.

A decomposição pressupõe condições de contorno adequadas e inversões do Laplaciano bem definidas. O modo homogêneo \(k=0\) requer tratamento separado; não se deve aplicar automaticamente fórmulas que dividem por \(k^2\) a esse modo.

## 2. Contagem e liberdade de coordenadas

Uma perturbação métrica simétrica em quatro dimensões tem dez componentes. A decomposição acima reorganiza essas componentes por seu comportamento sob rotações espaciais: quatro escalares, dois vetores transversais (quatro componentes ao todo) e um tensor TT (duas componentes independentes).

Uma transformação infinitesimal de coordenadas contém uma função temporal escalar, uma função espacial escalar e um vetor espacial transversal. Essas funções alteram as variáveis escalares e vetoriais da métrica. Portanto, nem cada componente escrita acima representa um grau de liberdade físico independente.

Em primeira ordem:
- duas combinações escalares independentes podem ser construídas como variáveis gauge-invariantes (potenciais de Bardeen, com definições dependentes das convenções);
- a combinação vetorial métrica gauge-invariante pode ser representada por uma combinação de \(S_i\) e \(F_i'\);
- o tensor TT \(h_{ij}\) é gauge-invariante em primeira ordem.

A escolha do gauge newtoniano/longitudinal pode fixar os dois graus de liberdade escalares de coordenadas, frequentemente escolhendo \(B=E=0\). No setor vetorial, uma escolha usual fixa \(F_i=0\), deixando a combinação vetorial invariante representada no deslocamento. Essas escolhas são conveniências de coordenadas, não mecanismos físicos de cancelamento.

## 3. O que a relatividade geral padrão prevê

A decomposição SVT desacopla os setores nas equações lineares porque o fundo FLRW é espacialmente isotrópico. Essa separação não significa que os setores permaneçam desacoplados em ordens superiores: produtos de perturbações de primeira ordem podem atuar como fontes para outros setores em segunda ordem.

Em relatividade geral com matéria perfeita convencional:
- o setor escalar está ligado a perturbações de densidade, velocidade e pressão; a diferença entre os potenciais escalares depende, em particular, da tensão anisotrópica;
- o setor vetorial é sujeito a vínculos e, sem fontes vetoriais apropriadas, os modos livres tipicamente decaem com a expansão;
- o setor tensorial contém os dois modos radiativos usuais.

Essas afirmações dependem do conteúdo material e das equações de campo. Não podem ser transferidas automaticamente para uma teoria modificada ou para um novo campo postulados pelo Espaço Nano-Oscilante.

## 4. Consequência para uma oscilação nanométrica

Uma oscilação escrita em uma componente como \(B\), \(E\), \(\phi\) ou \(\psi\) pode ser parcialmente ou totalmente dependente de gauge. Antes de atribuir significado físico a uma oscilação com comprimento de onda nanométrico, é necessário:

1. identificar a variável gauge-invariante correspondente;
2. especificar se a oscilação pertence à métrica, à matéria ou a um campo adicional;
3. fornecer uma ação ou equações de campo que determinem sua evolução;
4. calcular os vínculos e as equações de evolução;
5. calcular as fontes quadráticas e a backreaction no regime de validade;
6. identificar um observável independente de coordenadas que possa, em princípio, testar o efeito.

Uma oscilação puramente de gauge não constitui uma nova estrutura física do espaço-tempo.

## 5. Limite da separação SVT

O desacoplamento escalar-vetorial-tensorial é uma propriedade das equações linearizadas em torno de um fundo isotrópico. Em segunda ordem, termos esquematicamente como \(\phi\,\partial_i\partial_j E\), \(S_iS_j\) ou \(h_{ik}h_{kj}\) podem gerar componentes com diferentes propriedades rotacionais. Assim, uma análise de cancelamento precisa ser feita sobre as equações completas até a ordem pertinente, não setor por setor por simples analogia com a primeira ordem.

## 6. Classificação

- **Estabelecido:** decomposição SVT e liberdade de gauge em perturbações cosmológicas lineares.
- **Estabelecido sob hipóteses usuais:** desacoplamento dos setores na ordem linear sobre FLRW isotrópico.
- **Não demonstrado:** existência de um modo físico universal de comprimento nanométrico.
- **Não demonstrado:** cancelamento de sua contribuição quadrática.
- **Questão aberta:** qual variável gauge-invariante, se alguma, representa a hipótese do Espaço Nano-Oscilante?
