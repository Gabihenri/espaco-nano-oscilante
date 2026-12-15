# Ambiguidades finitas locais na renormalização do tensor energia-momento

**Modelo:** escalar livre, massivo e minimamente acoplado em quatro dimensões.  
**Fundo:** o mesmo \(a(\eta)=\eta^2\), escrito em tempo cósmico.  
**Objetivo:** separar a dependência do estado quântico das liberdades locais de renormalização.

## 1. Estrutura geral

Duas prescrições localmente covariantes para \(\langle T_{\mu\nu}\rangle_{\rm ren}\), sob as hipóteses usuais de escala e renormalização de uma teoria de campo em quatro dimensões, podem diferir por tensores locais, conservados e independentes do estado. Para o escalar massivo, uma base convencional é:
\[
\Delta T_{\mu\nu}=
c_0m^4g_{\mu\nu}
+c_1m^2G_{\mu\nu}
+c_2H_{\mu\nu}^{(1)}
+c_3H_{\mu\nu}^{(2)}.
\]
Os \(H^{(i)}_{\mu\nu}\) são obtidos da variação de ações locais quadráticas em curvatura, como \(\int\sqrt{-g}R^2\) e \(\int\sqrt{-g}R_{\alpha\beta}R^{\alpha\beta}\). Os coeficientes finitos devem ser fixados por condições de renormalização ou por parâmetros gravitacionais medidos, não escolhidos para ajustar um resultado isolado.

**Qualificação:** a classificação em uma base finita pressupõe condições usuais de localidade, covariância e escala. As versões mais fracas dos axiomas de Wald para campos massivos podem admitir uma liberdade mais ampla; ver Tichy–Flanagan. Não se deve apresentar a base acima como consequência dos axiomas sem hipóteses adicionais.

## 2. Redução para FLRW espacialmente plano

Em quatro dimensões, FLRW espacialmente plano é conformalmente plano: o tensor de Weyl é nulo. A variação do termo de Weyl ao quadrado não contribui nesse fundo, e a integral de Gauss–Bonnet é topológica. Assim, no setor homogêneo e isotrópico, a ambiguidade quadrática independente pode ser representada por um único tensor do tipo \(H^{(1)}_{\mu\nu}\), além de \(g_{\mu\nu}\) e \(G_{\mu\nu}\).

Adotamos a convenção:
\[
H_{\mu\nu}^{(1)}
=2RR_{\mu\nu}-\frac12g_{\mu\nu}R^2
+2(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)R,
\]
cujo traço é \(6\Box R\). A definição explícita da convenção evita ambiguidades de sinal encontradas na literatura.

## 3. Avaliação analítica no fundo já estudado

Para \(a(\eta)=\eta^2\), o tempo cósmico satisfaz \(dt=a\,d\eta\), logo:
\[
t=\frac{\eta^3}{3},\qquad
a(t)=(3t)^{2/3},\qquad H=\frac{2}{3t}.
\]
A curvatura escalar e o operador de d'Alembert sobre \(R\) são:
\[
R=\frac{4}{3t^2},\qquad
\Box R=-\ddot R-3H\dot R=-\frac{8}{3t^4}.
\]
O tensor quadrático escolhido tem:
\[
H_{00}^{(1)}=-\frac{8}{t^4},\qquad
\frac{H_{ii}^{(1)}}{g_{ii}}=-\frac{8}{t^4}.
\]
Portanto, as mudanças em densidade e pressão são:
\[
\boxed{\Delta\rho=
-c_0m^4+\frac{4c_1m^2}{3t^2}
-\frac{8c_2}{t^4}}
\]
\[
\boxed{\Delta p=
+c_0m^4-\frac{8c_2}{t^4}}.
\]
O termo proporcional a \(c_0\) tem equação de estado \(p=-\rho\); o termo Einstein tem \(p=0\) neste fundo; o termo quadrático \(R^2\) tem \(p=\rho\). Essas relações são características do fundo escolhido e da convenção declarada.

O verificador demonstra:
\[
\dot{\Delta\rho}+3H(\Delta\rho+\Delta p)=0
\]
identicamente para cada coeficiente. Também verifica \(H^{(1)\mu}{}_\mu=6\Box R\).

## 4. Como a ambiguidade afeta o estudo de estados

Considere dois estados \(A\) e \(B\), calculados no mesmo fundo e com a mesma prescrição:
\[
\langle T_{\mu\nu}\rangle_A^{\rm ren}
-\langle T_{\mu\nu}\rangle_B^{\rm ren}.
\]
Uma mudança comum dos coeficientes \(c_i\) adiciona o mesmo tensor geométrico aos dois resultados e, portanto, cancela na diferença. Assim, as diferenças entre estados obtidas na etapa anterior não são removidas por uma redefinição comum dos acoplamentos locais.

Exemplo já calculado, \(b=0.1,\theta=0\) contra a referência:
\[
\delta\rho=+8.648711\times10^{-3},\qquad
\delta p=+4.146155\times10^{-3}.
\]
Esses números são diferenças de estado no esquema numérico adotado, não previsões universais nem evidência de uma origem nano-oscilante.

## 5. Condições de renormalização necessárias

Para dar significado absoluto a \(\rho_{\rm ren}\) e \(p_{\rm ren}\), seria necessário especificar, por exemplo:
- a condição que fixa a constante cosmológica renormalizada;
- a condição que fixa \(G_N\);
- a condição para o acoplamento de \(R^2\) (e a base quadrática equivalente);
- a escala de referência e a prescrição covariante usadas na renormalização.

Sem esses dados, não se pode escolher \(c_0,c_1,c_2\) por conveniência nem interpretar o valor absoluto do tensor como previsão física.

## 6. Limites

Este cálculo é uma avaliação local das ambiguidades no fundo de teste. Não implementa ainda uma família de esquemas completos de renormalização, não fixa parâmetros por observações e não resolve a equação semiclassica com retroação. Também não calcula o tensor do setor nano-oscilante: falta sua ação covariante própria.

## Referências

- R. M. Wald, “Trace anomaly of a conformally invariant quantum field in curved spacetime”, *Phys. Rev. D* **17**, 1477 (1978), [DOI](https://doi.org/10.1103/PhysRevD.17.1477).
- W. Tichy e É. É. Flanagan, “How unique is the expected stress-energy tensor of a massive scalar field?”, [arXiv:gr-qc/9807015](https://arxiv.org/abs/gr-qc/9807015).
- “Existence and Uniqueness of Solutions of the Semiclassical Einstein Equation in Cosmological Models”, *Annales Henri Poincaré* (2021), [DOI](https://doi.org/10.1007/s00023-021-01067-8).

## 7. Auditoria computacional

A CI **49633787638** foi concluída com sucesso: [execução](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49633787638).

O verificador simbólico obteve:
- \(H_{00}^{(1)}=-8/t^4\) e \(H_{ii}^{(1)}/g_{ii}=-8/t^4\);
- resíduo de conservação de \(H^{(1)}_{\mu\nu}\): exatamente zero;
- diferença entre o traço e \(6\Box R\): exatamente zero;
- resíduo de conservação da combinação completa com \(c_0,c_1,c_2\) arbitrários: exatamente zero.

No instante correspondente a \(\eta=1.2\), \(t=72/125\). Para coeficiente unitário e demais nulos, as contribuições numéricas são:
- termo \(c_0\): \((\Delta\rho,\Delta p)=(-1,+1)\), com \(m=1\);
- termo \(c_1\): \((+4.01877572016,0)\);
- termo \(c_2\): \((-72.6775123004,-72.6775123004)\).

Esses números apenas avaliam a sensibilidade a coeficientes unitários no sistema de unidades adotado. Não são escolhas recomendadas nem parâmetros físicos medidos.
