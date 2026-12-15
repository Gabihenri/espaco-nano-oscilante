# Setor tensorial de perturbações sobre FLRW

**Estado:** derivação padrão usada como primeiro caso de controle; não é uma nova previsão do Espaço Nano-Oscilante.

## 1. Convenções

Usamos assinatura \((-+++)), coordenadas conformes com dimensão de comprimento e unidades \(c=1\) nesta seção. O tempo conforme \(\eta\) é definido por \(d\eta=dt/a(t)\) em unidades naturais; com unidades SI, \(d\eta=c\,dt/a(t)\). Para fundo espacialmente plano,

\[
ds^2=a^2(\eta)\left[-d\eta^2+\delta_{ij}dx^i dx^j\right].
\]

Introduzimos apenas perturbações tensoriais:

\[
ds^2=a^2(\eta)\left[-d\eta^2+(\delta_{ij}+\gamma_{ij})dx^i dx^j\right],
\]

com condições transverso-traceless (TT)

\[
\partial_i\gamma_{ij}=0,\qquad
\delta^{ij}\gamma_{ij}=0,\qquad
\gamma_{0\mu}=0.
\]

A perturbação é pequena, \(|\gamma_{ij}|\ll1\). O setor TT contém os dois graus de liberdade radiativos da gravidade linearizada.

## 2. Equação de evolução

Para relatividade geral, fundo FLRW e ausência de tensão anisotrópica TT da matéria, a equação linear é

\[
\gamma_{ij}''+2\mathcal H\gamma_{ij}'-\nabla^2\gamma_{ij}=0,
\qquad
\mathcal H=\frac{a'}a.
\]

Para um modo de Fourier, com convenção espacial \(e^{i\mathbf k\cdot\mathbf x}\),

\[
\gamma_{k}''+2\mathcal H\gamma_{k}'+k^2\gamma_k=0.
\]

Com uma fonte anisotrópica TT, o lado direito recebe um termo proporcional a \(16\pi G a^2\Pi^{TT}_{ij}\) em unidades \(c=1\); a definição precisa de \(\Pi^{TT}\) e as convenções devem ser mantidas consistentes.

Essa equação descreve ondas gravitacionais cosmológicas convencionais. Logo, uma oscilação métrica de alta frequência, por si só, não distingue o Espaço Nano-Oscilante da relatividade geral conhecida.

## 3. Escala nanométrica

Se o comprimento de onda físico local for

\[
\lambda_{\rm phys}=10^{-9}\,\mathrm m,
\]

a frequência associada a uma onda que se propaga à velocidade \(c\) é

\[
f=\frac c{\lambda_{\rm phys}}
\simeq2.998\times10^{17}\,\mathrm{Hz},
\]

e a frequência angular é \(\omega=2\pi f\simeq1.88\times10^{18}\,\mathrm{s}^{-1}\).

Este cálculo é apenas cinemático: não demonstra que exista uma onda gravitacional nessa escala, nem que o espaço seja um meio material ressonante. Para um modo comóvel, \(\lambda_{\rm phys}=2\pi a/k\).

## 4. Média de alta frequência e backreaction

Quando a escala de variação da onda é muito menor que a escala de curvatura do fundo, pode-se investigar a aproximação de alta frequência de Isaacson. Em forma esquemática, o tensor efetivo médio das ondas gravitacionais é quadrático nas derivadas da perturbação:

\[
t^{\rm GW}_{\mu\nu}
\sim\frac{c^4}{32\pi G}
\left\langle
\bar\nabla_\mu\gamma^{TT}_{\alpha\beta}
\bar\nabla_\nu\gamma_{TT}^{\alpha\beta}
\right\rangle.
\]

O coeficiente e a expressão completa dependem das convenções, gauge e hipóteses da aproximação. O ponto decisivo é estrutural: mesmo quando a média linear de uma oscilação é zero, a média de produtos de derivadas geralmente não é zero. Portanto, a energia efetiva da onda pode produzir backreaction no fundo.

A aproximação exige separação de escalas, uma janela de média que contenha muitas oscilações e seja pequena em comparação com a escala de variação do fundo, além de solução das equações de campo. Não se pode aplicar a expressão sem verificar essas hipóteses.

## 5. Resultado do primeiro teste

- **Compatibilidade formal:** o setor tensorial TT é um setor conhecido de perturbações de FLRW em relatividade geral.
- **Não novidade:** ondas de alta frequência e seu tensor efetivo médio já foram estudados por Isaacson.
- **Problema em aberto para a hipótese:** identificar uma dinâmica, estado ou acoplamento que produza um espectro nanométrico específico e uma assinatura distinta de ondas gravitacionais convencionais.
- **Consequência:** a condição \(\langle\gamma_{ij}\rangle=0\) não basta para preservar exatamente o fundo FLRW; é necessário controlar o tensor efetivo de segunda ordem.

## Referências-base

- Isaacson, R. A. (1968). *Gravitational Radiation in the Limit of High Frequency. I. The Linear Approximation and Geometrical Optics*. Physical Review, 166, 1263–1271. DOI: [10.1103/PhysRev.166.1263](https://doi.org/10.1103/PhysRev.166.1263).
- Isaacson, R. A. (1968). *Gravitational Radiation in the Limit of High Frequency. II. Nonlinear Terms and the Effective Stress Tensor*. Physical Review, 166, 1272–1280. DOI: [10.1103/PhysRev.166.1272](https://doi.org/10.1103/PhysRev.166.1272).
