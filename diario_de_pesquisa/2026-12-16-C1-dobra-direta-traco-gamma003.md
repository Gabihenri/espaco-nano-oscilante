# Teste direto de dobra não degenerada da fronteira C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** verificador e workflow registrados; homologação depende da CI.

## Pergunta

As duas fronteiras antiperiódicas próximas podem terminar em um ponto de dobra comum? A evidência anterior baseada em inclinações crescentes sugeriu essa hipótese, mas não a demonstrou. O teste atual resolve diretamente
\[
F(\varepsilon,\Omega)=0,\qquad F_\Omega(\varepsilon,\Omega)=0,
\]
e avalia as condições de não degenerescência
\[
F_\varepsilon\ne0,\qquad F_{\Omega\Omega}\ne0.
\]

## Formulação com fase fixa

Para a equação amortecida
\[
q''+2\gamma q'+[1+\varepsilon\cos(\Omega t)]q=0,
\qquad \gamma=0,03,
\]
introduzimos \(\tau=\Omega t\). O sistema de primeira ordem passa a ser
\[
\frac{dX}{d\tau}=A(\tau,\varepsilon,\Omega)X,\qquad
A=\frac1\Omega
\begin{pmatrix}
0&1\\
-(1+\varepsilon\cos\tau)&-2\gamma
\end{pmatrix},
\quad 0\le\tau\le2\pi.
\]
O intervalo de integração é fixo. Integram-se simultaneamente a matriz fundamental \(M\), as sensibilidades \(M_\varepsilon\), \(M_\Omega\) e \(M_{\Omega\Omega}\), pelas equações variacionais obtidas por diferenciação da EDO matricial. A função escalar é
\[
F=\operatorname{tr}M+1+e^{-4\pi\gamma/\Omega}.
\]
Assim, \(F_\Omega\) e \(F_{\Omega\Omega}\) são avaliados por sensibilidades variacionais, não por diferenças finitas.

## Ponto inicial exploratório

A busca numérica preliminar, usada apenas como chute inicial, indicou
\[
(\varepsilon_c,\Omega_c)\approx
(0,7120757294834,\;0,6381248567747).
\]
Esses números não são considerados homologados até a conclusão da CI.

## Protocolo de verificação

O verificador `verificadores/C1_dobra_direta_traco_gamma003.py`:
1. resolve simultaneamente \(F=0\) e \(F_\Omega=0\);
2. calcula \(F_\varepsilon\), \(F_{\Omega\Omega}\) e o resíduo de Liouville;
3. repete a solução em três configurações DOP853, com tolerâncias e passos máximos distintos;
4. exige estabilidade do ponto crítico, \(F_\varepsilon\) e \(F_{\Omega\Omega}\) não degenerados e \(-2F_\varepsilon/F_{\Omega\Omega}>0\);
5. testa o coeficiente da forma normal
\[
\Omega_\pm-\Omega_c\sim
\pm C\sqrt{\varepsilon-\varepsilon_c},\qquad
C=\sqrt{-\frac{2F_\varepsilon}{F_{\Omega\Omega}}},
\]
contra as larguras de cinco pares de fronteiras previamente refinados.

## Critérios de interpretação

A aprovação sustenta uma dobra local não degenerada da equação de traço no modelo C1 e a concordância da forma normal com as cinco larguras amostradas. Não prova que toda a fronteira global tenha essa estrutura, não exclui outras componentes e não estabelece interpretação física cosmológica. O teste também não resolve a equivalência entre a formulação ADM completa e a ação cúbica.

## Estado da execução

O verificador e o workflow foram registrados na branch `main`. A conclusão permanece pendente até a CI terminar e seus logs serem inspecionados. Nenhuma homologação será declarada antes disso.
