# Etapa 130 — expansão transversal no zero angular de \(V_L\)

## 1. Estado inicial e objetivo

Branch \`main\`; HEAD inicial verificado: \`44dfd4592c67b5b1601cccd09452e0216d25afc0\`. Foram relidos os resultados das Etapas 124, 128 e 129 e os verificadores de fatorização e dos vértices.

A Etapa 129 classificou raízes algébricas de \(V_L\), mas deixou em aberto se um zero isolado do numerador remove o polo. Aqui escolhemos uma raiz efetivamente realizada pela cinemática on-shell e estudamos uma coordenada angular transversal à curva \(D_L=0\).

## 2. Escolha de parâmetros e raiz física

Mantemos as velocidades e módulos incidentes
\[
a=\frac1{\sqrt3},\quad b=\frac45,\quad P=1,\quad Q=\frac7{10},
\]
e escolhemos coeficientes EFT
\[
c_1=-1,\qquad c_2=\frac{11}{10}.
\]
A raiz da Etapa 129 é
\[
\cos\delta_*=-\frac{2c_1+c_2}{6c_1+7c_2}
=\frac9{17},\qquad
\delta_*=\arccos\frac9{17}.
\]
Numericamente,
\[
\delta_*=1.012889286827000884790563619718898\ldots.
\]

Na curva \(D_L=0\), escrevemos \(\mathbf s=S_0\hat{\mathbf q}\). Resolvendo a conservação de energia
\[
b|(-P,0)+(Q-S_0)\hat{\mathbf q}|+aS_0=a(P+Q),
\]
obtemos
\[
S_0=0.458583269048104779696671179318898\ldots,
\]
\[
\lambda_*=\frac{S_0}{Q}
=0.655118955783006828138101684741284\ldots.
\]
Logo \(0<\lambda_*<1\). Também \(|\mathbf r|>0\) e \(|\mathbf q-\mathbf s|=Q-S_0>0\). A raiz algébrica é, portanto, fisicamente realizada nessa configuração.

## 3. Coordenada transversal on-shell

Fixamos \(\delta=\delta_*\) e variamos o ângulo relativo entre \(\mathbf q\) e \(\mathbf s\):
\[
\mathbf q=Q(\cos\delta_*,\sin\delta_*),\qquad
\mathbf s=S(\theta)(\cos(\delta_*+\theta),\sin(\delta_*+\theta)).
\]
Para cada \(\theta\), \(S(\theta)\) é determinado pela conservação de energia
\[
b|\mathbf p+\mathbf q-\mathbf s|+aS=a(P+Q).
\]
Assim, \(\theta\) é uma coordenada transversal genuína na variedade de espalhamento on-shell. Em \(\theta=0\), recuperamos a curva de fatorização.

A identidade geométrica da Etapa 124 fornece exatamente
\[
D_L(\theta)=-2a^2QS(\theta)(1-\cos\theta).
\]
Portanto,
\[
\boxed{
D_L(\theta)=-a^2QS_0\,\theta^2+O(\theta^3).
}
\]
Numericamente,
\[
D_L(\theta)=-0.107002762777891115262556608507743\,
\theta^2+O(\theta^3).
\]

## 4. Numerador construído dos vértices

Os vértices \(V_L,V_R\) foram recalculados diretamente da expressão cúbica \(F^{(3)}\), usando as polarizações longitudinais/transversal no plano fixadas nas etapas anteriores. Não foi usada a fórmula on-shell de \(V_L\) fora de \(D_L=0\).

No ponto \(\theta=0\), a condição \(\cos\delta_*=9/17\) anula exatamente o fator \(H(\cos\delta_*)\), portanto
\[
V_L(0)=0.
\]
O outro vértice permanece não nulo:
\[
V_R(0)=-0.123994834524766117393272019237265\ldots\,i.
\]

A diferenciação numérica de alta precisão da expressão direta dos vértices dá
\[
V_L(\theta)=
-0.786366910062043800868688551253211\ldots\,i\,\theta
+O(\theta^2),
\]
e
\[
\boxed{
N_L(\theta)=V_LV_R
=-0.0975054348888947610292451497575941\ldots\,\theta
+O(\theta^2).
}
\]
O coeficiente linear de \(N_L\) é não nulo.

## 5. Comportamento da troca longitudinal

Com a convenção \(\mathcal M_L=-N_L/D_L\), resulta
\[
\boxed{
\mathcal M_L(\theta)=
-\frac{0.911242218028423750153186052934172\ldots}{\theta}
+O(1).
}
\]
Os quocientes calculados para \(\theta\) positivo e negativo convergem ao mesmo coeficiente:
\[
\begin{array}{c|c|c}
\theta & N_L/\theta & D_L/\theta^2\\
\hline
10^{-3} & -0.0975656617495242\ldots & -0.107099955105930\ldots\\
5\cdot10^{-4} & -0.0975363979125534\ldots & -0.107051344155259\ldots\\
10^{-4} & -0.0975117629428322\ldots & -0.107012476688007\ldots\\
-10^{-4} & -0.0974990392721107\ldots & -0.106993050050285\ldots
\end{array}
\]

O zero de \(N_L\) em \(\theta=0\) não remove o polo: o numerador anula-se linearmente, enquanto o denominador anula-se quadraticamente. A razão diverge como \(1/\theta\).

## 6. Interpretação e escopo

Este é um contraexemplo explícito à inferência de que \(V_L=0\) em um ponto da curva de fatorização necessariamente regulariza a troca. O zero pontual é insuficiente porque a ordem transversal de anulação do numerador é menor que a do denominador.

A conclusão vale para a cinemática, os coeficientes EFT e as polarizações declaradas. A etapa analisa o canal de troca longitudinal. Os canais cruzados e o contato não foram recalculados para estes novos coeficientes; por isso não se afirma aqui a expansão da amplitude total de árvore, embora contribuições regulares não removam por si só a divergência deste canal.

## 7. Classificação epistemológica

**Demonstrado algebricamente:** a raiz formal \(\cos\delta_*=9/17\) para os coeficientes escolhidos; a identidade geométrica para \(D_L\).

**Verificado numericamente em alta precisão:** existência de solução on-shell admissível \(S_0\), \(V_L(0)=0\), \(V_R(0)\ne0\), \(N_L'(0)\ne0\), coeficiente quadrático de \(D_L\) e divergência transversal \(\mathcal M_L\sim C/\theta\).

**Não demonstrado nesta etapa:** fórmula fechada para \(N_L'(0)\) em função geral dos parâmetros; regularidade ou singularidade da amplitude total após todos os canais para esta nova escolha EFT; comportamento fora do plano e correções de loop.

**Não afirmado:** cancelamento de polo, regularidade pontual, universalidade ou originalidade bibliográfica.

## 8. Próxima etapa

Repetir a análise para uma família de coeficientes que percorra a região de existência da raiz angular e determinar se \(N_L'(0)\) permanece não nulo genericamente ou se há subvariedades EFT adicionais nas quais a ordem de anulação transversal aumenta.
