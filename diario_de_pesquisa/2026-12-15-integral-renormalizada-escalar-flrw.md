# Integral renormalizada de escalar massivo em FLRW — teste numérico

**Data:** 15/12/2026

Primeiro cálculo integrado de densidade e pressão renormalizadas no campo escalar de referência. Fundo prescrito \(a(\eta)=\eta^2\), massa \(m=1\), evolução de \(\eta_0=1\) a \(\eta_*=1.2\). Estado inicial definido por dados WKB de quarta ordem em tempo finito.

A equação exata integrada foi
\[
v_k''+\left(k^2+\eta^4-\frac{2}{\eta^2}\right)v_k=0.
\]
Os integrandos exatos foram subtraídos pelos kernels explicitamente reexpandidos nas ordens 0, 2 e 4. Um detalhe crítico de implementação foi preservar a derivada canônica
\[
v_k'=(-iW_k-W_k'/2W_k)v_k
\]
sem acrescentar \(-\mathcal H v_k\); a combinação \(v_k'-\mathcal H v_k\) aparece somente na construção de \(T_{\mu\nu}\).

Em \(\eta=1.2\), para \(K_{\max}=40,\Delta k=0.05\):
\[
\rho_{\rm ren}\simeq-8.31906193\times10^{-3},\quad
p_{\rm ren}\simeq-9.17888002\times10^{-3}.
\]
Aumentar o corte de \(K=40\) para 60 mudou os resultados relativos em \(1.31\times10^{-6}\) e \(4.40\times10^{-7}\), respectivamente. Refinar \(\Delta k=0.05\) para 0.025 mudou densidade e pressão em \(1.41\times10^{-5}\) e \(2.55\times10^{-5}\).

A conservação integrada foi testada por diferença central: em \(\Delta\eta=5\times10^{-4}\), o resíduo relativo foi \(3.08\times10^{-6}\). O verificador também controla positividade de \(W\), finitude do integrando em \(k=0\) e Wronskiano canônico.

**Interpretação:** resultado numérico finito e convergente para um fundo e uma extensão de estado específicos. Não é solução autoconsistente de Einstein, não é estado Bunch–Davies, não determina constante cosmológica e não está ligado por ação demonstrada ao mecanismo nano-oscilante. Próxima investigação: dependência do estado e das condições finitas de renormalização.


**CI final aprovada:** [run 49632757826](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49632757826). Reproduziu estabilidade do corte UV (diferenças relativas \(1.310\times10^{-6}\) para densidade e \(4.403\times10^{-7}\) para pressão), estabilidade de malha (\(1.406\times10^{-5}\), \(2.546\times10^{-5}\)), resíduo relativo de continuidade \(3.080\times10^{-6}\) no passo temporal mais fino e Wronskiano dentro de \(10^{-8}\).


No ponto reportado, \(p_{\rm ren}/\rho_{\rm ren}\simeq1.103\), não \(-1\); portanto, o resultado não tem equação de estado de constante cosmológica nesse instante. A razão permanece específica do estado e do esquema.
