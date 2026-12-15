# Regularidade ultravioleta, estados adiabáticos e condição de Hadamard

**Data:** 15/12/2026  
**Modelo de referência:** modos canônicos \(v_k\) em FLRW plano, com equação \(v_k''+[k^2+U(\tau)]v_k=0\), onde \(U=a^2M_Q^2-a''/a\).  
**Escopo:** análise assintótica UV e diagnóstico da contribuição de ocupação de estados de Bogoliubov. Não é ainda o cálculo do tensor energia-momento renormalizado.

## 1. Hierarquia de condições

A condição canônica
\[
v_kv_k^{*'}-v_k^*v_k'=i
\]
fixa a normalização dos modos, mas não controla o comportamento quando \(k\to\infty\).

Em espaço-tempo curvo, a condição de Hadamard especifica a estrutura local universal da singularidade ultravioleta da função de dois pontos. Ela é a condição apropriada para definir observáveis locais renormalizados, como \(\langle T_{\mu\nu}\rangle_{\rm ren}\).

Estados adiabáticos formam uma hierarquia de regularidade. A condição de Hadamard é mais forte que a concordância com uma expansão WKB até ordem finita. Em quatro dimensões, a regularização adiabática do tensor energia-momento de um campo escalar livre requer os termos até quarta ordem; isso não significa que uma truncagem WKB de quarta ordem seja, por si só, um estado de Hadamard.

## 2. Expansão WKB ultravioleta

Escrevemos
\[
v_k''+\Omega_k^2v_k=0,\qquad \Omega_k^2=k^2+U(\tau).
\]
Com a ansatz
\[
v_k=(2W_k)^{-1/2}\exp\left(-i\int^\tau W_k(s)\,ds\right),
\]
a frequência satisfaz a equação de Riccati
\[
W_k^2=k^2+U-\frac{W_k''}{2W_k}
+\frac34\left(\frac{W_k'}{W_k}\right)^2.
\]
A expansão em grandes \(k\), mantendo os termos até \(k^{-3}\), é
\[
W_k^{(4)}=k+\frac{U}{2k}
-\frac{U^2+U''}{8k^3}+O(k^{-5}).
\]
O rótulo “quarta ordem” refere-se à contagem adiabática usual quando \(U\) é decomposto nos termos de ordem zero e dois do problema cosmológico. A organização exata dessa contagem deve acompanhar a definição do campo e da massa efetiva.

Os dados WKB correspondentes são
\[
v_k(\tau_0)=\frac1{\sqrt{2W_k^{(4)}(\tau_0)}},\qquad
v_k'(\tau_0)=\left[-iW_k^{(4)}
-\frac{(W_k^{(4)})'}{2W_k^{(4)}}\right]_{\tau_0}v_k(\tau_0).
\]
Para \(W_k^{(4)}>0\), eles satisfazem o Wronskiano \(i\). Isso é uma condição de inicialização assintótica, não uma prova de Hadamard para a solução truncada.

## 3. Estados de Bogoliubov e cauda UV

Relativamente a um estado de referência,
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\qquad
|\alpha_k|^2-|\beta_k|^2=1.
\]
Para modos de alta frequência, a contribuição de ocupação à densidade de energia tem comportamento proporcional a
\[
I_{\rm exc}\sim\int^\infty dk\,k^3|\beta_k|^2
\]
em três dimensões espaciais, omitidos fatores de escala e constantes angulares.

Se \(|\beta_k|\sim k^{-p}\), essa contribuição converge no UV quando \(p>2\). O caso \(p=2\) é marginal (divergência logarítmica), e uma cauda mais lenta diverge por potência. Essa condição de integrabilidade da contribuição de ocupação não equivale à condição de Hadamard: para preservar a propriedade de Hadamard ao transformar um estado de referência Hadamard, é suficiente exigir que a diferença relevante de dados/modos tenha decaimento ultravioleta rápido (por todas as potências), com a regularidade apropriada.

Exemplos usados no verificador:
\[
\beta_k^{\rm const}=b,\qquad
\beta_k^{\rm pow}=b(1+k/k_c)^{-3},\qquad
\beta_k^{\rm G}=b e^{-(k/k_c)^2}.
\]
Para os dois últimos perfis,
\[
\int_0^\infty dk\,k^3|\beta_k^{\rm pow}|^2
=\frac{b^2k_c^4}{20},\qquad
\int_0^\infty dk\,k^3|\beta_k^{\rm G}|^2
=\frac{b^2k_c^4}{8}.
\]
Para \(\beta_k=b\), a integral até \(K\) cresce como \(b^2K^4/4\). Assim, a escolha de \(\beta\) constante em todos os modos — útil como teste em uma amostra finita — não pode ser extrapolada sem cuidado ao contínuo ultravioleta.

## 4. Experimento reprodutível

O script:
1. testa a expansão \(W_k^{(4)}\) e a escala \(k^{-4}\) do resíduo da equação de Riccati truncada;
2. verifica o Wronskiano dos dados WKB;
3. integra numericamente a contribuição \(\int dk\,k^3|\beta_k|^2\) para perfis constante, potência \(p=3\) e gaussiano;
4. compara os perfis convergentes com os valores analíticos e confirma o crescimento quarticamente divergente do perfil constante.

Os parâmetros numéricos são didáticos e adimensionais; não representam uma escala nanométrica física.

## 5. Consequências para o projeto

- Os testes anteriores com 36 transformações de Bogoliubov demonstraram dependência do estado em uma amostra finita de modos. Não demonstraram admissibilidade UV de uma família definida para todos os \(k\).
- Um perfil \(\beta_k\) constante em todos os \(k\) gera contribuição de ocupação UV divergente.
- Decaimento \(\beta_k\sim k^{-p}\), \(p>2\), torna finita a integral de ocupação acima, mas não basta para concluir Hadamard.
- Decaimento rápido, por exemplo gaussiano, é um candidato matemático mais seguro quando aplicado relativamente a um estado de referência Hadamard; o verificador não prova que a referência WKB de ordem finita usada no experimento anterior seja Hadamard.
- Ainda não calculamos \(\langle T_{\mu\nu}\rangle_{\rm ren}\), suas ambiguidades locais, a conservação numérica do tensor renormalizado ou a retroação semiclassica.
- O campo \(Q\) do modelo canônico de referência ainda não foi derivado de uma ação microscópica para o mecanismo nano-oscilante.

## 6. Literatura de referência

1. W. Junker e E. Schrohe, “Adiabatic vacuum states on general spacetime manifolds: Definition, construction, and physical properties”, *Annales Henri Poincaré* 3 (2002), 1113–1181. DOI: [10.1007/s000230200001](https://doi.org/10.1007/s000230200001).
2. H. Olbermann, “States of low energy on Robertson-Walker spacetimes”, *Classical and Quantum Gravity* 24 (2007), 5011–5030. DOI: [10.1088/0264-9381/24/20/007](https://doi.org/10.1088/0264-9381/24/20/007).
3. S. Pla e E. Winstanley, “Equivalence of the adiabatic expansion and Hadamard renormalization for a charged scalar field”, *Physical Review D* 107, 025004 (2023). DOI: [10.1103/PhysRevD.107.025004](https://doi.org/10.1103/PhysRevD.107.025004). O trabalho trata um cenário com campo eletromagnético externo; é referência metodológica, não uma derivação específica do nosso modelo.

## 7. Próximo passo

Construir um cálculo explícito de \(\langle T_{\mu\nu}\rangle_{\rm ren}\) para o campo escalar canônico no fundo FLRW de referência, com subtração adiabática até quarta ordem, verificação da conservação covariante e análise da dependência dos termos finitos de renormalização. Só depois disso avaliar retroação.
