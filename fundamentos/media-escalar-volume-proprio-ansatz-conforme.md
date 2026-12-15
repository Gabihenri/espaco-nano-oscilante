# Média geométrica escalar no ansatz conforme periódico

**Data:** 15/12/2026  
**Natureza:** estudo de fundamentos; continuação do cálculo controlado, sem numeração no pipeline da Etapa 178.  
**Convenções:** assinatura \((-+++ )\), \(c=1\), coordenadas \((t,x,y,z)\).

## 1. Objetivo e regra de média

No ansatz
\[
g_{\mu\nu}=e^{2\phi(x)}\eta_{\mu\nu},\qquad
\phi(x)=\varepsilon\cos(kx),
\]
a média aritmética das componentes de \(G_{\mu\nu}\) em coordenadas fixas não é uma média tensorial covariante. Para evitar essa identificação indevida, restringimos este teste a **escalares geométricos** e definimos uma média espacial ponderada pelo volume próprio da hipersuperfície \(t=\mathrm{const}\).

A métrica espacial induzida e seu elemento de volume são
\[
\gamma_{ij}=e^{2\phi}\delta_{ij},\qquad
dV_\gamma=e^{3\phi}\,dx\,dy\,dz.
\]
Para um escalar \(S(x)\), por período \(L=2\pi/k\), definimos
\[
\langle S\rangle_\gamma=
\frac{\int_0^L S(x)e^{3\phi(x)}\,dx}
{\int_0^L e^{3\phi(x)}\,dx}.
\]
As integrais em \(y,z\) cancelam no quociente. Essa definição é uma média escalar geométrica nesta foliação específica; não define uma média de tensores nem é independente da escolha de foliação.

## 2. Escalares locais

Do tensor de Einstein obtido no estudo anterior, com a mesma convenção de curvatura, seguem
\[
R=6k^2e^{-2\phi}
\left(\varepsilon\cos(kx)-\varepsilon^2\sin^2(kx)\right),
\]
e, para o observador estático unitário
\[
u^\mu=e^{-\phi}\delta^\mu_0,\qquad
g_{\mu\nu}u^\mu u^\nu=-1,
\]
a contração escalar é
\[
G_{\mu\nu}u^\mu u^\nu
=\varepsilon k^2e^{-2\phi}
\left(2\cos(kx)-\varepsilon\sin^2(kx)\right).
\]

## 3. Média ponderada da curvatura escalar

Ao multiplicar \(R\) pela medida espacial, o integrando relevante fica
\[
R e^{3\phi}=6k^2e^{\phi}
\left(\varepsilon\cos(kx)-\varepsilon^2\sin^2(kx)\right).
\]
Mas
\[
\frac{d}{dx}\left[\sin(kx)e^{\varepsilon\cos(kx)}\right]
=k e^{\varepsilon\cos(kx)}
\left(\cos(kx)-\varepsilon\sin^2(kx)\right).
\]
Logo o integrando é uma derivada periódica (multiplicada por constante), e sua integral em um período é exatamente zero:
\[
\boxed{\langle R\rangle_\gamma=0.}
\]
O resultado é exato para todo \(\varepsilon\) real e \(k\ne0\), não apenas até segunda ordem. A curvatura escalar local não é identicamente nula; o cancelamento ocorre somente na média definida acima.

## 4. Média da contração de Einstein com o observador

Analogamente,
\[
\langle G_{\mu\nu}u^\mu u^\nu\rangle_\gamma
=\varepsilon k^2
\frac{\int_0^{2\pi}e^{\varepsilon\cos\theta}
(2\cos\theta-\varepsilon\sin^2\theta)\,d\theta}
{\int_0^{2\pi}e^{3\varepsilon\cos\theta}\,d\theta}.
\]
Usando as funções de Bessel modificadas \(I_n\) e a identidade
\[
\int_0^{2\pi}e^{a\cos\theta}\cos(n\theta)\,d\theta
=2\pi I_n(a),
\]
bem como \(I_0(\varepsilon)-I_2(\varepsilon)
=2I_1(\varepsilon)/\varepsilon\), obtemos
\[
\boxed{
\langle G_{\mu\nu}u^\mu u^\nu\rangle_\gamma
=\varepsilon k^2
\frac{I_1(\varepsilon)}{I_0(3\varepsilon)}.
}
\]
Para \(\varepsilon\) real, \(I_0(3\varepsilon)>0\) e \(\varepsilon I_1(\varepsilon)\geq0\), com desigualdade estrita se \(\varepsilon\ne0\). No regime de pequena amplitude,
\[
\langle G_{\mu\nu}u^\mu u^\nu\rangle_\gamma
=\frac{\varepsilon^2 k^2}{2}
+O(\varepsilon^4).
\]
Se as equações usuais de Einstein forem impostas, essa contração corresponde a \(8\pi G_N\) vezes a densidade de energia medida por \(u^\mu\). Isso **não** prova que exista uma fonte microscópica física admissível para o ansatz.

## 5. Interpretação e limites

- **Demonstrado para este ansatz e esta regra de média:** a média espacial ponderada por volume próprio de \(R\) é zero exatamente.
- **Demonstrado para o observador escolhido:** a média ponderada de \(G_{\mu\nu}u^\mu u^\nu\) é não negativa e, para amplitude não nula, positiva.
- **Não demonstrado:** uma média tensorial covariante, uma fonte material admissível, estabilidade, propagação, compatibilidade com FLRW ou qualquer efeito cosmológico.
- A média depende da foliação \(t=\mathrm{const}\) e da congruência de observadores especificada. Não deve ser promovida a grandeza universal.
- O ansatz continua estático e espacialmente modulado; não é solução de vácuo porque \(G_{\mu\nu}\ne0\).

A diferença entre \(\langle R\rangle_\gamma\) e \(\langle G_{\mu\nu}u^\mu u^\nu\rangle_\gamma\) não é contradição: são escalares distintos. O traço de \(G_{\mu\nu}\) envolve a métrica e não pode ser trocado por uma média de sua contração com um único observador.

## 6. Próximo teste

O próximo passo físico, ainda sem alegação cosmológica, é substituir \(\phi(x)\) por uma perturbação dependente do tempo, declarar a foliação e os observadores, calcular as restrições e verificar se existe uma fonte compatível com as equações de campo. Só depois caberá discutir uma aproximação homogênea ou FLRW.

Este estudo é independente da integração DAG da Etapa 178 e não a valida nem destrava a Etapa 179.
