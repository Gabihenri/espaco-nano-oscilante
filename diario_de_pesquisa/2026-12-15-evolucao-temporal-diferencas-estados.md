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

