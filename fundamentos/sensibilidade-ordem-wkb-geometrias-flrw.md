# Sensibilidade à ordem adiabática da preparação em FLRW

## Pergunta

A resposta geométrica encontrada com dados físicos de Cauchy comuns depende fortemente de preparar o estado de referência em WKB4, em vez de WKB2?

## Definição dos dois estados iniciais

No fundo de referência \(a(\eta)=\eta^2\), \(m=1\), em \(\eta_0=1\):
\[
\omega_k^2=k^2+a^2m^2.
\]
A frequência WKB de segunda ordem é
\[
W_k^{[2]}=\omega_k+W_k^{(2)},
\]
com
\[
W_k^{(2)}=-\frac{a''}{2a\omega_k}
-\frac{\omega_k''}{4\omega_k^2}
+\frac{3(\omega_k')^2}{8\omega_k^3}.
\]
A preparação de quarta ordem acrescenta \(W_k^{(4)}\), obtido pela recorrência documentada no estudo de subtração adiabática:
\[
W_k^{[4]}=\omega_k+W_k^{(2)}+W_k^{(4)}.
\]
Para cada preparação:
\[
v_k(\eta_0)=\frac{1}{\sqrt{2W_k}},\qquad
v_k'(\eta_0)=\left(-iW_k-\frac{W_k'}{2W_k}\right)v_k(\eta_0).
\]
Os dados físicos \(\varphi=v/a\) e \(\varphi'=(v'-\mathcal H v)/a\) resultantes são impostos igualmente nos fundos \(p=2\) e \(p=2.5\). A comparação geométrica é, portanto, controlada separadamente dentro de cada ordem.

WKB2 e WKB4 não representam o mesmo estado inicial: são duas prescrições de preparação diferentes. A diferença entre elas mede sensibilidade ao estado, não erro numérico de uma solução única.

## Evolução e observáveis

Os fundos prescritos são \(a_p(\eta)=\eta^p\), \(p=2,2.5\), com \(m=1\), \(\eta\in[1,2]\). A equação modal é
\[
v_k''+\left[k^2+m^2\eta^{2p}-\frac{p(p-1)}{\eta^2}\right]v_k=0.
\]
Em cada preparação e geometria, aplica-se a mesma família de transformações de Bogoliubov usada anteriormente:
\[
\beta_k=b e^{-(k/2)^2}e^{i\theta},\quad
\alpha_k=\sqrt{1+|\beta_k|^2},
\]
com \(b=0.1,0.3\) e \(\theta=0,\pi/2,\pi\). Comparam-se as diferenças de densidade e pressão entre o estado excitado e o estado de referência dentro da mesma geometria; os contratermos locais comuns cancelam nessa diferença.

## Controles

- Wronskiano canônico em cada preparação e fundo.
- Reconstrução dos mesmos dados físicos \((\varphi,\varphi')\) nos dois fundos para cada ordem.
- Continuidade analítica da diferença do tensor:
  \[
  \Delta\rho'+3\mathcal H(\Delta\rho+\Delta P)=0.
  \]
- Igualdade das diferenças de densidade e pressão entre os fundos no instante inicial, dentro de cada preparação.
- Comparação WKB2/WKB4 em \(\eta=1,1.2,1.5,2\).

## Limites

As ordens WKB2 e WKB4 em tempo finito não são declaradas estados Hadamard exatos. O cálculo usa corte e malha finitos, fundos prescritos e não resolve retroação semiclassica. O perfil \(\beta_k\) é um experimento parametrizado, não uma previsão do mecanismo nano-oscilante. Não se interpreta a diferença entre preparações como energia escura.
