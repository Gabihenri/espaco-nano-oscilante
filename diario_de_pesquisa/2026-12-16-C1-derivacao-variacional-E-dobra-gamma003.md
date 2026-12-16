# Derivação variacional do coeficiente E da dobra C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** homologado numericamente; CI 49837163057 aprovada (job 153560597908).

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


## Resultado homologado — CI 49837163057

O job executou o verificador no commit `2c8fabc08f2ccb772902f425a440ab244a3acdfd` e concluiu com sucesso.

| Configuração | ε crítico | Ω crítico | C | D | E variacional | Erro de Liouville |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0,712075729483376 | 0,638124856774670 | 0,05725133012512 | −0,08995695476375 | 0,09524954217961 | 9,992×10⁻¹⁶ |
| 2 | 0,712075729483376 | 0,638124856774670 | 0,05725133012512 | −0,08995695476375 | 0,09524954217961 | 3,109×10⁻¹⁵ |
| 3 | 0,712075729483395 | 0,638124856774669 | 0,05725133012513 | −0,08995695476375 | 0,09524954217961 | 2,665×10⁻¹⁵ |

Resumo do verificador: deriva máxima do ponto crítico = 1,887379×10⁻¹⁴; deriva relativa máxima dos coeficientes = 6,727952×10⁻¹⁴; diferença relativa entre E variacional (0,09524954217961) e a estimativa assintótica independente (0,09525584305972) = 6,614691×10⁻⁵; erro máximo de Liouville = 3,108624×10⁻¹⁵.

A concordância com o ajuste assintótico anterior valida numericamente a expressão de E por sensibilidades variacionais independentes. A expansão local fica
\[
\Omega_\pm(\delta)=\Omega_c\pm C\delta^{1/2}+D\delta\pm E\delta^{3/2}+O(\delta^2).
\]

## Interpretação e limites

O coeficiente E deixa de ser apenas empírico: foi calculado a partir de derivadas mistas da função de traço até quarta ordem, com integração variacional e controles de Liouville e estabilidade entre configurações. A concordância é numérica, não uma prova intervalar. Não determina raio rigoroso de convergência, completude global da fronteira ou compatibilidade cosmológica FLRW. A equivalência ADM completa versus ação cúbica permanece em aberto.
