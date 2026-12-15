# Regularidade ultravioleta e condição de Hadamard

**Data:** 15/12/2026

A pergunta desta etapa foi: a família de estados de Bogoliubov estudada anteriormente é admissível quando se considera o contínuo de modos até \(k\to\infty\)?

A normalização Wronskiana não responde a essa pergunta. Para \(v_k''+[k^2+U(\tau)]v_k=0\), derivamos a expansão UV
\[
W_k^{(4)}=k+\frac{U}{2k}-\frac{U^2+U''}{8k^3}+O(k^{-5}),
\]
a partir da equação de Riccati WKB. O verificador testa o resíduo assintótico, os dados WKB e a normalização canônica.

Para estados de Bogoliubov, a contribuição de ocupação à energia em três dimensões espaciais escala como \(\int dk\,k^3|\beta_k|^2\). Logo, uma cauda \(\beta_k\sim k^{-p}\) exige \(p>2\) para a convergência dessa contribuição. Isso é mais fraco que Hadamard: uma condição de Hadamard exige controle ultravioleta completo, não apenas integrabilidade de uma única integral.

Comparamos três perfis: \(\beta_k=b\), \(\beta_k=b(1+k/k_c)^{-3}\) e \(\beta_k=b e^{-(k/k_c)^2}\). O perfil constante diverge como \(K^4\); os outros dois têm integrais de ocupação finitas, confirmadas por expressões analíticas.

**Limitação fundamental:** o teste não calcula o tensor energia-momento renormalizado e não prova que a referência WKB truncada seja Hadamard. A expansão de quarta ordem é a ordem necessária para a regularização adiabática do tensor energia-momento em quatro dimensões, mas não substitui a condição de Hadamard completa.

Literatura consultada: Junker–Schrohe (2002), Olbermann (2007), Pla–Winstanley (2023).

**Próximo passo:** calcular explicitamente \(\langle T_{\mu\nu}\rangle_{\rm ren}\) por subtração adiabática de quarta ordem, incluindo conservação e termos finitos de renormalização.
