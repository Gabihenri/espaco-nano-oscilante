# Sistema acoplado Einstein–Klein-Gordon com campo inhomogêneo

**Estado:** equações locais exatas para campo escalar canônico minimamente acoplado; análise de simetria e limitações da média. Não é uma solução completa com estrutura nanométrica.

## 1. Sistema de campo

Adotamos assinatura \((-+++ )\), \(c=1\), constante cosmológica separada \(\Lambda\) e ação gravitacional mais campo escalar:

\[
S=\frac{1}{16\pi G}\int d^4x\sqrt{-g}(R-2\Lambda)
-\int d^4x\sqrt{-g}\left[
\frac12g^{\mu\nu}\partial_\mu\chi\partial_\nu\chi+V(\chi)
\right]+S_m.
\]

As equações locais são

\[
G_{\mu\nu}+\Lambda g_{\mu\nu}
=8\pi G(T_{\mu\nu}^{(\chi)}+T_{\mu\nu}^{(m)}),
\]

\[
\Box\chi-V_{,\chi}=0,
\]

com

\[
T_{\mu\nu}^{(\chi)}
=\partial_\mu\chi\partial_\nu\chi
-g_{\mu\nu}\left[
\frac12(\partial\chi)^2+V(\chi)
\right].
\]

A identidade de Bianchi e a equação de Klein-Gordon implicam \(\nabla_\mu T^{\mu\nu}_{(\chi)}=0\). Se houver interação com outra matéria, os tensores individuais podem trocar energia-momento, mas o tensor total deve ser conservado.

## 2. O que os gradientes fazem à simetria FLRW

Sobre a métrica FLRW plana, em coordenadas comóveis, as componentes relevantes do tensor do campo são

\[
T_{0i}=\dot\chi\,\partial_i\chi,
\]

\[
T^i{}_j\supset
\frac{1}{a^2}\partial^i\chi\partial_j\chi.
\]

A parte sem traço da tensão espacial é

\[
\Pi^i{}_j=
\frac{1}{a^2}
\left[
\partial^i\chi\partial_j\chi
-\frac13\delta^i{}_j(\nabla\chi)^2
\right].
\]

Uma geometria FLRW exata exige fonte homogênea, sem fluxo de momento comóvel e com tensão espacial isotrópica. Um campo espacialmente variável genérico não satisfaz essas condições ponto a ponto.

Para um modo plano que varia apenas na direção \(x\), \(\partial_x\chi\ne0\) e \(\partial_y\chi=\partial_z\chi=0\). Então \(\Pi^i{}_j\ne0\): há tensão anisotrópica. A geometria correspondente não pode ser exatamente FLRW; uma métrica com anisotropia ou dependência espacial precisa ser considerada.

## 3. Exemplo local: modo harmônico

Em uma região pequena, desprezando a variação de \(a(t)\) durante um ciclo, considere

\[
\chi=A\cos(kx-\omega t),
\qquad \omega^2=k_{\rm phys}^2+m^2.
\]

O campo possui fluxo local

\[
T_{0x}=\dot\chi\,\partial_x\chi,
\]

que oscila no espaço e no tempo, e tensão anisotrópica proporcional a

\[
\frac{k_{\rm phys}^2A^2}{a^0}
\sin^2(kx-\omega t)
\]

na componente direcional, com o fator de escala já representado pelo número de onda físico. A forma exata das componentes depende da posição e fase. O ponto essencial é que a fonte não é isotrópica ponto a ponto.

Uma média sobre fases pode anular o fluxo médio e tornar o tensor médio isotrópico se houver uma distribuição isotrópica de direções. Isso não torna a fonte local exatamente homogênea nem prova que a métrica média obedeça às equações FLRW sem correções.

## 4. Média isotrópica não é solução local

Para um conjunto estatístico isotrópico de modos, pode ocorrer

\[
\langle\partial_i\chi\partial_j\chi\rangle
=\frac13\delta_{ij}
\langle(\nabla\chi)^2\rangle.
\]

Também pode ocorrer \(\langle\dot\chi\partial_i\chi\rangle=0\) por simetria de fases e direções. Essas relações caracterizam médias estatísticas, não identidades locais.

Em relatividade geral, em geral,

\[
\langle G_{\mu\nu}[g]\rangle
\ne G_{\mu\nu}[\langle g\rangle].
\]

A média, a inversão da métrica e a construção da curvatura não comutam. Termos quadráticos de flutuação e a prescrição de média produzem correções de backreaction. Por isso não é legítimo substituir diretamente \(T_{\mu\nu}(x)\) por \(\langle T_{\mu\nu}\rangle\) e declarar obtida uma solução FLRW exata.

## 5. Critério de consistência para o Espaço Nano-Oscilante

Um modelo candidato deve demonstrar, em ordem:

1. uma solução local de Einstein–Klein-Gordon, com condições iniciais e de contorno especificadas;
2. controle de fluxo de momento e tensão anisotrópica;
3. estabilidade contra perturbações;
4. uma prescrição geométrica de média bem definida;
5. equações efetivas para a geometria em escalas maiores, incluindo termos de backreaction;
6. compatibilidade dessas equações com observáveis cosmológicos.

Se a isotropia surgir apenas após média estatística, o modelo deve quantificar flutuações residuais e correções de segunda ordem. Se exigir cancelamento ponto a ponto, deve exibir a configuração que o realiza sem tornar o campo trivial.

## 6. Resultado desta etapa

- **Exato:** um campo escalar canônico inhomogêneo possui fluxo e tensão anisotrópica em geral.
- **Exato:** um modo plano isolado não é fonte FLRW perfeita.
- **Possível sob hipóteses estatísticas:** um conjunto isotrópico de modos pode ter tensor energia-momento médio isotrópico.
- **Não demonstrado:** que a média satisfaça as equações de Friedmann sem backreaction.
- **Não demonstrado:** uma solução estável com estrutura física de 1 nm.

A hipótese precisa avançar de uma oscilação prescrita sobre FLRW para uma solução acoplada, ou então justificar quantitativamente uma aproximação de média controlada.
