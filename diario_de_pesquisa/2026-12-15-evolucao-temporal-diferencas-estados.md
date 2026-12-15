# Evolução temporal das diferenças entre estados quânticos

**Data:** 15/12/2026

Foi iniciado o acompanhamento temporal das diferenças estado–referência no mesmo fundo \(a(\eta)=\eta^2\), agora no intervalo \(1\leq\eta\leq2\). O cálculo integra diretamente a diferença entre os integrandos exatos dos dois estados; os contratermos adiabáticos comuns cancelam.

Foram mantidos \(K_{\max}=20\), \(\Delta k=0.05\), \(k_c=2\), amplitudes \(b=0.1,0.3\) e fases \(0,\pi/2,\pi\). A solução modal de referência é integrada uma vez com saída densa; em cada instante, os seis estados são reconstruídos pela transformação de Bogoliubov.

A conservação que deve ser satisfeita é:
\[
\Delta\rho'+3(2/\eta)(\Delta\rho+\Delta p)=0.
\]
O plano de validação compara malhas temporais encaixadas de 81 e 161 pontos, resíduos relativos de conservação, Wronskiano e valores coincidentes entre malhas.

A conservação da diferença é esperada teoricamente para dois estados de uma mesma teoria no mesmo fundo. O valor científico do teste é auditar a implementação e caracterizar a evolução de \(\Delta\rho,\Delta p\), sem interpretar a razão \(w_\Delta\) isoladamente como energia escura.



**Resultado final:** CI aprovada, [run 49635378878](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49635378878). A derivada analítica dos modos produziu resíduo relativo máximo de conservação \(8.665\times10^{-12}\); o erro máximo do Wronskiano foi \(1.257\times10^{-13}\).

A diferença finita central, mantida como diagnóstico, caiu de \(2.227\times10^{-1}\) (81 pontos) para \(5.566\times10^{-2}\) (161 pontos), mas não foi usada para certificar a conservação. A primeira CI falhou devido a esse estimador numérico insuficiente; a validação foi refeita com derivada analítica, sem afrouxar a identidade.

Para \(b=0.1,\theta=0\), \((\Delta\rho,\Delta p)\) evoluiu de \((2.853006\times10^{-2},-7.973950\times10^{-3})\) em \(\eta=1\), para \((8.648711\times10^{-3},4.146155\times10^{-3})\) em \(\eta=1.2\), \((1.501306\times10^{-4},1.540553\times10^{-3})\) em \(\eta=1.5\), e \((-3.542048\times10^{-5},-1.414752\times10^{-4})\) em \(\eta=2\).

As diferenças diminuem e podem mudar de sinal. A razão \(\Delta p/\Delta\rho\) fica mal condicionada perto de zeros de \(\Delta\rho\); não há evidência de um regime persistente universal semelhante a constante cosmológica. O fundo permanece prescrito, sem retroação.
