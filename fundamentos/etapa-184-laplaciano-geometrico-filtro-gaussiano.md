# Etapa 184 — compatibilidade do fluxo de calor com a métrica conforme dinâmica

**Estado:** derivação geométrica analítica; nenhuma origem física do filtro foi postulada.

## 1. Pergunta

A identidade da Etapa 183, segundo a qual o filtro gaussiano comóvel é o semigrupo de calor plano, permite interpretar o filtro como suavização da própria geometria oscilante? A resposta é: não diretamente. O operador de Laplace depende da métrica espacial sobre a qual atua. Se a métrica é perturbada, o operador também muda e deixa de ser diagonal na base de Fourier plana.

## 2. Laplaciano espacial da métrica conforme

Considere, em uma fatia temporal, a métrica espacial tridimensional

\[
\gamma_{ij}=e^{2\phi(\mathbf x)}\delta_{ij}.
\]

Para um escalar \(u\), o Laplace–Beltrami é

\[
D_\gamma^2u=\frac{1}{\sqrt{\gamma}}\partial_i\!\left(\sqrt{\gamma}\,\gamma^{ij}\partial_j u\right).
\]

Como \(\sqrt{\gamma}=e^{3\phi}\) e \(\gamma^{ij}=e^{-2\phi}\delta^{ij}\), segue exatamente

\[
\boxed{D_\gamma^2u=e^{-2\phi}\left(\nabla^2u+\nabla\phi\cdot\nabla u\right).}
\]

Para \(\phi=\varepsilon\cos(kx)\), o operador contém coeficientes periódicos. Mesmo que \(u\) seja um único modo plano, \(e^{iqx}\), o termo \(\nabla\phi\cdot\nabla u\) produz modos laterais com números de onda \(q\pm k\), e o fator \(e^{-2\phi}\) produz acoplamentos adicionais. Portanto, os modos de Fourier planos deixam de diagonalizar o Laplaciano físico.

## 3. Consequência para o filtro gaussiano

Na Etapa 183, o filtro plano foi identificado por

\[
e^{s\nabla^2},\qquad s=k_c^{-2}.
\]

Se o objetivo for suavizar um campo escalar usando a geometria espacial perturbada, o operador apropriado é, em princípio,

\[
e^{sD_\gamma^2},
\]

não \(e^{s\nabla^2}\). Como \(D_\gamma^2\) depende de \(\phi\), seu semigrupo depende da própria geometria. Em geral,

\[
e^{sD_\gamma^2}\ne e^{s\nabla^2}
\]

nem pode ser substituído por um multiplicador gaussiano independente de modo na base plana.

A expansão formal para pequena amplitude ilustra o acoplamento:

\[
D_\gamma^2=\nabla^2+\varepsilon\left[-2f\nabla^2+(\nabla f)\cdot\nabla\right]+O(\varepsilon^2),
\quad \phi=\varepsilon f.
\]

Assim, a correção ao filtro depende de comutadores entre o Laplaciano plano e o operador perturbativo; não é obtida apenas substituindo um valor de \(k_c\).

## 4. Covariância e escolha de foliação

Em espaço-tempo, a construção do Laplaciano espacial requer uma congruência temporal ou uma foliação. Com normal unitária \(n^\mu\) e projetor espacial \(h_{\mu\nu}=g_{\mu\nu}+n_\mu n_\nu\) (assinatura \((-+++ )\)), a derivada espacial de um escalar é \(D_\mu u=h_\mu{}^\nu\nabla_\nu u\), e o operador espacial é \(D^2u=D_\mu D^\mu u\). A escolha de \(n^\mu\) é estrutura adicional: o filtro espacial não é, por si só, um operador covariante independente de foliação.

Um operador de onda espaço-temporal \(\Box\) seria covariante, mas não gera o mesmo semigrupo de calor espacial: a assinatura lorentziana torna a evolução difusiva em tempo problemático e levanta questões de causalidade. Não se deve trocar \(D^2\) por \(\Box\) sem definir uma construção física e seu domínio.

## 5. Separação dos dois usos possíveis

Há dois problemas matemáticos distintos:

1. **Filtro de estado/campo em fundo prescrito:** aplicar \(e^{s\nabla^2}\) a amplitudes de Fourier em uma foliação FLRW de fundo. É o benchmark Hadamard auditado na Etapa 183.
2. **Suavização definida pela geometria dinâmica:** aplicar \(e^{sD_\gamma^2}\), onde o operador depende da métrica espacial perturbada. Isso introduz acoplamento entre modos e dependência da foliação.

O primeiro não demonstra o segundo. E nenhum deles, isoladamente, demonstra que o filtro seja uma dinâmica da métrica ou uma excitação física do espaço-tempo.

## 6. Teste controlado proposto

Para o perfil espacial \(\phi(x)=\varepsilon\cos(kx)\), comparar numericamente e perturbativamente:

- o semigrupo plano \(e^{s\nabla^2}u\);
- o semigrupo geométrico \(e^{sD_\gamma^2}u\);
- a expansão de primeira ordem em \(\varepsilon\), com convergência em resolução e domínio periódico.

Usar modos iniciais \(u_q=e^{iqx}\) e medir a amplitude dos modos laterais \(q\pm k\). Verificar o limite \(\varepsilon\to0\), a conservação da média apropriada e a autoadjunção de \(D_\gamma^2\) na medida espacial \(\sqrt\gamma\,d^3x\). O experimento é matemático e não introduz ainda uma interpretação cosmológica.

## 7. Classificação epistemológica

- **Demonstrado analiticamente:** forma exata do Laplace–Beltrami para \(\gamma_{ij}=e^{2\phi}\delta_{ij}\); dependência do operador na métrica espacial.
- **Demonstrado por estrutura do operador:** para \(\phi\) não constante, a base de Fourier plana não diagonaliza em geral \(D_\gamma^2\); há acoplamento de modos.
- **Condicional:** uso do semigrupo geométrico como suavização física, que requer especificar foliação, medida, condições de contorno e origem de \(s\).
- **Em aberto:** derivar \(s\) dinamicamente, justificar a foliação e construir uma versão causal/covariante apropriada.
- **Não demonstrado:** que o filtro gaussiano do benchmark descreva uma oscilação métrica nanométrica ou gere backreaction.

## 8. Decisão

A identidade de fluxo de calor da Etapa 183 permanece correta para o Laplaciano plano do benchmark. A interpretação como filtro da própria geometria é uma hipótese diferente e não pode ser assumida. A próxima etapa será implementar o teste de modo lateral no Laplace–Beltrami conforme, com comparação independente entre solução numérica e expansão em amplitude.

## 9. Fórmula explícita de acoplamento de primeira ordem

A fórmula abaixo considera a métrica **tridimensional** \(\gamma_{ij}=e^{2\phi(x)}\delta_{ij}\), com fator conforme dependente apenas de \(x\), e um escalar homogêneo nas direções \(y,z\). Não se trata do Laplaciano de uma variedade espacial genuinamente unidimensional. Essa distinção é necessária porque o coeficiente do termo \(\phi' u'\) depende da dimensão espacial.

Tome \(f(x)=\cos(kx)\), \(u_q(x)=e^{iqx}\) e \(\phi=\varepsilon f\). Então
\[
D_\gamma^2=A_0+\varepsilon A_1+O(\varepsilon^2),
\quad A_0=\partial_x^2,
\quad A_1=-2f\partial_x^2+f'\partial_x.
\]
Logo
\[
A_1u_q=c_+(q)u_{q+k}+c_-(q)u_{q-k},
\quad
c_+(q)=q^2-\frac{qk}{2},
\quad
c_-(q)=q^2+\frac{qk}{2}.
\]
A fórmula de Duhamel fornece
\[
e^{sD_\gamma^2}u_q
=e^{-sq^2}u_q
+\varepsilon\sum_{\sigma=\pm1}
c_\sigma(q)
\frac{e^{-sq^2}-e^{-s(q+\sigma k)^2}}
{(q+\sigma k)^2-q^2}
u_{q+\sigma k}
+O(\varepsilon^2),
\]
quando o denominador é não nulo. Se \((q+\sigma k)^2=q^2\), o quociente é substituído pelo limite \(s e^{-sq^2}\).

A expressão é uma expansão perturbativa para \(\varepsilon\) pequeno, em domínio periódico com modos compatíveis com a caixa. Ela prevê as primeiras bandas laterais e é o alvo do teste espectral numérico.

**Cuidado dimensional:** para uma métrica espacial genuinamente unidimensional \(ds^2=e^{2\phi(x)}dx^2\), o Laplace–Beltrami seria \(e^{-2\phi}(u''-\phi'u')\), diferente do operador acima. O benchmark desta etapa usa a métrica espacial tridimensional, reduzida a dependência em \(x\) por simetria transversal.

