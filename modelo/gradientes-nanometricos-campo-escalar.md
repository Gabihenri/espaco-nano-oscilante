# Gradientes nanométricos de um campo escalar: energia e equação de estado

**Estado:** cálculo de referência para um campo escalar canônico em FLRW. A aproximação mantém o fundo FLRW e trata o campo como fonte de teste ou como componente cuja média é isotropizada; não resolve a métrica espacialmente perturbada.

## 1. Equação e tensor energia-momento

Para
\[
S_\chi=-\int d^4x\sqrt{-g}\left[
\frac12(\nabla\chi)^2+V(\chi)
\right],
\]
a equação em FLRW plano e tempo cósmico é
\[
\ddot\chi+3H\dot\chi-a^{-2}\nabla^2\chi+V_{,\chi}=0.
\]

O tensor energia-momento é
\[
T_{\mu\nu}=\partial_\mu\chi\partial_\nu\chi
-g_{\mu\nu}\left[\frac12(\partial\chi)^2+V\right].
\]

Em um referencial comóvel, a densidade local é
\[
\rho_\chi=\frac12\dot\chi^2+
\frac{1}{2a^2}(\nabla\chi)^2+V.
\]

A pressão isotrópica é um terço do traço espacial:
\[
p_\chi=\frac12\dot\chi^2-
\frac{1}{6a^2}(\nabla\chi)^2-V.
\]
Para uma configuração anisotrópica, o tensor de tensões completo também contém tensões direcionais; a expressão acima só representa a pressão média isotrópica.

## 2. Modo harmônico livre

Considere um potencial quadrático \(V=m^2\chi^2/2\) e, em uma região onde a expansão varie pouco durante um período, um modo local
\[
\chi=A\cos(\mathbf k\cdot\mathbf x-\omega t).
\]

Defina o número de onda físico \(k_{\rm phys}=|\mathbf k|/a\). Desprezando a variação lenta do fator de escala em um ciclo, a equação de Klein-Gordon fornece a relação de dispersão
\[
\omega^2=k_{\rm phys}^2+m^2.
\]

Médias sobre muitas fases dão
\[
\langle\dot\chi^2\rangle=\frac12A^2\omega^2,
\quad
\langle a^{-2}(\nabla\chi)^2\rangle
=\frac12A^2k_{\rm phys}^2,
\quad
\langle m^2\chi^2\rangle=\frac12A^2m^2.
\]

Logo,
\[
\langle\rho\rangle
=\frac{A^2}{4}(\omega^2+k_{\rm phys}^2+m^2)
=\frac{A^2}{2}\omega^2,
\]
e a pressão isotrópica média, para uma distribuição de direções ou média angular, é
\[
\langle p\rangle
=\frac{A^2}{4}\left(\omega^2-\frac13k_{\rm phys}^2-m^2\right)
=\frac{A^2}{6}k_{\rm phys}^2.
\]

Portanto,
\[
\boxed{
w_{\rm eff}=\frac{\langle p\rangle}{\langle\rho\rangle}
=\frac{k_{\rm phys}^2}{3(k_{\rm phys}^2+m^2)}
}
\]
para o modo livre relativístico sob as aproximações explicitadas.

Uma onda plana isolada não é isotrópica: sua tensão espacial é direcional. A equação de estado de fluido acima requer média angular, um conjunto isotrópico de modos ou uma hipótese de isotropização. Sem isso, deve-se manter o tensor de tensões completo.

## 3. Limites físicos

- Regime relativístico, \(k_{\rm phys}\gg m\): \(w_{\rm eff}\to1/3\), comportamento semelhante a radiação.
- Regime não relativístico, \(k_{\rm phys}\ll m\): \(w_{\rm eff}\simeq k_{\rm phys}^2/(3m^2)\to0\), comportamento semelhante a matéria fria.
- Energia escalar potencial-dominada e quase homogênea: pode ocorrer \(w\simeq-1\), mas esse limite não descreve um modo espacial rápido com gradientes dominantes.

Assim, gradientes de um campo canônico livre não produzem pressão média negativa. Eles elevam a pressão isotrópica.

## 4. Aplicação ilustrativa à escala de 1 nm

Se \(\lambda_{\rm phys}=1\,\mathrm{nm}\), o momento físico associado é
\[
p_{\rm phys}=\hbar k_{\rm phys}=\frac{h}{\lambda}
\simeq1.240\,\mathrm{keV}/c.
\]

Se, apenas como escolha de teste, também fixarmos o comprimento de Compton reduzido \(\hbar/(mc)=1\,\mathrm{nm}\), então
\[
mc^2\simeq197.3\,\mathrm{eV}.
\]

A relação de dispersão fornece
\[
w_{\rm eff}
=\frac{p_{\rm phys}^2}
{3[p_{\rm phys}^2+(mc^2)^2]}
\simeq0.325.
\]

O valor fica próximo de \(1/3\): o modo se comporta aproximadamente como radiação, não como energia escura. Esta estimativa combina duas hipóteses de escala independentes; não é uma previsão do projeto. Se a massa for diferente, o valor de \(w\) muda.

## 5. Evolução cosmológica da escala

Para um modo com número de onda comóvel fixo,
\[
k_{\rm phys}(t)=\frac{k}{a(t)},
\qquad
\lambda_{\rm phys}(t)=\frac{2\pi a(t)}{k}.
\]

Portanto, um comprimento físico de 1 nm não permanece constante durante a expansão se corresponder a um modo comóvel fixo. A escala nanométrica precisa ser definida como:
- comprimento físico em uma época especificada;
- comprimento comóvel;
- comprimento de Compton;
- escala de correlação ou de coerência.

Essas opções não são intercambiáveis.

## 6. Limites e próxima análise

Este cálculo usa uma métrica FLRW de fundo e não resolve a resposta gravitacional local aos gradientes. Se a energia do campo for relevante, será necessário resolver conjuntamente as equações de Einstein e Klein-Gordon, incluindo perturbações métricas, condições de contorno e possíveis anisotropias.

**Resultado do teste:** no modelo canônico livre, modos espaciais nanométricos isotropizados têm equação de estado entre zero e um terço. O mecanismo de gradiente, sozinho, não explica energia escura.

**Não demonstrado:** que o espaço-tempo possua oscilações nanométricas, que haja um campo escalar associado ou que exista um mecanismo de cancelamento gravitacional.
