# Resposta geométrica com dados quânticos iniciais comuns em FLRW

## Pergunta

O estudo anterior comparou estados definidos relativamente ao estado WKB4 próprio de cada geometria. Aqui removemos essa diferença de preparação: dois fundos FLRW recebem os mesmos dados de Cauchy físicos para o campo escalar \(\varphi_k\) e sua derivada conforme inicial.

Comparamos:
\[
a_p(\eta)=\eta^p,\qquad p\in\{2,2.5\},\quad 1\leq\eta\leq2,
\]
com \(a_p(1)=1\), \(m=1\), assinatura \((-+++)\), campo livre, massivo e minimamente acoplado.

## Construção do estado comum

Escolhemos um único conjunto de dados de referência a partir do estado WKB4 finito em \(\eta_0=1\) no fundo \(p=2\). Para \(v_k=a\varphi_k\):
\[
v_k(\eta_0)=\frac{1}{\sqrt{2W_k}},\qquad
v_k'(\eta_0)=\left(-iW_k-\frac{W_k'}{2W_k}\right)v_k.
\]
Definimos os dados físicos comuns:
\[
\varphi_{k,0}=v_{k,0}/a_0,\qquad
\varphi'_{k,0}=(v'_{k,0}-\mathcal H_0v_{k,0})/a_0.
\]
Como \(a_p(1)=1\), esses mesmos \(\varphi_{k,0},\varphi'_{k,0}\) são impostos nos dois fundos. Equivalentemente, a densidade de momento canônico \(\pi_{\varphi,k}=a^2\varphi_k'\) também é comum no instante inicial.

Em cada geometria reconstruímos:
\[
v_{k,p,0}=a_{p,0}\varphi_{k,0},\qquad
v'_{k,p,0}=a'_{p,0}\varphi_{k,0}+a_{p,0}\varphi'_{k,0}.
\]
Assim, \(v'\) difere entre fundos exatamente pelo termo cinemático \(a'\varphi\), não por uma escolha diferente do estado físico inicial. O Wronskiano de \(v\) permanece \(i\) em ambos, pois \(W[v,v^*]=a^2W[\varphi,\varphi^*]\).

A referência comum é um estado WKB4 em tempo finito, não um estado demonstrado como Hadamard exato. A comparação é controlada no corte numérico adotado; não se afirma equivalência UV de ordem infinita.

## Evolução

A equação exata dos modos é:
\[
v_k''+\left[k^2+m^2a_p^2-\frac{a_p''}{a_p}\right]v_k=0,
\]
ou
\[
v_k''+\left[k^2+m^2\eta^{2p}-\frac{p(p-1)}{\eta^2}\right]v_k=0.
\]
Aplicamos a mesma transformação de estado aos dados comuns:
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\qquad
\widetilde v_k'=\alpha_kv_k'+\beta_kv_k^{*'},
\]
\[
\beta_k=b e^{-(k/2)^2}e^{i\theta},\qquad
\alpha_k=\sqrt{1+|\beta_k|^2},
\]
com \(b\in\{0.1,0.3\}\) e \(\theta\in\{0,\pi/2,\pi\}\). O mesmo \(b,\theta\) é usado nos dois fundos.

## Observáveis comparados

Em cada fundo calculamos a diferença entre o estado excitado e o estado de referência:
\[
\Delta\rho_p(\eta)=\int dk\,(\rho_{k,\mathrm{exc},p}-\rho_{k,\mathrm{ref},p}),
\]
\[
\Delta P_p(\eta)=\int dk\,(P_{k,\mathrm{exc},p}-P_{k,\mathrm{ref},p}).
\]
Como a comparação de estados é feita dentro de cada mesma geometria, os contratermos locais comuns cancelam. Isso não calcula o tensor absoluto renormalizado.

A continuidade é verificada por derivada analítica:
\[
\Delta\rho_p'+3\mathcal H_p(\Delta\rho_p+\Delta P_p)=0.
\]
Controlamos também a reconstrução dos dados físicos iniciais, o Wronskiano e a igualdade inicial das diferenças de densidade e pressão entre os fundos.

## Protocolo numérico

- \(p=2\) e \(p=2.5\), \(m=1\), \(\eta\in[1,2]\).
- Dados comuns preparados pelo WKB4 finito do fundo \(p=2\) em \(\eta=1\).
- \(K_{\max}=20\), \(\Delta k=0.05\), \(k_c=2\).
- Seis estados Bogoliubov, com duas amplitudes e três fases.
- Integração DOP853, \(rtol=2\times10^{-11}\), \(atol=2\times10^{-13}\).
- 101 instantes de avaliação.

## Interpretação

Em \(\eta=1\), as diferenças de densidade e pressão devem coincidir nos dois fundos: \(a=1\), e os dados \(\varphi,\varphi'\) são comuns. Depois, qualquer separação resolvida resulta da evolução em geometrias distintas, para a mesma preparação inicial.

O teste não seleciona estados por um mecanismo nano-oscilante, não resolve as equações semiclassicas para \(a(\eta)\), não inclui retroação e não estabelece compatibilidade com dados cosmológicos. O resultado é uma comparação de propagação em dois fundos prescritos.

## Resultados e validação

A CI foi aprovada: [run 49637162723](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49637162723).

- Erro máximo ao reconstruir os dados físicos comuns \((\varphi,\varphi')\): \(1.110\times10^{-16}\).
- Erro máximo do Wronskiano: \(3.331\times10^{-16}\).
- Resíduo relativo máximo da continuidade analítica: \(2.747\times10^{-11}\).
- Desacordo máximo entre os dois fundos para \((\Delta\rho,\Delta P)\) em \(\eta=1\): \(7.841\times10^{-16}\).

Exemplo para \(b=0.1,\theta=0\):
| \(\eta\) | \(\Delta\rho_{p=2}\) | \(\Delta\rho_{p=2.5}\) | \(\Delta P_{p=2}\) | \(\Delta P_{p=2.5}\) |
|---:|---:|---:|---:|---:|
| 1,0 | \(+2.853006\times10^{-2}\) | \(+2.853006\times10^{-2}\) | \(-7.973950\times10^{-3}\) | \(-7.973950\times10^{-3}\) |
| 1,2 | \(+8.648711\times10^{-3}\) | \(+7.126625\times10^{-3}\) | \(+4.146155\times10^{-3}\) | \(+2.045320\times10^{-3}\) |
| 1,5 | \(+1.501306\times10^{-4}\) | \(+2.502970\times10^{-4}\) | \(+1.540553\times10^{-3}\) | \(+7.492538\times10^{-4}\) |
| 2,0 | \(-3.542048\times10^{-5}\) | \(-4.054304\times10^{-6}\) | \(-1.414752\times10^{-4}\) | \(-4.349477\times10^{-5}\) |

No instante inicial os observáveis coincidem, como exigido pelos dados físicos comuns. Depois, a evolução separa as respostas dos fundos. Em \(\eta=1.2\), a diferença entre as densidades para \(p=2\) e \(p=2.5\) é \(1.522086\times10^{-3}\) nesse estado. Os seis estados exibem separação geométrica resolvida em pelo menos um dos instantes posteriores.

## Conclusão delimitada

Este teste elimina a ambiguidade de preparação que existia na comparação anterior: os dois fundos recebem os mesmos dados físicos iniciais do campo, e não estados WKB4 independentes. A diferença posterior é uma resposta da evolução modal à geometria prescrita, para essa preparação comum.

A conclusão continua limitada a dois fundos, corte \(K_{\max}=20\), malha \(\Delta k=0.05\) e referência WKB4 em tempo finito. Não é uma prova UV de Hadamard, não calcula o tensor absoluto renormalizado, não resolve retroação semiclassica e não conecta o campo a uma ação nano-oscilante.
