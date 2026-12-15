# Triplo modo ortogonal: teste de isotropia local e estatística

**Estado:** cálculo analítico para um ansatz explícito. O ansatz oscilatório é aproximado em regime local/WKB; não constitui solução cosmológica completa.

## 1. Ansatz de três campos

Considere três campos escalares canônicos de mesma massa, com potencial
\[
V(\chi^a)=\frac12m^2(\chi^a)^2,\qquad a=1,2,3,
\]
e configuração local
\[
\chi^1=A\cos(kx-\omega t+\alpha_1),\quad
\chi^2=A\cos(ky-\omega t+\alpha_2),\quad
\chi^3=A\cos(kz-\omega t+\alpha_3),
\]
com \(\omega^2=k_{\rm phys}^2+m^2\) em uma região onde a expansão pode ser desprezada durante um ciclo. Em FLRW, um modo comóvel fixo tem \(k_{\rm phys}=k/a\), e a expressão é uma aproximação WKB quando \(\omega\gg H\).

## 2. Tensor espacial de gradientes

A soma dos produtos de gradientes é diagonal:
\[
\sum_{a=1}^3\partial_i\chi^a\partial_j\chi^a
=A^2k^2\,\mathrm{diag}\!\left(
\sin^2(kx-\omega t+\alpha_1),
\sin^2(ky-\omega t+\alpha_2),
\sin^2(kz-\omega t+\alpha_3)
\right).
\]
Cada componente diagonal depende de uma fase espacial-temporal diferente. Em um ponto genérico, as três entradas não são iguais.

As três entradas diagonais não são iguais em um ponto genérico. Portanto, a tensão anisotrópica não desaparece localmente. A simetria entre os eixos não basta para produzir FLRW exato.

## 3. Média espacial e temporal

Se a média cobrir muitos comprimentos de onda em cada direção e muitos períodos, com fases independentes ou uniformemente distribuídas,
\[
\langle\sin^2(kx_i+\alpha_i)\rangle=\frac12,
\qquad
\langle\sin^2(\omega t-\alpha_i)\rangle=\frac12.
\]
Assim, cada componente diagonal do tensor médio de gradientes tem o mesmo valor e os termos fora da diagonal são nulos:
\[
\left\langle\sum_a\partial_i\chi^a\partial_j\chi^a\right\rangle
\propto\delta_{ij}.
\]
O fluxo médio também pode desaparecer por média de fase:
\[
\left\langle\sum_a\dot\chi^a\partial_i\chi^a\right\rangle=0.
\]

Isso demonstra isotropia do tensor médio sob a prescrição de média adotada, não isotropia local. Também não resolve a métrica perturbada nem os termos de backreaction.

## 4. Comparação com um triplo gradiente constante

Considere separadamente três campos sem potencial:
\[
\chi^1=qx,\quad\chi^2=qy,\quad\chi^3=qz.
\]
Em FLRW plano, a soma dos tensores canônicos é homogênea e isotrópica:
\[
\rho=\frac{3q^2}{2a^2},\qquad
p=-\frac{q^2}{2a^2},\qquad w=-\frac13.
\]
Os campos dependem das coordenadas, mas o tensor total respeita as simetrias do fundo. É uma solução exata para as equações de Klein-Gordon sobre o fundo FLRW; para ser solução gravitacional completa, o fator de escala deve também satisfazer as equações de Friedmann com essa fonte e quaisquer outros componentes.

Esse caso não é oscilatório, não seleciona uma escala nanométrica e não gera aceleração cósmica. Serve como controle: isotropia exata pode surgir de um multiplete de campos com gradientes alinhados em direções ortogonais.

## 5. Resultado

- O triplo de ondas ortogonais tem anisotropia local em pontos genéricos.
- Uma média espacial/temporal simétrica pode tornar o tensor médio isotrópico.
- O triplo de gradientes constantes é um exemplo distinto de tensor total exatamente homogêneo e isotrópico.
- Nenhum desses resultados prova que o ansatz oscilatório gere uma solução Einstein–Klein-Gordon estável com escala de 1 nm.

## 6. Próximo teste

Calcular explicitamente as componentes médias de energia, pressão e tensão anisotrópica para o triplo oscilatório, mantendo a dependência temporal de \(a(t)\), e então estimar a amplitude das perturbações métricas induzidas. A média deve ser definida antes de qualquer comparação com FLRW.


## Correção posterior — fluxo das ondas viajantes

A média temporal/espacial de fase de uma onda viajante não anula seu fluxo de momento. Para \(\chi=A\cos(kx-\omega t)\), \(\langle T_{0x}\rangle=-A^2\omega k/2\). Portanto, a afirmação de que a média de fases poderia por si só zerar esse fluxo era incompleta. O cancelamento exige população balanceada de sentidos de propagação ou um ansatz estacionário. Ver etapa 9 do diário.
