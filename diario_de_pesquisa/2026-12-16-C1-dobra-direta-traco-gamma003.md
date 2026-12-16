# Teste direto de dobra não degenerada da fronteira C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** HOMOLOGADO numericamente pela CI 49825253192 (job 153518327459, conclusão success).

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

## Resultados homologados pela CI 49825253192

A execução concluiu com sucesso em três configurações DOP853. Os resultados foram:

| Configuração | ε crítico | Ω crítico | F | FΩ | Liouville |
|---|---:|---:|---:|---:|---:|
| 1 | 0,712075729483380 | 0,638124856774670 | −1,665×10⁻¹⁵ | 3,597×10⁻¹⁴ | 3,775×10⁻¹⁵ |
| 2 | 0,712075729483382 | 0,638124856774670 | 0 | −4,441×10⁻¹⁶ | 1,110×10⁻¹⁵ |
| 3 | 0,712075729483382 | 0,638124856774670 | 8,882×10⁻¹⁶ | 2,176×10⁻¹⁴ | 5,551×10⁻¹⁶ |

Valores de não degenerescência: \(F_\varepsilon=-5,651637810475\times10^{-1}\) e \(F_{\Omega\Omega}=3,448523226356\times10^2\). O coeficiente da forma normal é \(C=5,725133012512\times10^{-2}\). O deslocamento máximo das coordenadas críticas entre configurações foi \(2,554\times10^{-15}\).

## Comparação com as fronteiras previamente refinadas

| ε | ε − εc | C observado | Erro relativo |
|---:|---:|---:|---:|
| 0,7120757568125 | 2,732911786×10⁻⁸ | 5,725133049772×10⁻² | 6,508×10⁻⁹ |
| 0,7120757812250 | 5,174161788×10⁻⁸ | 5,725133322450×10⁻² | 5,414×10⁻⁸ |
| 0,7120758056375 | 7,615411779×10⁻⁸ | 5,725133627702×10⁻² | 1,075×10⁻⁷ |
| 0,7120758300500 | 1,005666178×10⁻⁷ | 5,725133935675×10⁻² | 1,612×10⁻⁷ |
| 0,7120758544625 | 1,249791178×10⁻⁷ | 5,725134152262×10⁻² | 1,991×10⁻⁷ |

Erro relativo máximo do coeficiente de largura: \(1,991\times10^{-7}\). A razão de sinal registrada pelo verificador para o termo assimétrico de ordem seguinte foi \(3,277714801096\times10^{-3}\); esse indicador é pequeno, mas não substitui a derivação explícita dos coeficientes de ordem superior.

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

## Conclusão e limites

A CI `49825253192` (job `153518327459`) terminou com `success`; o verificador foi executado no commit `9a3b576dce0a0c83c787c935e365a0732c9bfa33`. Os resíduos de \(F\), \(F_\Omega\) e Liouville, a estabilidade entre três configurações e a concordância do coeficiente com cinco larguras sustentam uma dobra local não degenerada da equação de traço.

A homologação é estritamente numérica e local ao modelo C1 com \(\gamma=0,03\). Não prova completude da fronteira global, exclusão de outras componentes, interpretação cosmológica ou equivalência entre a formulação ADM completa e a ação cúbica. A razão de sinal do termo assimétrico é apenas um diagnóstico; a expansão de ordem superior ainda precisa ser calculada e validada.
