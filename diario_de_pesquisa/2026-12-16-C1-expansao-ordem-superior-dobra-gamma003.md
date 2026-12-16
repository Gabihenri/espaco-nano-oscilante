# Expansão de ordem superior da dobra C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** verificador e workflow registrados; homologação pendente da CI.

## Motivação

A etapa anterior homologou uma dobra local não degenerada e o coeficiente dominante
\[
C=\sqrt{-2F_\varepsilon/F_{\Omega\Omega}}.
\]
O passo seguinte é quantificar a assimetria entre os dois ramos, em vez de assumir que o centro da janela coincide com \(\Omega_c\).

## Expansão local

Escrevendo \(\delta=\varepsilon-\varepsilon_c\) e
\(x=\Omega-\Omega_c\), a expansão de Taylor de \(F=0\), com
\(F=F_\Omega=0\) no ponto crítico, permite a forma
\[
x_\pm=\pm C\sqrt{\delta}+D\delta+O(\delta^{3/2}),
\]
onde
\[
C^2=-\frac{2F_\varepsilon}{F_{\Omega\Omega}},
\qquad
D=-\frac{F_{\varepsilon\Omega}
+\frac16F_{\Omega\Omega\Omega}C^2}
{F_{\Omega\Omega}}.
\]
O termo \(D\delta\) desloca o centro dos dois ramos; portanto, é o primeiro termo que mede a assimetria local.

## Sensibilidades variacionais

O verificador integra a matriz fundamental e as sensibilidades
\[
M_{\varepsilon\varepsilon},\quad
M_{\varepsilon\Omega},\quad
M_{\Omega\Omega\Omega}
\]
por diferenciação das equações matriciais. Assim, \(F_{\varepsilon\varepsilon}\),
\(F_{\varepsilon\Omega}\) e \(F_{\Omega\Omega\Omega}\) não são estimados por diferenças finitas. A função de traço permanece
\[
F=\operatorname{tr}M+1+e^{-4\pi\gamma/\Omega}.
\]

## Protocolo

Arquivo: `verificadores/C1_expansao_ordem_superior_dobra_gamma003.py`.  
Workflow: `.github/workflows/C1-expansao-ordem-superior-dobra-gamma003.yml`.

O teste:
1. resolve novamente \(F=F_\Omega=0\) em três configurações DOP853;
2. calcula as derivadas de ordem superior e os coeficientes \(C,D\);
3. exige estabilidade do ponto crítico e dos coeficientes entre configurações;
4. compara \(D\) com o deslocamento dos pontos médios de cinco pares de fronteiras previamente refinados.

## Resultado exploratório local — não homologado

Uma execução exploratória preliminar indicou
\[
F_{\varepsilon\varepsilon}\approx-1,30840716206,\quad
F_{\varepsilon\Omega}\approx32,5102955254,\quad
F_{\Omega\Omega\Omega}\approx-2724,63742866,
\]
\[
C\approx0,0572513301251,\qquad D\approx-0,0899569547637.
\]
Os cinco valores observados de \(((\Omega_-+\Omega_+)/2-\Omega_c)/\delta\)
ficaram próximos de \(D\), com discrepância absoluta exploratória máxima da ordem
de \(1,9\times10^{-6}\). Estes números servem apenas para orientar a auditoria;
a homologação depende dos logs da CI.

## Limites

O teste é local ao modelo C1 com \(\gamma=0,03\), depende de cinco pares de fronteiras amostrados e não certifica a completude global, a ausência de outras componentes, uma interpretação cosmológica ou a equivalência ADM completa versus ação cúbica. A expansão truncada também não fornece, por si só, um intervalo rigoroso de validade.
