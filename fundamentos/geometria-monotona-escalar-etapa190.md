# Geometria FLRW monotônica e escalar canônico global — Etapa 190

**Data:** 15/12/2026  
**Escopo:** testar uma alternativa à geometria de pulso assintoticamente estático das Etapas 186–189.

## 1. Teorema de obstrução para extremos estáticos

Se $H(t)$ é não crescente em $\mathbb R$ e
\[
\lim_{t\to-\infty}H(t)=\lim_{t\to+\infty}H(t)=0,
\]
então, para todo $t$, a monotonicidade implica $0\geq H(t)\geq0$, portanto $H(t)=0$. Assim, não existe evolução FLRW não trivial com os dois extremos estáticos e $\dot H\leq0$ globalmente.

Esse resultado é independente da parametrização específica e decorre da condição de energia nula para matéria canônica em GR.

## 2. Família alternativa

Adotamos tempo cósmico $t$ e
\[
H(t)=H_c-H_0\tanh(t/T),\qquad H_c>H_0>0,\quad T>0.
\]
A integração dá
\[
a(t)=a_0e^{H_ct}\cosh(t/T)^{-H_0T}.
\]
A escala cresce monotonicamente porque $H(t)>0$. Além disso,
\[
\dot H=-\frac{H_0}{T}\operatorname{sech}^2(t/T)<0
\]
para todo $t$ finito. Os limites são $H_- = H_c+H_0$ e $H_+=H_c-H_0$, ambos positivos e diferentes. Portanto, abandonamos explicitamente a condição assintoticamente estática e o caráter de pulso transitório.

## 3. Reconstrução canônica exata

Em GR plana, $\Lambda=0$:
\[
\dot\phi^2=-\frac{2\dot H}{\kappa}
=\frac{2H_0}{\kappa T}\operatorname{sech}^2(t/T).
\]
Escolhendo o ramo crescente:
\[
\phi(t)=C\arcsin[\tanh(t/T)],\qquad
C=\sqrt{\frac{2H_0T}{\kappa}}.
\]
Como $\sin(\phi/C)=\tanh(t/T)$ e $\cos(\phi/C)=\operatorname{sech}(t/T)$, o potencial é
\[
\boxed{V(\phi)=\frac{1}{\kappa}\left[
3\left(H_c-H_0\sin\frac{\phi}{C}\right)^2
-\frac{H_0}{T}\cos^2\frac{\phi}{C}
\right]}
\]
no intervalo $-\pi C/2<\phi<\pi C/2$. A expressão é suave e se estende analiticamente aos extremos finitos do intervalo. Em particular, $V_{,\phi}$ tende a zero nos dois extremos; não aparece a cúspide da Etapa 189.

## 4. Checagens físicas e dinâmicas

A densidade e pressão são
\[
\rho=\frac{3H^2}{\kappa},\qquad
p=-\frac{2\dot H+3H^2}{\kappa}.
\]
Logo, $\rho>0$ e $\rho+p=-2\dot H/\kappa=\dot\phi^2>0$. A condição de energia nula é satisfeita estritamente para todo tempo finito. A condição fraca também é satisfeita, pois $\rho>0$.

A equação de Klein–Gordon segue da identidade de conservação:
\[
\dot\rho+3H(\rho+p)=0
\quad\Longleftrightarrow\quad
\dot\phi(\ddot\phi+3H\dot\phi+V_{,\phi})=0.
\]
Como $\dot\phi>0$ em todo tempo finito, a equação escalar é satisfeita. O potencial explícito acima permite também verificá-la diretamente.

## 5. Exemplo numérico normalizado

Para $H_c=0.3$, $H_0=0.2$, $T=1$, $\kappa=1$:
- $C=0.6324555320\ldots$;
- $\phi_\pm=\pm0.9934588266\ldots$;
- $H_-=0.5$ e $H_+=0.1$;
- $V(\phi_-)=0.75$, $V(0)=0.07$, $V(\phi_+)=0.03$.

São valores em unidades normalizadas de teste, não observáveis ou previsões físicas. A escolha de $a_0$ apenas normaliza o fator de escala.

## 6. O que foi e não foi obtido

**Demonstrado analiticamente:** o teorema de obstrução dos dois extremos estáticos; $\dot H<0$; a reconstrução real, global em todo tempo finito; potencial suave no intervalo fechado de campo; e compatibilidade com as equações de Friedmann e Klein–Gordon.

**Limitação central:** esta família não é um pulso que retorna ao mesmo estado estático. Ela descreve expansão eterna com taxa de Hubble decrescendo entre dois valores positivos. Portanto, é um modelo cosmológico alternativo de teste, não uma solução do ansatz original nem uma confirmação da hipótese Espaço Nano-Oscilante.

Não há escala nanométrica, microdinâmica, origem material microscópica, análise de perturbações ou comparação observacional nesta etapa.

## 7. Verificação reproduzível

Execute:
\`python verificadores/geometria-monotona-escalar-etapa190.py\`

O verificador usa apenas a biblioteca padrão Python e testa a derivação numérica de $H$, $\dot H$, monotonicidade de $a$, ramo real de $\phi$, potencial e limites, além da identidade de Klein–Gordon por diferenças finitas em pontos interiores.
