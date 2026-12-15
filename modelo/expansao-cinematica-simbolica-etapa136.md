# Etapa 136 — expansão simbólica da cinemática e auditoria de precisão

## 1. Estado inicial

HEAD inicial confirmado em \`main\`: \`5fc03f97236bb0ccf4e78a4ea39454b7d745bfaf\`.
Relidos o relatório e o verificador da Etapa 135 e o avaliador-base da Etapa 133.

## 2. Expansões exatas em \(z=\sqrt{\varepsilon}\)

Defina \(t=-1-z^2\), \(z>0\). A partir das expressões fechadas das Etapas 132–133, SymPy fornece as seguintes expansões com coeficientes exatos:

\[
x=\cos\delta_*
=1-8z^2+56z^4+O(z^6),
\]
\[
y=\sin\delta_*
=4z-22z^3+\frac{299}{2}z^5+O(z^7).
\]

Para o ramo radical on-shell:
\[
\begin{aligned}
S_0={}&\frac{400\sqrt3-569}{230}\\
&+\left(\frac{384}{23}-\frac{1168\sqrt3}{115}\right)z^2\\
&+\left(-\frac{2688}{23}+\frac{195936\sqrt3}{2875}\right)z^4
+O(z^6).
\end{aligned}
\]

O denominador da fórmula implícita de \(S'_0\) tem expansão
\[
aR_0-b(Q-S_0-x)
=\frac{2\sqrt3}{3}-\frac{292\sqrt3}{75}z^2+O(z^4),
\]
e, portanto,
\[
\begin{aligned}
S'_0={}&
\left(\frac{192}{23}-\frac{2276\sqrt3}{575}\right)z\\
&+\left(-\frac{1056}{23}
+\frac{364654\sqrt3}{14375}\right)z^3
+O(z^5).
\end{aligned}
\]
O coeficiente linear é exatamente \((8\sqrt3/5)S_*\), em concordância com a Etapa 135.

## 3. Auditoria da precisão numérica da Etapa 135

Foi identificado um detalhe no verificador anterior: ele configurava 90 dígitos e depois importava o módulo da Etapa 133 via \`runpy\`; esse módulo redefinia \`mp.mp.dps=70\`. Logo, a avaliação efetiva ocorria a 70 dígitos, não 90.

Isso não invalida a estabilidade observada até \(\varepsilon=10^{-35}\), pois 70 dígitos ainda excedem amplamente a precisão necessária para essa escala. Mas a descrição de “90 dígitos” não era correta. A partir desta etapa, os verificadores devem importar primeiro e configurar a precisão depois, ou evitar a alteração global de precisão no módulo importado.

## 4. O que ainda falta

As expansões cinemáticas estão demonstradas simbolicamente. Não foi concluída nesta etapa a expansão dos vértices \(V_L'(0)\) e \(V_R(0)\) em \(z\). Assim, o coeficiente
\[
C_*=-13.003441130162024242\ldots
\]
continua sendo um candidato numérico para \(N_L'/z^4\), e não um coeficiente exato provado.

A próxima tarefa é expandir os vértices com as polarizações normalizadas e obter os primeiros termos não nulos de cada fator. Só então será legítimo multiplicá-los e concluir a ordem de anulação.

## 5. Classificação

- **Exato/simbólico:** séries de \(x\), \(y\), \(S_0\), denominador implícito e \(S'_0\), conforme verificadas pelo script SymPy.
- **Correção de auditoria:** precisão efetiva do verificador da Etapa 135 era 70 dps, não 90 dps.
- **Conjectural:** ordem quadrática e coeficiente numérico de \(N_L'\).
- **Em aberto:** expansão simbólica dos vértices e prova de sinal global.
- **Escopo:** canal longitudinal, sem inferência sobre a amplitude total.

## 6. Próxima etapa

Expandir \(V_L'(0)\) e \(V_R(0)\) separadamente em \(z\), com controle explícito das raízes e das normalizações das polarizações. Identificar seus primeiros coeficientes não nulos antes de formar \(N_L'=V_L'V_R\).
