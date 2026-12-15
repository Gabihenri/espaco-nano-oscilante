# Reconstrução da fonte material do pulso FLRW — Etapa 187

**Data:** 15/12/2026  
**Questão:** qual tensor energia-momento é exigido pela geometria de pulso da Etapa 186 em relatividade geral?

## 1. Hipóteses e convenções

Adotamos assinatura $(-+++)$, FLRW espacialmente plano,
\[
 ds^2=-dt^2+a(t)^2d\mathbf{x}^2
      =a(\eta)^2(-d\eta^2+d\mathbf{x}^2),\qquad dt=a\,d\eta,
\]
e relatividade geral com $\Lambda=0$. A fonte é representada, por reconstrução, por um fluido perfeito homogêneo e isotrópico. Definimos $H=\dot a/a=a'/a^2$ e $\kappa=8\pi G$.

A família da Etapa 186 é
\[
 a(\eta)=a_0[1+\varepsilon\,\mathrm{sech}^2 x],
 \qquad x=\eta/\tau,\quad a_0>0,\quad \tau>0,\quad \varepsilon>-1.
\]
É um ansatz geométrico de teste, não uma solução previamente derivada de matéria microscópica.

## 2. Reconstrução de densidade e pressão

As equações de Friedmann planas são
\[
 3H^2=\kappa\rho,\qquad
 -2\dot H-3H^2=\kappa p.
\]
Logo,
\[
 \boxed{\rho=\frac{3H^2}{\kappa}},\qquad
 \boxed{p=-\frac{2\dot H+3H^2}{\kappa}},
\]
com
\[
 H=\frac{a'}{a^2},\qquad
 \dot H=\frac{a''a-2(a')^2}{a^4}.
\]
O tempo cósmico não é identificado com o tempo conforme: $t(\eta)=t_0+\int a(\eta)d\eta$.

Para tornar a avaliação reprodutível, ponha $f(x)=\mathrm{sech}^2x$, $A=1+\varepsilon f$, $f_x=-2f\tanh x$ e $f_{xx}=4f-6f^2$. Então
\[
 H=\frac{\varepsilon}{a_0\tau}\frac{f_x}{A^2},\qquad
 \dot H=\frac{\varepsilon}{a_0^2\tau^2}
 \frac{f_{xx}A-2\varepsilon f_x^2}{A^4}.
\]
Essas expressões, inseridas nas caixas acima, dão $\rho(\eta)$ e $p(\eta)$ sem integração adicional.

## 3. Conservação

A identidade de Bianchi exige
\[
 \dot\rho+3H(\rho+p)=0.
\]
Com $\rho=3H^2/\kappa$ e $p=-(2\dot H+3H^2)/\kappa$,
\[
 \dot\rho=\frac{6H\dot H}{\kappa},\qquad
 3H(\rho+p)=3H\left(-\frac{2\dot H}{\kappa}\right)
 =-\frac{6H\dot H}{\kappa}.
\]
A conservação é, portanto, satisfeita identicamente pela reconstrução, não é um teste independente da existência de uma microfísica. O verificador também confere numericamente a identidade em uma malha.

## 4. Condições de energia

As combinações relevantes são
\[
 \rho\ge0\quad\text{(parte da WEC)},\qquad
 \rho+p=-\frac{2\dot H}{\kappa},
\]
\[
 \rho+3p=-\frac{6(\dot H+H^2)}{\kappa}.
\]
Para $\kappa>0$, a NEC requer $\dot H\le0$. A WEC requer $\rho\ge0$ e NEC; a SEC requer NEC e $\rho+3p\ge0$.

Para $\varepsilon=0.2$, $a_0=\tau=1$, o sinal de $\dot H$ é o sinal de
\[
 P(y)=\varepsilon y^2+3y-(1+\varepsilon),
 \qquad y=\tanh^2x,
\]
pois o fator restante é estritamente positivo. A raiz física única em $0<y<1$ é
\[
 y_* = \frac{-3+\sqrt{9+4\varepsilon(1+\varepsilon)}}{2\varepsilon}
      =0.3898669190\ldots,
\quad x_* = \operatorname{artanh}\sqrt{y_*}
      =0.7321734458\ldots.
\]
Assim, $\dot H<0$ para $|x|<x_*$, $\dot H=0$ em $|x|=x_*$ e $\dot H>0$ para $|x|>x_*$. A NEC é violada nas duas caudas, $|\eta/\tau|>x_*$. Como $\rho=3H^2/\kappa\ge0$, a WEC também é violada exatamente nessas regiões. A SEC falha nas caudas para os parâmetros avaliados; o verificador testa diretamente o sinal de $\rho+3p$.

No centro $x=0$, $H=0$, $\rho=0$, mas $\dot H<0$ e $p>0$. Nos extremos $|x|\to\infty$, $H,\dot H,\rho,p\to0$. A violação não é removida por reparametrização do tempo: é uma propriedade geométrica da evolução.

## 5. Resultado e limites

**Demonstrado sob as hipóteses adotadas:** a fonte efetiva perfeita reconstruída é conservada e tem $\rho\ge0$, mas viola NEC e WEC em intervalos abertos das caudas para $\varepsilon=0.2$. A SEC também é violada nessas caudas no caso testado.

**Não demonstrado:** que a fonte seja um campo ou fluido microscópico realizável, estável, causal ou compatível com limites observacionais. A reconstrução geométrica não identifica os graus de liberdade materiais.

**Conclusão restrita:** o pulso da Etapa 186 não pode ser sustentado, ao longo de toda a trajetória, por uma fonte que satisfaça a NEC sob GR plana, $\Lambda=0$ e fluido perfeito. Isso não exclui campos exóticos, efeitos quânticos, gravidade modificada ou outras geometrias; cada alternativa exige ação, equações e análise de estabilidade próprias. Não se conclui uma impossibilidade geral.

## 6. Reprodutibilidade

Execute:
`python verificadores/fonte-material-pulso-flrw-etapa187.py`

O verificador usa unidades de teste $a_0=\tau=\kappa=1$, $\varepsilon=0.2$, confere a raiz analítica, sinais de NEC/WEC/SEC, limites assintóticos e conservação por diferença central. A escolha de $\kappa=1$ apenas fixa a normalização numérica positiva; os sinais das condições de energia não dependem desse valor.

## 7. Próxima pergunta

A etapa seguinte pode restringir a classe de fontes a um campo escalar canônico minimamente acoplado e verificar se sua identidade $\rho+p=\dot\phi^2\ge0$ já exclui este pulso. Isso seria um teorema de impossibilidade para essa classe restrita, não para toda matéria concebível.
