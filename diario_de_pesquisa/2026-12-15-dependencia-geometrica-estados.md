# Dependência geométrica das diferenças entre estados quânticos em FLRW

**Data:** 15/12/2026

Após estabelecer a evolução temporal das diferenças estado–referência em \(a(\eta)=\eta^2\), iniciamos uma comparação controlada entre fundos planos \(a(\eta)=\eta^p\), com \(p=2,2.5,3\), massa \(m=1\) e intervalo \(1\leq\eta\leq2\).

Cada fundo recebe seu próprio estado de referência WKB de quarta ordem em \(\eta=1\), com frequência positiva em toda a malha de momentos. Em cada fundo são aplicadas as mesmas seis transformações de Bogoliubov gaussianas: \(b=0.1,0.3\), fases \(0,\pi/2,\pi\), \(k_c=2\).

Calculamos as diferenças dos integrandos exatos de densidade e pressão, que dispensam a subtração local comum. A conservação é verificada por derivada analítica a partir da equação dos modos; o Wronskiano controla a normalização canônica.

A comparação deve ser interpretada como resposta de uma família de estados definidos relativamente ao estado adiabático de cada geometria. Não equivale a transplantar o mesmo estado físico entre fundos, nem determina uma história cosmológica dinâmica.

**Controle de admissibilidade:** uma tentativa inicial incluiu \(p=3\), mas o truncamento WKB4 em tempo finito produziu frequência inicial não positiva em parte da malha de momentos. Esse caso foi excluído do conjunto comparativo final, sem remover o critério de positividade. O estudo final usa somente \(p=2\) e \(p=2.5\), nos quais \(W_k(\eta_0)>0\) em toda a malha.


**Resultado final:** CI aprovada, [run 49636615653](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49636615653). Para \(p=2\), erro máximo do Wronskiano \(1.998\times10^{-14}\) e resíduo de conservação \(1.151\times10^{-11}\); para \(p=2.5\), \(2.209\times10^{-14}\) e \(5.305\times10^{-11}\).

No caso ilustrativo \(b=0.1,\theta=0\), em \(\eta=1.2\), \(\Delta\rho\) foi \(8.648711\times10^{-3}\) para \(p=2\) e \(1.149127\times10^{-2}\) para \(p=2.5\). Em \(\eta=1.5\), os valores foram \(+1.501306\times10^{-4}\) e \(-3.201447\times10^{-5}\), respectivamente. Isso evidencia dependência da geometria dentro da família de estados testada.

A tentativa inicial com \(p=3\) foi rejeitada porque a frequência WKB4 inicial não era positiva em toda a malha. O estudo final restringiu-se a \(p=2,2.5\), sem relaxar esse controle.

A interpretação é condicionada: cada geometria tem seu próprio estado de referência WKB4. Não é uma identificação de um mesmo estado físico microscópico entre fundos diferentes. Não há ação nano-oscilante nem retroação semiclassica.
