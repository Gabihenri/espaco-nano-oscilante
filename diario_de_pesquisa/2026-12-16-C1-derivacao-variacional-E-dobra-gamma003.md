# Derivação variacional do coeficiente E da dobra C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** verificador e CI submetidos; homologação pendente.

## Expansão e fórmula

Com \(s=\sqrt{\delta}\) e
\[
x=\Omega-\Omega_c=\pm Cs+Ds^2\pm Es^3+O(s^4),
\]
a condição \(F(\varepsilon_c+s^2,\Omega_c+x)=0\), expandida até ordem \(s^4\), dá
\[
C^2=-\frac{2F_\varepsilon}{F_{\Omega\Omega}},
\qquad
D=-\frac{F_{\varepsilon\Omega}+\frac16F_{\Omega\Omega\Omega}C^2}{F_{\Omega\Omega}},
\]
e
\[
\boxed{
E=-\frac{
\frac12F_{\Omega\Omega}D^2+
F_{\varepsilon\Omega}D+
\frac12F_{\varepsilon\varepsilon}+
\frac12F_{\varepsilon\Omega\Omega}C^2+
\frac12F_{\Omega\Omega\Omega}C^2D+
\frac1{24}F_{\Omega\Omega\Omega\Omega}C^4
}{
F_{\Omega\Omega}C
}.}
\]
Todas as derivadas são avaliadas no ponto crítico.

## Implementação

O verificador integra simultaneamente a matriz fundamental e derivadas mistas \(M_{\varepsilon^i\Omega^j}\) por diferenciação da equação matricial \(M'=A M\), com \(i\leq2\), \(j\leq4\). A contribuição explícita \(e^{-4\pi\gamma/\Omega}\) da função de traço é diferenciada até quarta ordem por recorrência analítica.

Três configurações DOP853 repetem a localização do ponto crítico e calculam \(C,D,E\). O valor \(E_{\rm assint}=0,09525584305972\), obtido no ajuste anterior, é usado como comparação independente.

## Limites

A CI ainda precisa confirmar a implementação e os resíduos. Mesmo aprovada, esta é uma derivação numérica por sensibilidades variacionais, não uma prova intervalar. Não estabelece raio rigoroso de convergência, completude global da fronteira ou compatibilidade cosmológica FLRW.
