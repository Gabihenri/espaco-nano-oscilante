# Dependência do tensor renormalizado em estados quânticos

**Data:** 15/12/2026

Estudo comparativo sobre o mesmo fundo \(a(\eta)=\eta^2\), com \(m=1\) e avaliação em \(\eta=1.2\). A referência continua sendo o estado de quarta ordem WKB especificado em \(\eta_0=1\). Foram aplicadas transformações de Bogoliubov com
\[
\beta_k=b e^{-(k/2)^2}e^{i\theta},\quad
\alpha_k=\sqrt{1+|\beta_k|^2},
\]
para \(b=0.1,0.3\) e \(\theta=0,\pi/2,\pi\).

O perfil gaussiano garante decaimento rápido da excitação no UV e mantém os mesmos contratermos 0,2,4 para todos os estados. O Wronskiano deve ser preservado e o limite \(b=0\) deve recuperar a referência.

A interpretação é deliberadamente restrita: o teste mede dependência do estado em um esquema fixo. Não prova que o estado WKB4 de tempo finito seja exatamente Hadamard, não deriva os \(\beta_k\) de uma dinâmica nano-oscilante e não inclui retroação.

Resultados quantitativos e validação CI serão acrescentados após a execução do verificador.


**CI aprovada:** [run 49633188912](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49633188912). Para \(b=0.1,0.3\) e fases \(0,\pi/2,\pi\), os valores de \(\rho_{\rm ren}\) e \(p_{\rm ren}\) variaram significativamente, mantendo a mesma geometria e os mesmos contratermos. O erro máximo do Wronskiano foi \(1.299\times10^{-14}\). O caso \(b=0\) recuperou a referência. Para \(b=0.3,\theta=\pi/2\), o resíduo relativo de continuidade caiu de \(2.129\times10^{-5}\) para \(7.749\times10^{-6}\) ao reduzir o passo temporal à metade.

Conclusão: há dependência explícita do estado quântico, incluindo dependência da fase de Bogoliubov. Isso não constitui evidência de produção dinâmica pelo setor nano-oscilante nem uma previsão de energia escura.
