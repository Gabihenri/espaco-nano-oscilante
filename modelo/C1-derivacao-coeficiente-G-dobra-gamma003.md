# Derivação formal do coeficiente G da dobra C1 (γ = 0,03)

## Objetivo e convenções

Considere a função de neutralidade por traço
\[
F(\varepsilon,\Omega)=\operatorname{tr}M_q(T;\varepsilon,\Omega)+1+e^{-2\gamma T},
\qquad T=\frac{2\pi}{\Omega},
\]
e o ponto crítico \((\varepsilon_c,\Omega_c)\), onde \(F=F_\Omega=0\), com \(F_\varepsilon\ne0\) e \(F_{\Omega\Omega}\ne0\).

Defina \(\delta=\varepsilon-\varepsilon_c\), \(s=\sqrt\delta\) e \(x=\Omega-\Omega_c\). A expansão dos dois ramos é escrita como
\[
x_\sigma=\sigma Cs+Ds^2+\sigma Es^3+Gs^4+O(s^5),
\qquad \sigma\in\{-1,+1\}.
\]
Todos os derivados de \(F\) abaixo são avaliados no ponto crítico.

## Derivação pelo coeficiente de \(s^5\)

Expanda \(F(\varepsilon_c+s^2,\Omega_c+x)\) em série de Taylor multivariável. O coeficiente de \(s^5\), após inserir a forma dos ramos, é
\[
\begin{aligned}
0={}&F_{\Omega\Omega}(aG+DE)
+\frac{F_{\Omega\Omega\Omega}}{2}(a^2E+aD^2)
+\frac{F_{\Omega^4}}{6}a^3D
+\frac{F_{\Omega^5}}{120}a^5\\
&+F_{\varepsilon\Omega}E
+F_{\varepsilon\Omega\Omega}aD
+\frac{F_{\varepsilon\Omega^3}}{6}a^3
+\frac{F_{\varepsilon^2\Omega}}{2}a,
\end{aligned}
\]
onde \(a=\sigma C\). Como os termos restantes são todos proporcionais a \(\sigma\), a solução para \(G\) é a mesma nos dois ramos:
\[
\boxed{
G=-\frac{
F_{\Omega\Omega}DE
+\frac12F_{\Omega\Omega\Omega}(C^2E+CD^2)
+\frac16F_{\Omega^4}C^3D
+\frac1{120}F_{\Omega^5}C^5
+F_{\varepsilon\Omega}E
+F_{\varepsilon\Omega\Omega}CD
+\frac16F_{\varepsilon\Omega^3}C^3
+\frac12F_{\varepsilon^2\Omega}C
}{
F_{\Omega\Omega}C
}.
}
\]

A expressão usa derivadas até quinta ordem em \(\Omega\), e derivadas mistas \(F_{\varepsilon\Omega^3}\) e \(F_{\varepsilon^2\Omega}\). A fórmula é uma identidade formal de Taylor sob a hipótese de regularidade necessária; ainda não fornece um valor numérico para \(G\).

## Validação simbólica e próximos passos

O verificador associado reconstrói a expansão multivariável formal, extrai o coeficiente de \(s^5\), resolve-o para \(G\) e compara com a expressão em caixa, para ambos os sinais \(\sigma\).

Depois dessa validação algébrica, o trabalho numérico deverá integrar sensibilidades variacionais suficientes para obter \(F_{\Omega^5}\), \(F_{\varepsilon\Omega^3}\) e \(F_{\varepsilon^2\Omega}\), além dos derivados já conhecidos. A implementação deverá ser testada em configurações de precisão distintas e comparada com raízes diretas.

**Limite:** esta derivação trata somente da forma local da dobra C1 no oscilador amortecido. Não demonstra raio de convergência, completude global da fronteira, compatibilidade FLRW ou equivalência ADM completa versus ação cúbica.
