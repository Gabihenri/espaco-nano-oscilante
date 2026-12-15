# Dependência geométrica das diferenças entre estados quânticos em FLRW

## Objetivo

Investigar se as diferenças entre estados quânticos calculadas anteriormente são específicas do fundo \(a(\eta)=\eta^2\), ou se mudam quando alteramos a história de expansão. Mantemos o mesmo campo escalar livre, massivo e minimamente acoplado e comparamos uma família controlada de fundos planos:
\[
a(\eta)=\eta^p,\qquad p\in\{2,\;2.5,\;3\},\quad 1\leq\eta\leq2,
\]
com \(m=1\), de modo que \(a(1)=1\) em todos os casos.

## Equação dos modos e dados iniciais

Para \(v_k=a\varphi_k\):
\[
v_k''+\left[k^2+m^2a^2-\frac{a''}{a}\right]v_k=0,
\]
e, para \(a=\eta^p\),
\[
v_k''+\left[k^2+m^2\eta^{2p}-\frac{p(p-1)}{\eta^2}\right]v_k=0.
\]
Cada geometria recebe seu próprio estado de referência WKB de quarta ordem, calculado no mesmo instante inicial \(\eta_0=1\). Isso é intencional: comparamos estados Bogoliubov definidos relativamente ao estado adiabático de referência de cada fundo, não um mesmo vetor de dados iniciais arbitrariamente transplantado entre geometrias.

A frequência adiabática é construída com \(\omega_k^2=k^2+m^2a^2\), \(W_k=\omega_k+W_k^{(2)}+W_k^{(4)}\), usando a recorrência de quarta ordem documentada na etapa de subtração adiabática. Para os três expoentes escolhidos, \(W_k(\eta_0)>0\) em toda a malha \(0\leq k\leq20\).

Os estados excitados são:
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\quad
\widetilde v_k'=\alpha_kv_k'+\beta_kv_k^{*'},
\]
\[
\beta_k=b e^{-(k/2)^2}e^{i\theta},\qquad
\alpha_k=\sqrt{1+|\beta_k|^2},
\]
com \(b\in\{0.1,0.3\}\), \(\theta\in\{0,\pi/2,\pi\}\).

## Diferenças de densidade e pressão

Para cada fundo, as diferenças são calculadas diretamente a partir dos integrandos exatos:
\[
\Delta\rho(\eta)=\int dk\,(\rho_{k,\mathrm{exc}}-\rho_{k,\mathrm{ref}}),
\qquad
\Delta p(\eta)=\int dk\,(p_{k,\mathrm{exc}}-p_{k,\mathrm{ref}}).
\]
A mesma geometria e os mesmos contratermos locais aparecem nos dois estados e cancelam na diferença. Não calculamos aqui o tensor absoluto renormalizado.

Com \(q_k=v_k'-\mathcal H v_k\), os integrandos são:
\[
\rho_k=\frac{k^2}{4\pi^2a^4}
\left(|q_k|^2+(k^2+m^2a^2)|v_k|^2\right),
\]
\[
p_k=\frac{k^2}{4\pi^2a^4}
\left(|q_k|^2-\left(\frac{k^2}{3}+m^2a^2\right)|v_k|^2\right).
\]

## Conservação analítica

A identidade de continuidade em tempo conforme é:
\[
\Delta\rho'+3\mathcal H(\Delta\rho+\Delta p)=0,\qquad
\mathcal H=p/\eta.
\]
A derivada \(\Delta\rho'\) é calculada analiticamente diferenciando o integrando e usando a equação exata dos modos, não por diferenças finitas temporais. O verificador também controla o Wronskiano canônico e a positividade da frequência WKB inicial.

## Protocolo numérico

- \(p=2,2.5,3\), \(m=1\), \(1\leq\eta\leq2\).
- \(K_{\max}=20\), \(\Delta k=0.05\), \(k_c=2\).
- Seis estados: duas amplitudes e três fases.
- Integração DOP853 com tolerância relativa \(2\times10^{-11}\).
- Avaliação em 101 instantes, incluindo \(\eta=1,1.2,1.5,2\).

## Interpretação e limites

Os estados de referência mudam com o fundo, pois cada geometria tem sua própria frequência WKB e sua própria evolução modal. Portanto, a comparação isola a resposta da família de estados Bogoliubov definida de modo análogo em cada fundo; não é uma comparação entre estados físicos identificados por um mecanismo microscópico comum.

Uma dependência geométrica não demonstra energia escura, estabilidade cosmológica ou origem nano-oscilante. O fundo é prescrito, não resolvido pela equação semiclassica. Não há ação do setor nano, seleção dinâmica de \(\beta_k\), nem ajuste observacional.

