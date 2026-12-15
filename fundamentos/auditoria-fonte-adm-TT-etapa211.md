# Auditoria termo a termo da fonte ADM tensorial — Etapa 211

## 1. Objetivo e hipótese de trabalho

Esta etapa reabre a síntese provisória da Etapa 208 e verifica, de forma independente, se a expansão da equação espacial ADM contém outros termos quadráticos escalares no setor TT. Mantêm-se GR plana e um escalar canônico minimamente acoplado, com
\[
E_{ij}=\frac{1}{2N}(\dot h_{ij}-D_i\beta_j-D_j\beta_i)=-K_{ij},
\]
\[
(\partial_t-\mathcal L_\beta)E_{ij}
=D_iD_jN-N\,{}^{(3)}R_{ij}
-NEE_{ij}+2NE_{ik}E^k{}_j
+\kappa N\left[S_{ij}-\frac12h_{ij}(S-\rho)\right].
\]
O gauge espacial é plano no setor escalar de primeira ordem:
\[
h_{ij}=a^2(\delta_{ij}+\gamma_{ij}^{(2)}+\cdots),\quad
N=1+\alpha_1+\alpha_2+\cdots,\quad
\beta_i=\partial_i\chi_1+\beta_i^{(2)}+\cdots.
\]
O tensor \(\gamma^{(2)}\) é TT. A análise vale para modo de saída \(\mathbf k\ne0\); o modo homogêneo não é projetado por \(\Lambda\).

## 2. Auditoria dos termos

### 2.1 Derivada de Lie

Para tensor covariante:
\[
(\mathcal L_\beta E)_{ij}=\beta^k\partial_kE_{ij}
+E_{ik}\partial_j\beta^k+E_{kj}\partial_i\beta^k.
\]
Como \(E^{(0)}_{ij}=a^2H\delta_{ij}\) é espacialmente constante, o termo \(\beta_1^k\partial_kE^{(0)}_{ij}\) é zero. Os termos lineares em \(\beta_1\) são \(2H\partial_i\partial_j\chi_1\), Hessiano eliminado por TT. Os termos quadráticos escalares restantes são exatamente
\[
\mathcal L^{(2)}_{ij}=
\beta_1^k\partial_kE^{(1)}_{ij}
+E^{(1)}_{ik}\partial_j\beta_1^k
+E^{(1)}_{kj}\partial_i\beta_1^k,
\]
com \(\beta_1^k=a^{-2}\partial_k\chi_1\) e
\(E^{(1)}_{ij}=-\partial_i\partial_j\chi_1-a^2H\alpha_1\delta_{ij}\).
Os termos com \(\beta^{(2)}\) atuando sobre \(E^{(0)}\) são gradientes simetrizados e têm TT nulo. Não há correção de índice espacial escalar de primeira ordem porque \(h_{ij}^{(1,\mathrm{esc})}=0\).

### 2.2 Produtos da curvatura extrínseca: auditoria de índices

Defina o tensor misto
\[
E_i{}^j=H\delta_i{}^j+X_i{}^j,\qquad
X_i{}^j=-a^{-2}\partial_i\partial^j\chi_1-H\alpha_1\delta_i{}^j.
\]
Abaixando o índice com \(h_{ij}=a^2\delta_{ij}\) na ordem escalar considerada:
\[
E_{ij}=a^2(H\delta_{ij}+X_{ij}),\quad
E=3H+\operatorname{tr}X,\quad
E_{ik}E^k{}_j=a^2[(H I+X)^2]_{ij}.
\]
Logo, antes de multiplicar pelo lapse,
\[
-EE_{ij}+2E_{ik}E^k{}_j
=a^2\{-H^2I+H X-H(\operatorname{tr}X)I
+2X^2-(\operatorname{tr}X)X\}.
\]
A parte linear é necessária para o operador tensorial quando \(\gamma^{(2)}\) é incluído. Para a fonte escalar quadrática, multiplicar por \(N=1+\alpha_1+\cdots\) produz, além dos produtos quadráticos explícitos, \(\alpha_1 H X-\alpha_1H(\operatorname{tr}X)I\). O último termo é isotrópico e desaparece sob TT. Portanto:
\[
\boxed{\mathcal B^{(2)}_{ij}
=a^2[2(X^2)_{ij}-(\operatorname{tr}X)X_{ij}
+H\alpha_1X_{ij}].}
\]
A expressão inclui o abaixamento/levantamento de índices e o fator de lapse nessa ordem. Termos contendo \(\gamma^{(2)}\) são lineares no tensor de segunda ordem e pertencem ao operador, não à fonte escalar quadrática.

### 2.3 Hessiano do lapse

\[
D_iD_jN=\partial_i\partial_jN-\Gamma^k{}_{ij}\partial_kN.
\]
A conexão espacial escalar de primeira ordem é zero no gauge plano. A ordem dois é, assim, \(\partial_i\partial_j\alpha_2\), cujo TT é nulo para \(\mathbf k\ne0\). A conexão construída com \(\gamma^{(2)}\) multiplicada por \(\partial\alpha_1\) é de ordem três. Não resta bloco escalar TT quadrático.

### 2.4 Ricci espacial

A métrica espacial não tem perturbação escalar de primeira ordem; portanto os produtos de conexões e o Ricci quadrático formado por dois escalares de primeira ordem são nulos. O Ricci linear em \(\gamma^{(2)}\), \(\delta R_{ij}=-\frac12\partial^2\gamma_{ij}^{(2)}\), compõe o operador de onda. O produto \(\alpha_1\delta R[\gamma^{(2)}]\) é de ordem três.

### 2.5 Matéria

Para o escalar canônico:
\[
S_{ij}=\partial_iQ\partial_jQ+h_{ij}\mathcal P,
\]
onde \(\mathcal P\) é escalar espacial. A parte anisotrópica começa em segunda ordem e é \(\partial_iQ\partial_jQ\). A parte proporcional a \(h_{ij}\), incluindo \(-h_{ij}(S-\rho)/2\), é isotrópica na contribuição escalar quadrática; seu componente tensorial proporcional a \(\gamma^{(2)}\) é parte do operador linear. O fator \(\alpha_1\) sobre \(\partial_iQ\partial_jQ\) só aparece na ordem três. O bloco sobrevivente é \(\kappa\partial_iQ\partial_jQ\).

### 2.6 Variáveis de segunda ordem das restrições

A Etapa 210 mostrou que \(\alpha_2\) entra como Hessiano ou termo isotrópico, e \(\beta_i^{(2)}\) como gradiente simetrizado sobre o fundo isotrópico. Ambos têm TT nulo para saída não nula. Isso fecha a dependência explícita das soluções de segunda ordem das restrições, mas não substitui as restrições lineares: \(\alpha_1,\chi_1\) devem satisfazer as equações de primeira ordem.

## 3. Fonte TT fechada nesta parametrização

Somando os blocos não nulos:
\[
\boxed{
\mathcal J^{(2)}_{ij,\mathrm{TT}}(\mathbf k)
=\Lambda_{ij}{}^{lm}(\hat{\mathbf k})
\left[\mathcal L^{(2)}_{lm}+\mathcal B^{(2)}_{lm}
+\kappa\,\partial_lQ\partial_mQ\right]_{\mathbf k},
\quad \mathbf k\ne0.
}
\]
Com a definição covariante da fonte usada na Etapa 209:
\[
\ddot\gamma_{ij}+3H\dot\gamma_{ij}
-a^{-2}\partial^2\gamma_{ij}
=\frac{2}{a^2}\mathcal J^{(2)}_{ij,\mathrm{TT}}.
\]
A normalização \(2/a^2\) é a obtida pela comparação do operador linear com a equação ADM; não é um ajuste de amplitude.

## 4. Verificação independente e classificação

O verificador da etapa testa: (i) a expansão matricial exata do bloco extrínseco, incluindo a multiplicação por lapse; (ii) o anulamento TT de Hessianos e gradientes simetrizados; (iii) simetria, transversalidade e traço nulo do projetor; (iv) nulidade dos termos isotrópicos; (v) sobrevivência de um controle não colinear; (vi) exclusão do modo zero.

**Derivado:** dentro das hipóteses, gauge e ordem perturbativa declarados, a lista de blocos da Etapa 208 é completa para a projeção TT escalar da equação espacial ADM.

**Verificado numericamente:** identidades matriciais e do projetor implementadas no verificador; CI automatizada testa a reprodução.

**Ainda não demonstrado:** igualdade independente, modo a modo e ao longo do tempo, entre esta fonte geométrica e a fonte variacional \(A-\dot B\) da ação cúbica da Etapa 201; independência de gauge; inclusão de tensores/vetores de primeira ordem; backreaction, estabilidade não linear ou consequência observável. A completude aqui é restrita ao setor escalar quadrático e ao gauge fixado.
