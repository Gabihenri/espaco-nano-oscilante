# Auditoria dimensional do parâmetro de semigrupo s — Etapa 185

**Estado epistemológico:** identidade dimensional condicional; não é calibração física do modelo cosmológico.

## 1. Convenções numéricas usadas

O experimento usa a coordenada periódica adimensional
\[
x\in[0,2\pi),\qquad
A_x=e^{-3\phi(x)}\partial_x\bigl(e^{\phi(x)}\partial_x\bigr),
\quad \phi(x)=\varepsilon\cos(kx),
\]
e evolui
\[
u(s)=e^{sA_x}u(0).
\]
Como \(x\), \(\phi\), \(k\) e \(A_x\) são adimensionais nesta convenção, o parâmetro \(s\) também é adimensional. Portanto, os valores numéricos de \(s\) usados na CI não são tempos em segundos.

## 2. Conversão condicional para uma equação de difusão física

Suponha, adicionalmente, que o operador seja interpretado como parte de uma equação de difusão
\[
\partial_t u=\kappa\,\Delta_Xu,
\]
onde \(X\) é uma coordenada física, \(\kappa\) tem unidades \(\mathrm{m^2/s}\), e o período físico do domínio é \(L\). A mudança
\[
X=\frac{L}{2\pi}x
\]
implica
\[
\Delta_X=\left(\frac{2\pi}{L}\right)^2\partial_x^2
\]
no caso plano; a mesma escala global multiplica o operador conforme escrito em coordenada \(x\). Assim, a evolução adimensional fica
\[
s=\kappa t\left(\frac{2\pi}{L}\right)^2,
\qquad
t=\frac{sL^2}{4\pi^2\kappa}.
\]
A expressão é dimensionalmente consistente: \(\kappa t/L^2\) é adimensional.

## 3. O que seria necessário para falar em escala nanométrica

Para converter \(s\) em tempo físico, é necessário fixar independentemente:
1. o comprimento físico \(L\) correspondente ao período numérico;
2. o mecanismo físico que produz a equação de difusão e seu coeficiente \(\kappa\);
3. a justificativa de que o operador efetivo é realmente o Laplace–Beltrami considerado, com as mesmas condições de contorno e medida;
4. a faixa de validade da aproximação contínua e da discretização.

Escolher \(L=1\,\mathrm{nm}\) por conveniência não demonstra que o sistema tenha essa escala. Tampouco existe, nesta etapa, um coeficiente \(\kappa\) físico identificado para a métrica oscilante.

## 4. Separação entre três interpretações

- **Demonstrado no experimento:** \(s\) é o parâmetro adimensional do semigrupo numérico \(e^{sA_h}\).
- **Condicional:** se o semigrupo representar difusão física com escala \(L\) e difusividade \(\kappa\), então \(t=sL^2/(4\pi^2\kappa)\).
- **Em aberto:** identificar um processo físico que justifique essa difusão, determinar \(L\) e \(\kappa\), ou interpretar \(s\) como tempo próprio/dinâmico da geometria.

Não se deve identificar automaticamente o fluxo de calor matemático com evolução temporal da métrica, propagação relativística, dinâmica quântica ou backreaction gravitacional. Essas são equações físicas distintas.

## 5. Consequência para o programa de pesquisa

A próxima etapa não deve atribuir números em segundos aos valores atuais de \(s\). Primeiro deve-se derivar, a partir de um modelo físico especificado, qual operador evolui, qual variável é o tempo, e qual escala dimensional multiplica o operador. Só então a calibração SI terá conteúdo físico.

