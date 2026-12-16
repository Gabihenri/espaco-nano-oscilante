# Expansão de ordem superior da dobra C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** HOMOLOGADO numericamente pela CI 49828358967 (job 153529336253, conclusão success).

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

## Resultados homologados pela CI 49828358967

O job `higher-order-fold` concluiu com `success`, executando o verificador no commit `25fd1f7ae3010ea5cbe511bf0b73889ab5e760b1`. As três configurações produziram:

| Configuração | ε crítico | Ω crítico | Fεε | FεΩ | FΩΩΩ | C | D |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0,712075729483392 | 0,638124856774669 | −1,308407162060 | 32,51029552543 | −2724,637428655 | 0,05725133012513 | −0,08995695476375 |
| 2 | 0,712075729483388 | 0,638124856774669 | −1,308407162060 | 32,51029552543 | −2724,637428655 | 0,05725133012512 | −0,08995695476375 |
| 3 | 0,712075729483388 | 0,638124856774669 | −1,308407162060 | 32,51029552543 | −2724,637428655 | 0,05725133012513 | −0,08995695476375 |

O resíduo de Liouville máximo foi \(1,110\times10^{-15}\). A dispersão relativa máxima reportada para os coeficientes \(C,D\) foi \(1,077\times10^{-14}\), e o deslocamento máximo das coordenadas críticas entre configurações foi \(3,775\times10^{-15}\).

## Comparação com os centros das cinco janelas

| ε | \(D_{\rm observado}\) | \(D\) previsto | Erro absoluto |
|---:|---:|---:|---:|
| 0,7120757568125 | −0,08995718157612 | −0,08995695476375 | 2,268×10⁻⁷ |
| 0,7120757812250 | −0,08995677086300 | −0,08995695476375 | 1,839×10⁻⁷ |
| 0,7120758056375 | −0,08995882351929 | −0,08995695476375 | 1,869×10⁻⁶ |
| 0,7120758300500 | −0,08995688776071 | −0,08995695476375 | 6,700×10⁻⁸ |
| 0,7120758544625 | −0,08995650684166 | −0,08995695476375 | 4,479×10⁻⁷ |

Erro absoluto máximo: \(1,869\times10^{-6}\). O sinal negativo de \(D\) indica que o centro da janela se desloca para frequências menores quando \(\varepsilon\) cresce acima de \(\varepsilon_c\), na aproximação local considerada.

## Conclusão e limites

A expansão de ordem superior foi homologada numericamente: as sensibilidades variacionais, os coeficientes \(C,D\) e a previsão do deslocamento do centro concordam entre três configurações de integração e com os cinco pares de fronteiras de controle. A assimetria de primeira ordem é pequena em escala absoluta, mas resolvida de forma consistente na amostra.

O teste é local ao modelo C1 com \(\gamma=0,03\), depende de cinco pares de fronteiras amostrados e não certifica a completude global, a ausência de outras componentes, uma interpretação cosmológica ou a equivalência ADM completa versus ação cúbica. A expansão truncada também não fornece, por si só, um intervalo rigoroso de validade.
