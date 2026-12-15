# Quantização canônica dos modos escalares e diagnóstico adiabático

**Data:** 15/12/2026

Partimos da perturbação regular \(Q\) em gauge espacialmente plano e definimos \(v=aQ\). A ação quadrática reduzida conduz a
\[
v_k''+\Omega_k^2v_k=0,\qquad
\Omega_k^2=k^2+a^2M_Q^2-a''/a.
\]
A quantização canônica requer \(v_kv_k^{*'}-v_k^*v_k'=i\), mas essa condição não escolhe um estado quântico único.

## Diagnóstico

Para os quatro valores de \(\chi_0\) e quatro modos \(k\) já estudados, calculamos \(\Omega_{k,0}^2\) e \(\epsilon_{\rm ad}=|\Omega_k'|/\Omega_k^2\). Com o corte convencional \(\epsilon_{\rm ad}<0.1\) e \(\Omega_{k,0}^2>0\), seis pares são candidatos WKB em \(t=0\): \((\chi_0,k)=(0.5,3),(0.5,10),(1,3),(1,10),(2,10),(3,10)\).

Para esses pares, inicializamos a aproximação WKB de primeira ordem e integramos até \(t=1\). A normalização do Wronskiano foi preservada com erro inferior a \(10^{-8}\).

## Ressalvas

- O corte adiabático é um critério explícito e convencional.
- Os pares não selecionados não foram declarados sem estado físico; apenas não satisfazem o critério na superfície \(t=0\).
- WKB em tempo finito não é automaticamente Bunch–Davies.
- Não há espectro primordial, renormalização, retroação quântica nem vínculo demonstrado com a escala nanométrica.
- A CI será consultada após a publicação.

## Próximo passo

Investigar a dependência do estado inicial por transformações de Bogoliubov, incluindo os coeficientes \(\alpha_k,\beta_k\), a condição \(|\alpha_k|^2-|\beta_k|^2=1\) e a sensibilidade dos observáveis de dois pontos à escolha de estado, sem pressupor um vácuo preferido.
