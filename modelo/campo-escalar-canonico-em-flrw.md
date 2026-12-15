# Campo escalar canônico em FLRW: dinâmica e energia

**Estado:** modelo de teste convencional. Não é ainda uma hipótese física específica do Espaço Nano-Oscilante.

## 1. Ação e equação de movimento

Considere

\[
S_\chi=-\int d^4x\sqrt{-g}\left[
\frac12g^{\mu\nu}\nabla_\mu\chi\nabla_\nu\chi+V(\chi)
\right].
\]

A variação em relação a \(\chi\) fornece a equação de Klein-Gordon em espaço-tempo curvo:

\[
\Box\chi-V_{,\chi}=0,
\]

ou, com a convenção \((-+++ )\),

\[
\Box\chi\equiv g^{\mu\nu}\nabla_\mu\nabla_\nu\chi.
\]

O tensor energia-momento é

\[
T_{\mu\nu}^{(\chi)}
=\nabla_\mu\chi\nabla_\nu\chi
-g_{\mu\nu}\left[
\frac12g^{\alpha\beta}\nabla_\alpha\chi\nabla_\beta\chi+V(\chi)
\right].
\]

## 2. Equação em FLRW

Para métrica FLRW espacialmente plana em tempo cósmico,

\[
ds^2=-dt^2+a(t)^2d\mathbf x^2,
\qquad H=\frac{\dot a}{a},
\]

a equação do campo é

\[
\ddot\chi+3H\dot\chi
-\frac{1}{a^2}\nabla^2\chi+V_{,\chi}=0.
\]

O termo \(3H\dot\chi\) representa amortecimento associado à expansão. Para campo homogêneo, \(\nabla\chi=0\):

\[
\boxed{\ddot\chi+3H\dot\chi+V_{,\chi}=0.}
\]

## 3. Densidade e pressão

Para campo homogêneo:

\[
\rho_\chi=\frac12\dot\chi^2+V(\chi),
\qquad
p_\chi=\frac12\dot\chi^2-V(\chi).
\]

A conservação local, equivalente à equação de movimento quando o campo está minimamente acoplado, implica

\[
\dot\rho_\chi+3H(\rho_\chi+p_\chi)=0,
\]

ou

\[
\dot\rho_\chi=-3H\dot\chi^2.
\]

Para um potencial não negativo, a densidade homogênea é não negativa. A pressão pode ser negativa quando a energia potencial domina, mas isso não significa que o campo tenha pressão negativa durante todas as fases de sua oscilação.

## 4. Potencial quadrático: oscilação rápida

Escolha de teste:

\[
V(\chi)=\frac12m^2\chi^2.
\]

Se a frequência natural for muito maior que a taxa de expansão, \(m\gg H\), a solução oscila aproximadamente como

\[
\chi(t)\simeq \mathcal A(t)\cos(mt+\theta),
\]

com envelope lentamente variável. Na média sobre muitos ciclos, o teorema do virial para a oscilação harmônica dá

\[
\left\langle\frac12\dot\chi^2\right\rangle
\simeq\langle V\rangle.
\]

Logo,

\[
\langle p_\chi\rangle\simeq0,
\qquad
\langle\rho_\chi\rangle\propto a^{-3}.
\]

Portanto, um campo canônico homogêneo que oscila rapidamente em torno de um mínimo quadrático comporta-se, em média, como matéria não relativística, não como energia escura com pressão negativa persistente.

## 5. Potenciais de potência

Para oscilação homogênea rápida em torno de um mínimo com

\[
V(\chi)=\lambda |\chi|^n,
\]

sob as hipóteses de oscilação coerente, frequência muito maior que \(H\), mínimo estável e média temporal sobre ciclos, obtém-se

\[
\langle w\rangle
=\frac{\langle p\rangle}{\langle\rho\rangle}
=\frac{n-2}{n+2},
\]

e

\[
\langle\rho\rangle\propto a^{-6n/(n+2)}.
\]

Exemplos:
- \(n=2\): \(\langle w\rangle=0\), comportamento de matéria;
- \(n=4\): \(\langle w\rangle=1/3\), comportamento de radiação;
- \(n>0\): essa classe de oscilações rápidas não fornece \(\langle w\rangle\simeq-1\).

O resultado não se aplica automaticamente a campos congelados, potenciais não polinomiais, oscilações não homogêneas, acoplamentos não mínimos ou regimes fora da aproximação de média rápida.

## 6. Gradientes espaciais

Para campo não homogêneo, em um referencial comóvel:

\[
\rho_\chi=
\frac12\dot\chi^2+
\frac{1}{2a^2}(\nabla\chi)^2+V(\chi),
\]

enquanto a pressão isotrópica média contém

\[
p_\chi=
\frac12\dot\chi^2-
\frac{1}{6a^2}(\nabla\chi)^2-V(\chi),
\]

quando se faz média espacial isotrópica dos gradientes. Gradientes não podem ser omitidos se a hipótese propõe estrutura espacial nanométrica.

## 7. Escala de 1 nm: distinção entre comprimentos e frequências

Para uma onda relativística com comprimento de onda físico \(\lambda=1\,\mathrm{nm}\),

\[
f=\frac{c}{\lambda}\simeq2.998\times10^{17}\,\mathrm{Hz},
\]

\[
\omega=2\pi f\simeq1.884\times10^{18}\,\mathrm{s}^{-1},
\]

e a energia correspondente a um quantum é

\[
hf=\frac{hc}{\lambda}\simeq1.24\,\mathrm{keV}.
\]

Isso não determina a massa de um campo escalar sem uma relação de dispersão. Se, em vez disso, 1 nm for definido como o comprimento de onda de Compton reduzido \(\bar\lambda_C=\hbar/(mc)\), então

\[
mc^2=\frac{\hbar c}{\bar\lambda_C}\simeq197\,\mathrm{eV}.
\]

São definições físicas diferentes. Além disso, uma oscilação temporal homogênea com frequência \(m\) não implica, por si só, uma estrutura espacial de comprimento 1 nm. O modelo precisa declarar qual escala está sendo postulada e qual relação de dispersão a conecta à outra.

## 8. Resultado do teste

O campo escalar canônico é matematicamente consistente como modelo de teste, mas sua oscilação rápida em potencial quadrático comporta-se como matéria, não como energia escura. Um campo quase congelado pode ter pressão próxima de \(-\rho\), mas nesse regime não apresenta oscilações rápidas em relação à expansão.

Assim, o modelo mínimo não explica simultaneamente, sem ingredientes adicionais, oscilações rápidas e uma contribuição média do tipo constante cosmológica.

## 9. Pendências

1. Especificar se 1 nm é comprimento espacial, comprimento de Compton ou escala de correlação.
2. Definir a relação de dispersão e o potencial.
3. Incluir perturbações espaciais e calcular estabilidade.
4. Testar acoplamentos e restrições observacionais, se houver motivação física independente.
5. Comparar previsões com modelos já conhecidos de campos escalares cosmológicos.

**Conclusão:** nenhum mecanismo novo ou explicação da energia escura foi demonstrado.
