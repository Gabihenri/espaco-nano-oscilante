# Etapa 139 — redução escalar do vértice esquerdo e derivação dual

## 1. Estado inicial

HEAD inicial confirmado em \`main\`: \`41dec85bfb467a0a65a2f762e79384bb462d6136\`.
Relidos o relatório e o verificador da Etapa 138 e o avaliador matricial da Etapa 133.

## 2. Identidade escalar do vértice

Para cada onda \(i\), escreva
\[
A_i=i(k_i e_i^{T}+e_i k_i^{T}),\qquad
D_{jk}=C_{jk}(e_j e_k^{T}+e_k e_j^{T}),
\]
com \(C_{jk}=\omega_j\omega_k-k_j\cdot k_k\).
A contração matricial usada no avaliador pode ser reescrita sem matrizes:
\[
\begin{aligned}
2\operatorname{tr}(A_i)\operatorname{tr}(D_{jk})
={}&8iC_{jk}(k_i\cdot e_i)(e_j\cdot e_k),\\
2t\operatorname{tr}(A_iD_{jk})
={}&2itC_{jk}\big[
(e_i\cdot e_j)(e_k\cdot k_i)
+(k_i\cdot e_j)(e_k\cdot e_i)\\
&\qquad +(e_i\cdot e_k)(e_j\cdot k_i)
+(k_i\cdot e_k)(e_j\cdot e_i)
\big].
\end{aligned}
\]
Somando sobre \(i=1,2,3\), obtemos uma fórmula puramente em produtos escalares. Ela é equivalente à contração tensorial, mas mais adequada à diferenciação automática.

## 3. Diferenciação dual

Foi implementada aritmética dual de primeira ordem para cada vetor, energia e polarização:
\[
X(\theta)=X_0+\theta X_1,\qquad
(XY)_1=X_1Y_0+X_0Y_1.
\]
As derivadas das normas são calculadas por
\[
\left.\frac{d}{d\theta}|v|\right|_0
=\frac{v_0\cdot v_1}{|v_0|}.
\]
A normalização das polarizações é diferenciada explicitamente, incluindo a polarização transversal do momento \(r\) e a polarização interna \(q-s\).

## 4. Validação independente

A implementação escalar-dual foi comparada com diferenciação automática direta do avaliador matricial da Etapa 133. Para \(\varepsilon=10^{-8},10^{-16},10^{-24}\), as diferenças absolutas ficaram abaixo de \(5\times10^{-80}\) na precisão de 80 dígitos usada no ensaio.

Os quocientes obtidos foram:
\[
\frac{V'_L}{i\varepsilon}=
\begin{cases}
13.3413067903512431030682609359\ldots,&\varepsilon=10^{-8},\\
13.3413076886201710687827282460\ldots,&\varepsilon=10^{-16},\\
13.3413076886201800514725987538\ldots,&\varepsilon=10^{-24}.
\end{cases}
\]
A convergência sustenta novamente o candidato
\[
A=13.3413076886201800514726885807149\ldots.
\]

## 5. Limite desta etapa

A redução escalar e a equivalência com o avaliador matricial foram verificadas. Entretanto, ainda não foi obtida uma simplificação simbólica que permita tomar \(z\to0^+\) em forma fechada. Logo, \(A\) continua sem expressão algébrica provada. A aritmética dual é uma ferramenta de cálculo/validação, não substitui a prova do limite.

## 6. Classificação

- **Demonstrado algebricamente:** identidade de redução de traços para produtos escalares.
- **Verificado numericamente:** concordância da derivação dual escalar com a diferenciação do avaliador matricial, em 80 dígitos e nos três parâmetros testados.
- **Conjectural:** existência e valor exato do limite \(A\).
- **Em aberto:** expansão analítica fechada de \(V'_L\), coeficiente exato de \(N'_L\), certificado intervalar e sinal global.

## 7. Próxima etapa

Usar a expressão escalar para agrupar primeiro os termos que se cancelam na fronteira \(z=0\), antes de expandir as raízes de norma. O objetivo é extrair o coeficiente de \(z^2\) sem expandir a expressão tensorial completa.
