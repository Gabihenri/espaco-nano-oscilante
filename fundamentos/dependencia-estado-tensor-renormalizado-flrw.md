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

## 3.1. Resultados reproduzidos pela CI

A execução GitHub Actions **49633188912** foi aprovada. Valores em unidades \(m^4\), no ponto \(\eta=1.2\):

| Estado | \(\rho_{\rm ren}\) | \(p_{\rm ren}\) |
|---|---:|---:|
| Referência \(b=0\) | \(-8.31906194\times10^{-3}\) | \(-9.17888002\times10^{-3}\) |
| \(b=0.1,\theta=0\) | \(+3.29649466\times10^{-4}\) | \(-5.03272464\times10^{-3}\) |
| \(b=0.1,\theta=\pi/2\) | \(-6.85079505\times10^{-3}\) | \(-2.98648626\times10^{-4}\) |
| \(b=0.1,\theta=\pi\) | \(-1.60482477\times10^{-2}\) | \(-1.29455189\times10^{-2}\) |
| \(b=0.3,\theta=0\) | \(+2.05010299\times10^{-2}\) | \(+4.42242639\times10^{-3}\) |
| \(b=0.3,\theta=\pi/2\) | \(-1.12621091\times10^{-3}\) | \(+1.87542461\times10^{-2}\) |
| \(b=0.3,\theta=\pi\) | \(-2.88634225\times10^{-2}\) | \(-1.93645378\times10^{-2}\) |

A fase de Bogoliubov tem efeito mensurável: mesmo com o mesmo módulo \(|\beta_k|\), as densidades e pressões variam. Isso decorre dos termos de interferência entre \(v_k\) e \(v_k^*\), não de uma alteração dos contratermos.

### Controles

- Erro máximo do Wronskiano após transformação: \(1.299\times10^{-14}\).
- Para \(b=0\), o cálculo recupera a referência dentro de \(10^{-13}\).
- Em \(k=K_{\max}=40\), \(|\beta_k|\) é da ordem de \(10^{-175}\) para \(b=0.1\) e \(10^{-174}\) para \(b=0.3\).
- Para o estado \(b=0.3,\theta=\pi/2\), o resíduo relativo da continuidade caiu de \(2.129\times10^{-5}\) para \(7.749\times10^{-6}\) ao reduzir pela metade o passo temporal.
- O teste de continuidade também foi repetido para a referência; os resultados são compatíveis com os do estudo integrado anterior.

A variação de estado é grande em comparação com o valor de referência. Portanto, não é legítimo tratar o número obtido para um estado escolhido como uma previsão universal do fundo.

Workflow: [execução 49633188912](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49633188912).

## 4. Interpretação e limites

Uma mudança de \(\rho_{\rm ren}\) ou \(p_{\rm ren}\) sob \(\beta_k\neq0\), mantendo fundo e subtração fixos, mostra dependência do estado quântico. Não é uma alteração da geometria nem uma nova constante cosmológica.

O teste não resolve as ambiguidades finitas locais de renormalização, não calcula retroação semiclassica e não deriva a ação do setor nano-oscilante. Não se pode inferir que o mecanismo nano-oscilante produza a população de quanta escolhida: os coeficientes \(\beta_k\) são parâmetros controlados do experimento, não uma previsão dinâmica.

## 5. Próximos passos

1. Confrontar a dependência de estado com as ambiguidades locais permitidas pela renormalização covariante.
2. Verificar estabilidade dos resultados sob mudanças do corte e da malha para os estados excitados.
3. Só então estudar evolução autoconsistente e a ponte com uma ação microscópica.
