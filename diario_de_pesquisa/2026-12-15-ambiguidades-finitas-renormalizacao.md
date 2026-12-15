# Ambiguidades finitas locais da renormalização em FLRW

**Data:** 15/12/2026

Foi analisada a liberdade local e conservada que permanece ao definir o tensor energia-momento renormalizado. Sob as hipóteses usuais de localidade, covariância e escala para o escalar massivo em quatro dimensões, a base convencional contém termos proporcionais a \(m^4g_{\mu\nu}\), \(m^2G_{\mu\nu}\) e variações de invariantes quadráticos em curvatura. A ressalva sobre as hipóteses adicionais é essencial: os axiomas de Wald isolados podem permitir liberdade mais ampla para campos massivos.

No fundo \(a(\eta)=\eta^2\), usando \(t=\eta^3/3\), temos \(H=2/(3t)\), \(R=4/(3t^2)\). Para a convenção declarada de \(H_{\mu\nu}^{(1)}\), a avaliação analítica resultou em:
\[
H_{00}^{(1)}=H_{ii}^{(1)}/g_{ii}=-8/t^4.
\]
A ambiguidade em densidade e pressão fica:
\[
\Delta\rho=-c_0m^4+\frac{4c_1m^2}{3t^2}-\frac{8c_2}{t^4},
\quad
\Delta p=c_0m^4-\frac{8c_2}{t^4}.
\]
A conservação covariante foi verificada identicamente para coeficientes arbitrários, assim como o traço \(H^{(1)\mu}{}_\mu=6\Box R\).

Ponto conceitual: uma redefinição local comum desloca os valores absolutos de todos os estados pelo mesmo tensor geométrico; ao subtrair os resultados de dois estados no mesmo fundo e esquema, esse deslocamento cancela. Portanto, a dependência de estado observada na etapa anterior não pode ser eliminada por uma escolha comum de \(c_i\).

Não foram fixadas condições físicas para os acoplamentos finitos, nem resolvida a retroação semiclassica. O resultado é uma classificação e avaliação analítica no fundo de referência, não uma previsão cosmológica.



**CI aprovada:** [run 49633787638](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49633787638). O verificador SymPy confirmou identicamente conservação dos tensores locais e da combinação arbitrária, bem como \(H^{(1)\mu}{}_\mu=6\Box R\). Em \(t=72/125\), as contribuições unitárias isoladas foram \((-1,+1)\) para \(c_0\), \((4.01877572016,0)\) para \(c_1\), e \((-72.6775123004,-72.6775123004)\) para \(c_2\), em \((\Delta\rho,\Delta p)\). São avaliações de sensibilidade, não ajustes físicos.
