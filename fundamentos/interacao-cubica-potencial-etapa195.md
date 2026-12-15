# Interação cúbica do potencial escalar e diagnóstico perturbativo — Etapa 195

**Data:** 15/12/2026  
**Base:** fundo FLRW e escalar canônico das Etapas 190–194.

## 1. Escopo e escolha de gauge

Usamos a perturbação gauge-invariante $Q$, que coincide com $\delta\phi$ na gauge espacialmente plana. O potencial reconstruído é
\[
V(\phi)=\frac1\kappa\left[
3\left(H_c-H_0\sin\frac{\phi}{C}\right)^2
-\frac{H_0}{T}\cos^2\frac{\phi}{C}
\right],\qquad
C=\sqrt{\frac{2H_0T}{\kappa}}.
\]

Nesta etapa isolamos a interação cúbica que vem diretamente do potencial. Não alegamos ter derivado a ação cúbica gravitacional completa: os termos provenientes das perturbações de lapse e shift na decomposição ADM ainda precisam ser obtidos e substituídos. A aproximação aqui é o setor local de auto-interação do potencial sobre o fundo fixo.

## 2. Expansão do potencial

Em torno do campo de fundo:
\[
V(\bar\phi+Q)=V(\bar\phi)+V_{,\phi}Q
+\frac12V_{,\phi\phi}Q^2
+\frac16V_{,\phi\phi\phi}Q^3+O(Q^4).
\]
Como $\sin(\bar\phi/C)=\tanh(t/T)$ e $\cos(\bar\phi/C)=\sech(t/T)$, a terceira derivada é
\[
\boxed{
V_{,\phi\phi\phi}(t)=
\frac{\sech(t/T)}{CT^2}
\left[3H_cT-(12H_0T+4)\tanh(t/T)\right].
}
\]
A contribuição cúbica direta para a ação é
\[
S_{\mathrm{pot}}^{(3)}
=-\frac16\int dt\,d^3x\,a^3(t)
V_{,\phi\phi\phi}(t)Q^3.
\]
O acoplamento cúbico é dependente do tempo e tende a zero nos dois extremos, pois $\sech(t/T)\to0$.

## 3. Diagnóstico adimensional de tamanho da interação

Para quantificar apenas a escala local do termo cúbico, definimos
\[
\mathcal E_3(t;Q_{\rm ref})=
\frac{|V_{,\phi\phi\phi}(t)Q_{\rm ref}|}
{\max(|M_Q^2(t)|,H^2(t))}.
\]
O denominador evita divisão por zero quando a massa efetiva cruza zero. Este índice compara a correção cúbica à escala quadrática local; não é uma expansão não linear completa, não substitui a solução de segunda ordem e não inclui os vértices gravitacionais.

Usamos apenas como referência numérica
\[
Q_{\rm ref}=0.01C
\]
e $H_c=0.3$, $H_0=0.2$, $T=\kappa=a_0=1$. O valor de $Q_{\rm ref}$ é uma escolha de teste, não uma amplitude prevista ou calibrada.

| $t/T$ | $M_Q^2T^2$ | $T^2C V_{,\phi\phi\phi}$ | $\mathcal E_3$ |
|---:|---:|---:|---:|
| -2 | -2.43853 | +2.97122 | 0.00771 |
| -1 | -2.08016 | +5.91662 | 0.01799 |
| 0 | -0.48889 | +1.42302 | 0.01841 |
| 1 | +1.01106 | -4.07222 | 0.02547 |
| 2 | -0.11752 | -2.21473 | 0.11919 |
| 5 | -0.69827 | -0.11717 | 0.00106 |

O maior valor desta pequena amostra ocorre em $t/T=2$, onde a massa efetiva é relativamente pequena e o vértice ainda é significativo. Isso indica que a expansão linear merece escrutínio nessa região, mas não prova que ela falhe: o índice depende linearmente da amplitude de referência escolhida.

## 4. Critério de leitura

- $\mathcal E_3\ll1$: o vértice potencial cúbico é pequeno em relação à escala quadrática adotada, para aquela amplitude de referência.
- $\mathcal E_3\sim1$: a truncagem quadrática pode deixar de ser confiável e é necessário resolver a dinâmica não linear.
- O índice não mede sozinho a validade da teoria quântica, acoplamento forte, backreaction nem estabilidade não linear.

Como $Q_{\rm ref}$ é arbitrário, o valor de $\mathcal E_3$ pode ser reescalado proporcionalmente à amplitude. A conclusão física requer especificar o estado, o espectro e a variância renormalizada de $Q$.

## 5. O que foi e não foi estabelecido

**Derivado analiticamente:** a terceira derivada do potencial e o vértice local $-a^3V'''Q^3/6$ no setor de potencial.

**Verificado numericamente:** valores de $V'''$, massa efetiva e índice diagnóstico para seis tempos; identidade por diferenciação numérica da expressão de $V''$.

**Ainda em aberto:** ação cúbica gravitacional completa com lapse/shift, equações de segunda ordem, convolução entre modos, correções ao fundo, renormalização e backreaction. Portanto, não declaramos estabilidade não linear nem calculamos uma correção física ao fundo nesta etapa.

## 6. Reprodução

\`python verificadores/interacao-cubica-potencial-etapa195.py\`
