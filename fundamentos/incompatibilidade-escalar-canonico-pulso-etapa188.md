# Incompatibilidade do pulso FLRW com campo escalar canônico — Etapa 188

**Data:** 15/12/2026  
**Questão:** existe um campo escalar real, homogêneo, minimamente acoplado e com termo cinético canônico que sustente globalmente o pulso da Etapa 186?

## 1. Classe de modelos

Consideramos a ação
\[
S_\phi=-\int d^4x\sqrt{-g}\left[
\frac12 g^{\mu\nu}\nabla_\mu\phi\nabla_\nu\phi+V(\phi)
\right],
\]
com assinatura $(-+++)$ e campo homogêneo $\phi=\phi(t)$. O potencial $V$ é arbitrário, desde que real e suficientemente regular. O tensor energia-momento é o de um fluido perfeito:
\[
\rho_\phi=\frac12\dot\phi^2+V(\phi),\qquad
p_\phi=\frac12\dot\phi^2-V(\phi).
\]
Logo,
\[
\boxed{\rho_\phi+p_\phi=\dot\phi^2\geq0.}
\]
Essa identidade independe da forma de $V$.

## 2. Condição geométrica imposta pelo pulso

Em FLRW plano, GR com $\kappa=8\pi G>0$ e $\Lambda=0$,
\[
-2\dot H=\kappa(\rho+p).
\]
Se a fonte fosse o escalar canônico,
\[
\boxed{\dot\phi^2=-\frac{2\dot H}{\kappa}.}
\]
Para a geometria da Etapa 186,
\[
a(\eta)=a_0[1+\varepsilon\operatorname{sech}^2x],
\qquad x=\eta/\tau,
\]
a derivada de Hubble é
\[
\dot H=\frac{\varepsilon}{a_0^2\tau^2}
\frac{f_{xx}(1+\varepsilon f)-2\varepsilon f_x^2}
{(1+\varepsilon f)^4},
\]
com $f=\operatorname{sech}^2x$, $f_x=-2f\tanh x$ e $f_{xx}=4f-6f^2$.

Para $\varepsilon=0.2$, o sinal de $\dot H$ é determinado por
\[
P(y)=0.2y^2+3y-1.2,\qquad y=\tanh^2x.
\]
A raiz física é
\[
y_*=0.3898669190297499\ldots,\qquad
x_*=\operatorname{artanh}\sqrt{y_*}
=0.7321734457568836\ldots.
\]
Assim, $\dot H>0$ para $|x|>x_*$, e nessa região
\[
\dot\phi^2=-2\dot H/\kappa<0.
\]
Isso é impossível para um campo escalar real com termo cinético canônico.

## 3. Teorema restrito de incompatibilidade

**Proposição.** A geometria $a(\eta)=a_0[1+\varepsilon\operatorname{sech}^2(\eta/\tau)]$, com $\varepsilon=0.2$, não pode ser solução global das equações de Einstein planas, com $\Lambda=0$, tendo como única fonte um campo escalar real homogêneo, minimamente acoplado e com termo cinético canônico, qualquer que seja o potencial real $V(\phi)$.

**Prova.** A equação de Raychaudhuri/Friedmann exige $\rho+p=-2\dot H/\kappa$. O campo escalar canônico satisfaz identicamente $\rho_\phi+p_\phi=\dot\phi^2\geq0$. Entretanto, o pulso tem $\dot H>0$ nas regiões abertas $|x|>x_*$. Portanto, ali $\rho+p<0$, contradizendo a desigualdade canônica. A contradição independe de $V$. $\square$

O resultado também permanece se uma constante cosmológica for adicionada ao lado geométrico e tratada como componente de pressão e densidade iguais e opostas: ela não altera $\rho+p$.

## 4. O que ainda é possível

No intervalo central $|x|<x_*$, temos $\dot H<0$, então a condição necessária $\dot\phi^2=-2\dot H/\kappa\geq0$ é satisfeita. Nesse intervalo pode-se investigar uma reconstrução local de $\phi(t)$ e $V(\phi)$. Isso não prolonga a solução para as caudas: no limite $|x|\to x_*^+$ a expressão exigida para o quadrado da velocidade torna-se negativa.

A incompatibilidade não exclui:
- campos com termo cinético de sinal não canônico (modelos fantasma), que exigem análise própria de instabilidades;
- acoplamento não mínimo, termos de derivadas superiores ou teorias gravitacionais modificadas;
- fontes quânticas ou tensores energia-momento efetivos que violem condições de energia;
- outra família geométrica que não apresente $\dot H>0$.

Essas possibilidades não são soluções estabelecidas para o Espaço Nano-Oscilante. Cada uma exige ação, equações de movimento, estabilidade, limites observacionais e recuperação do regime FLRW.

## 5. Verificação computacional

Execute:
\`python verificadores/escalar-canonico-pulso-etapa188.py\`

O script sem dependências externas verifica a fronteira analítica, os sinais de $\dot H$, a positividade exigida para $\dot\phi^2$ no interior e sua negatividade nas caudas, além de conferir que a identidade $\rho_\phi+p_\phi=\dot\phi^2$ é independente do potencial.

## 6. Classificação epistêmica

**Demonstrado:** teorema de incompatibilidade para a classe restrita de escalar real, homogêneo, minimamente acoplado e canônico, nas hipóteses geométricas declaradas.

**Verificado numericamente:** fronteira e sinais para $\varepsilon=0.2$.

**Não demonstrado:** que fontes não canônicas ou teorias modificadas sustentem a geometria de forma estável, causal e observacionalmente admissível.

**Em aberto:** reconstrução local do potencial no intervalo central e comparação com fontes alternativas sem introduzir graus de liberdade arbitrários sem motivação física.
