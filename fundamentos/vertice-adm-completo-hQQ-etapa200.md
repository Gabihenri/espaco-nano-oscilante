# Ação cúbica ADM completa no setor tensor–escalar–escalar — Etapa 200

**Data:** 15/12/2026. Modelo: GR plana + escalar canônico minimamente acoplado. Gauge espacialmente plana no setor escalar; tensor TT.

## 1. Auditoria e método

Maldacena (2003) estabelece a expansão ADM e o procedimento de eliminar lapse e shift como variáveis de restrição. Trabalhos recentes sobre ondas gravitacionais induzidas por escalares também derivam o setor cúbico com um tensor e dois escalares antes de variar a ação tensorial. Esses trabalhos servem como referência metodológica; não transferimos resultados de slow-roll ou de teorias gravitacionais modificadas para o fundo aqui estudado.

Referências:
- Maldacena, J. (2003), *Non-Gaussian features of primordial fluctuations in single field inflationary models*, JHEP 05 (2003) 013, arXiv:astro-ph/0210603.
- Domènech, G. (2021), *Scalar Induced Gravitational Waves Review*, Universe 7, 398.
- *Scalar-induced gravitational waves in spatially covariant gravity* (2026), Eur. Phys. J. C, DOI: 10.1140/epjc/s10052-026-15286-y. Usado somente como referência do método.
- Nakamura, K. (2007), *Second-Order Gauge Invariant Cosmological Perturbation Theory*, Prog. Theor. Phys. 117, 17–74.

## 2. Decomposição e restrições

\[
h_{ij}=a^2(\delta_{ij}+\gamma_{ij}),\quad
\partial_i\gamma_{ij}=0,\quad \gamma_{ii}=0,
\]
\[
N=1+\alpha_1,\quad N_i=\partial_i\chi_1,\quad
\phi=\bar\phi+Q.
\]
Até a ordem cúbica, basta substituir as soluções de primeira ordem das restrições. Correções de segunda ordem do lapse/shift multiplicam as restrições lineares; os termos de mistura com o tensor anulam-se após integração espacial pela condição TT.

\[
\alpha_1=\frac{\kappa\dot{\bar\phi}}{2H}Q,\qquad
\partial^2\chi_1=-\frac{\kappa a^2}{2H}
(\dot{\bar\phi}\dot Q+V_\phi Q+2V\alpha_1).
\]
A inversão de Laplaciano exclui o modo homogêneo. O resultado é válido onde \(H\ne0\).

## 3. Expansão gravitacional

Defina os objetos mistos, com índices levantados por \(\delta_{ij}\):
\[
S^i{}_j=-a^{-2}\partial_i\partial_j\chi_1,\quad
T^i{}_j=\frac12\dot\gamma^i{}_j,
\]
\[
\Gamma^{m(1)}{}_{ij}
=\frac12(\partial_i\gamma_{mj}+\partial_j\gamma_{mi}
-\partial_m\gamma_{ij}),
\]
\[
R^i{}_j=a^{-2}
\left(\gamma^{ik}\partial_k\partial_j\chi_1
+\delta^{i\ell}\Gamma^{m(1)}{}_{\ell j}\partial_m\chi_1\right).
\]
\(R^i{}_j\) é apenas uma abreviação para o termo misto \(\gamma\chi_1\) na expansão de \(E^i{}_j=h^{ik}E_{kj}\), não o tensor de Ricci.

A identidade ADM
\[
E_{ij}E^{ij}-E^2
=\operatorname{tr}[(E^i{}_j)^2]-(\operatorname{tr}E^i{}_j)^2
\]
e a expansão de \(N^{-1}\) produzem, módulo termos de fronteira:
\[
S^{(3)}_{\rm grav,hQQ}
=\frac{1}{2\kappa}\int dt\,d^3x\,a^3
\left[
4H\alpha_1\operatorname{tr}R
+2\operatorname{tr}(SR)
-2\operatorname{tr}S\operatorname{tr}R
-2\alpha_1\operatorname{tr}(TS)
\right].
\]
O termo linear \(-4H\operatorname{tr}R\) é de ordem \(\gamma Q\) e sua integral espacial é nula por TT e integração por partes. A curvatura espacial intrínseca não contribui a esta ordem porque sua parte linear em \(\gamma_{ij}\) é nula para um tensor TT.

## 4. Matéria e ação cúbica completa

A expansão do termo de gradiente fornece o vértice direto. A expansão de \(N^i=h^{ij}N_j\) no termo cinético fornece o acoplamento adicional com o shift:
\[
S^{(3)}_{\rm matéria,hQQ}
=\int dt\,d^3x\left[
\frac a2\gamma_{ij}\partial_iQ\partial_jQ
+a\dot{\bar\phi}\gamma_{ij}\partial_j\chi_1\partial_iQ
\right].
\]
Somando:
\[
\boxed{
\begin{aligned}
S^{(3)}_{hQQ}=\int dt\,d^3x\Bigg\{&
\frac a2\gamma_{ij}\partial_iQ\partial_jQ
+a\dot{\bar\phi}\gamma_{ij}\partial_j\chi_1\partial_iQ\\
&+\frac{a^3}{2\kappa}\big[
4H\alpha_1\operatorname{tr}R
+2\operatorname{tr}(SR)
-2\operatorname{tr}S\operatorname{tr}R
-2\alpha_1\operatorname{tr}(TS)
\big]\Bigg\}.
\end{aligned}}
\]
Esta é a ação cúbica \(hQQ\) para a parametrização espacial linear escolhida, módulo fronteiras e equações de fundo. A dependência em \(V_\phi\) entra implicitamente por \(\chi_1\) e \(\alpha_1\).

## 5. Equação tensorial

Definindo \(\mathcal F_{ij}=\delta S^{(3)}_{hQQ}/\delta\gamma_{ij}\) como derivada funcional de Euler–Lagrange, incluindo as derivadas de \(\gamma\) e \(\dot\gamma\):
\[
\boxed{
\ddot\gamma_{ij}+3H\dot\gamma_{ij}
-\frac{\nabla^2}{a^2}\gamma_{ij}
=\frac{4\kappa}{a^3}\Lambda_{ij}{}^{lm}(\hat{\mathbf k})\mathcal F_{lm}.
}
\]
\(\Lambda\) é o projetor TT. Para a parte direta, \(\mathcal F_{ij}^{\rm direto}=a\,\partial_iQ\partial_jQ/2\), recuperando a fonte \(2\kappa a^{-2}\Lambda_{ij}{}^{lm}\partial_lQ\partial_mQ\) da Etapa 199.

## 6. Verificação independente

Em uma caixa periódica \(24\times24\), com campos independentes de \(z\) e a tríade \((2,0,0)+(0,1,0)=(2,1,0)\), extraímos o coeficiente de \(\gamma Q^2\) por dois métodos: (i) diferença finita simétrica da densidade ADM completa, incluindo \(E_{ij}\), conexão espacial, lapse, shift e cinética da matéria; (ii) avaliação dos termos explícitos da ação cúbica.

No instante \(t=0\), com \(H_c=0.3\), \(H_0=0.2\), \(T=\kappa=a_0=1\), e restrições lineares modo a modo:
- coeficiente ADM completo: \(9.552933444290\times10^{-8}\);
- vértice direto: \(1.131370849898\times10^{-7}\);
- termo matéria–shift: \(-6.851079035496\times10^{-8}\);
- termos gravitacionais: \(+5.090295853208\times10^{-8}\);
- soma explícita: \(9.552925316697\times10^{-8}\).

A diferença relativa foi \(8.51\times10^{-7}\). Os termos são contribuições assinadas, não frações positivas de uma fonte.

## 7. Conclusões e limites

**Derivado:** ação cúbica completa \(hQQ\) no truncamento adotado, incluindo termo direto, shift e termos gravitacionais de curvatura extrínseca.

**Verificado numericamente:** a soma explícita coincide com a extração independente da densidade ADM completa no teste planar. A contribuição total difere do vértice direto isolado.

**Em aberto:** avaliação do funcional \(\mathcal F_{ij}\) em Fourier, evolução temporal da resposta tensorial completa, generalização tridimensional, independência de gauge e construção de observável. Não calculamos espectro estocástico, energia tensorial, backreaction ou escala nanométrica.

## 8. Reprodução

Executar: python verificadores/vertice-adm-completo-hQQ-etapa200.py
