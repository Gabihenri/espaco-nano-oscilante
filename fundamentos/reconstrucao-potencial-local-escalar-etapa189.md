# Reconstrução local do potencial escalar — Etapa 189

**Data:** 15/12/2026  
**Base:** pulso FLRW das Etapas 186–188.

## 1. Escopo

Investigamos somente o intervalo central em que $\dot H\leq0$, pois fora dele a Etapa 188 demonstrou que um escalar canônico real é impossível. Mantemos FLRW plano, GR, $\Lambda=0$, assinatura $(-+++)$ e $\kappa=8\pi G>0$.

O fator de escala é
\[
a(\eta)=a_0[1+\varepsilon\operatorname{sech}^2x],\qquad x=\eta/\tau,
\]
com $\varepsilon=0.2$ no estudo numérico. O domínio local é $-x_*\leq x\leq x_*$, $x_*=0.7321734457568836\ldots$.

## 2. Reconstrução

Das equações de Friedmann e do escalar canônico:
\[
\dot\phi^2=-\frac{2\dot H}{\kappa},\qquad
V(\phi)=\frac{\rho-p}{2}=\frac{\dot H+3H^2}{\kappa}.
\]
Como $dt=a\,d\eta=a\tau\,dx$,
\[
\boxed{\frac{d\phi}{dx}
=\tau a(x)\sqrt{-\frac{2\dot H(x)}{\kappa}}}
\]
no intervalo em que $\dot H\leq0$. Escolhemos o ramo crescente e a constante aditiva $\phi(0)=0$. Assim,
\[
\phi(x)=\int_0^x \tau a(u)\sqrt{-2\dot H(u)/\kappa}\,du.
\]
No interior aberto $(-x_*,x_*)$, $d\phi/dx>0$, logo $x$ pode ser invertido como função de $\phi$. O potencial paramétrico $V(x)$ define então uma função unívoca $V(\phi)$ nesse intervalo.

## 3. Resultados numéricos de referência

Para $a_0=\tau=\kappa=1$ e $\varepsilon=0.2$:
- fronteira: $x_*=0.7321734457568836\ldots$;
- intervalo de campo reconstruído: $\phi\in[-0.4325529\ldots,+0.4325529\ldots]$;
- potencial no centro: $V(0)=-0.2314814815\ldots$;
- potencial nas duas fronteiras: $V(\pm\phi_*)=0.0439535677\ldots$.

O potencial é par em $\phi$ para a escolha $\phi(0)=0$, porque $a$, $H^2$ e $\dot H$ são pares em $x$, enquanto $\phi(x)$ é ímpar. O potencial tem mínimo no centro e cresce até o valor de fronteira para os parâmetros testados. Esses valores são adimensionais, específicos da normalização de teste, e não são valores físicos em unidades SI.

## 4. A fronteira não é regular

A reconstrução local não pode ser confundida com uma solução escalar global e suave. Em $x=\pm x_*$:
\[
\dot\phi^2\to0,\qquad \frac{d\phi}{dx}\to0,
\]
mas a derivada geométrica $dV/dx$ tende a um valor não nulo (módulo aproximadamente $0.37026645$ nas unidades de teste). Portanto,
\[
\frac{dV}{d\phi}=\frac{dV/dx}{d\phi/dx}
\]
diverge ao aproximar-se das fronteiras. Equivalentemente, localmente $|\phi-\phi_*|\propto|x-x_*|^{3/2}$ enquanto $V-V_*\propto|x-x_*|$, de modo que o potencial tem comportamento de cúspide com derivada não finita.

A equação de Klein–Gordon,
\[
\ddot\phi+3H\dot\phi+V_{,\phi}=0,
\]
é satisfeita no interior regular pela conservação e pelas equações de Friedmann, mas não admite extensão clássica regular através desses pontos com um potencial diferenciável. A singularidade de $V_{,\phi}$ impede tratar o intervalo central como solução global suave.

## 5. Conclusão restrita

**Demonstrado analiticamente:** no intervalo aberto em que $\dot H<0$, o escalar canônico pode ser reconstruído parametricamente e o potencial é unívoco porque $\phi(x)$ é estritamente crescente.

**Indicado e verificado numericamente para os parâmetros escolhidos:** a reconstrução chega a um intervalo finito de campo e a derivada $V_{,\phi}$ diverge nas duas fronteiras.

**Conclusão:** há uma reconstrução local matemática no interior, mas ela não fornece um potencial escalar regular que sustente o pulso completo. Isso reforça, sem ampliar indevidamente, o resultado de incompatibilidade global da Etapa 188.

## 6. Verificação

Execute:
\`python verificadores/reconstrucao-potencial-local-etapa189.py\`

O script sem dependências externas verifica fronteira, sinais, monotonicidade no interior, simetria, valores de referência e o comportamento singular da derivada do potencial na fronteira por amostragem progressiva.

## 7. Em aberto

Uma continuação exigiria modificar a geometria para que $\dot H\leq0$ em todo o percurso, ou escolher uma classe de fonte diferente com ação e estabilidade justificadas. Não se introduz um campo fantasma apenas para contornar a desigualdade: isso exigiria análise de fantasmas, gradientes, causalidade e limites observacionais.
