# Dependência do tensor renormalizado em estados quânticos

**Modelo de referência:** campo escalar livre, massivo e minimamente acoplado.  
**Fundo fixo:** \(a(\eta)=\eta^2\), \(m=1\), avaliação em \(\eta_*=1.2\).  
**Referência de estado:** dados iniciais WKB de quarta ordem em \(\eta_0=1\).  
**Objetivo:** comparar estados relacionados por transformações de Bogoliubov sem alterar os contratermos adiabáticos.

## 1. Construção dos estados

Se \(v_k\) é o modo de referência, definimos:
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\qquad
\widetilde v_k'=\alpha_kv_k'+\beta_kv_k^{*'},
\]
com
\[
\alpha_k=\sqrt{1+|\beta_k|^2},\qquad
\beta_k=b\exp[-(k/k_c)^2]e^{i\theta},\qquad k_c=2.
\]
Assim,
\[
|\alpha_k|^2-|\beta_k|^2=1,
\]
e o Wronskiano canônico é preservado. O perfil gaussiano faz \(\beta_k\) decair mais rapidamente que qualquer potência no UV; a modificação do estado não altera os coeficientes assintóticos UV da referência.

Foram testados \(b=0.1,0.3\) e \(\theta=0,\pi/2,\pi\). O caso \(b=0\) recupera exatamente o estado de referência.

**Qualificação matemática:** o estado-base é especificado por dados WKB4 em tempo finito. A comparação demonstra transformações com excitação UV rapidamente decrescente sobre essa referência; não demonstra que o estado-base truncado seja exatamente Hadamard. Não se deve converter “decaimento gaussiano de \(\beta_k\)” em uma prova automática de Hadamard para uma referência de ordem finita.

## 2. Subtração e observáveis

O fundo, a equação exata dos modos e os kernels adiabáticos de ordens 0, 2 e 4 são idênticos aos do estudo anterior. Apenas os modos exatos usados nos integrandos são transformados:
\[
\rho_{\rm ren}=\int dk\,[\rho_k^{\rm ex}(\widetilde v)-\rho_k^{(0)}-\rho_k^{(2)}-\rho_k^{(4)}],
\]
\[
p_{\rm ren}=\int dk\,[p_k^{\rm ex}(\widetilde v)-p_k^{(0)}-p_k^{(2)}-p_k^{(4)}].
\]
Não se altera a subtração para cada estado. Isso torna a diferença entre resultados uma medida da dependência do estado dentro do mesmo esquema de referência.

A integração usa \(K_{\max}=40\), \(\Delta k=0.05\), com os modos evoluídos simultaneamente. O Wronskiano é verificado após cada transformação.

## 3. Resultados

Os valores numéricos e a auditoria da CI são registrados abaixo após a execução reproduzível do verificador.

## 4. Interpretação e limites

Uma mudança de \(\rho_{\rm ren}\) ou \(p_{\rm ren}\) sob \(\beta_k\neq0\), mantendo fundo e subtração fixos, mostra dependência do estado quântico. Não é uma alteração da geometria nem uma nova constante cosmológica.

O teste não resolve as ambiguidades finitas locais de renormalização, não calcula retroação semiclassica e não deriva a ação do setor nano-oscilante. Não se pode inferir que o mecanismo nano-oscilante produza a população de quanta escolhida: os coeficientes \(\beta_k\) são parâmetros controlados do experimento, não uma previsão dinâmica.

## 5. Próximos passos

1. Confrontar a dependência de estado com as ambiguidades locais permitidas pela renormalização covariante.
2. Verificar estabilidade dos resultados sob mudanças do corte e da malha para os estados excitados.
3. Só então estudar evolução autoconsistente e a ponte com uma ação microscópica.
