# Fator de escala em pulso FLRW assintoticamente estático — Etapa 186

**Data:** 15/12/2026  
**Pergunta:** uma geometria FLRW suave, com o mesmo limite estático no passado e no futuro, produz um potencial localizado e mistura de frequências?

## 1. Família geométrica de teste

Escolhemos, como família matemática controlada,
\[
a(\eta)=a_0\left[1+\varepsilon\,\operatorname{sech}^2(\eta/\tau)\right],
\quad a_0>0,\quad \varepsilon>-1,\quad \tau>0.
\]
Ela é positiva e suave, e $a(\eta)\to a_0$ quando $\eta\to\pm\infty$. O fator de escala faz uma expansão e contração transitória; não representa uma expansão cosmológica líquida. A escolha é um ansatz de laboratório, não derivada de equações de Einstein ou de uma microdinâmica do projeto.

Defina $x=\eta/\tau$, $f(x)=\operatorname{sech}^2x$, $q=k\tau$, $\mu=ma_0\tau$ e $c_\xi=6\xi-1$. Então $a/a_0=1+\varepsilon f$ e
\[
f''(x)=4f(x)-6f(x)^2,
\qquad
\frac{a''}{a}=\frac1{\tau^2}
\frac{\varepsilon[4f-6f^2]}{1+\varepsilon f}.
\]
A equação dos modos torna-se
\[
\frac{d^2\chi_q}{dx^2}
+\left[q^2+\mu^2(1+\varepsilon f)^2+
c_\xi\frac{\varepsilon(4f-6f^2)}{1+\varepsilon f}\right]\chi_q=0.
\]
O baseline comum é $\omega^2=q^2+\mu^2$ e a perturbação localizada é
\[
\delta V(x)=\mu^2[(1+\varepsilon f)^2-1]
+c_\xi\frac{\varepsilon(4f-6f^2)}{1+\varepsilon f}.
\]
Ela decai exponencialmente nos dois extremos. Assim, estados in/out de frequência $\omega$ podem ser definidos para $q^2+\mu^2>0$.

## 2. Limites e controles

- $\varepsilon=0$: $a=a_0$ constante, $\delta V=0$ e $\beta_q=0$.
- $m=0,\xi=1/6$: $\mu=0$ e $c_\xi=0$, portanto $\delta V=0$ para qualquer $a(\eta)$ desta família; $\beta_q=0$. É a invariância conforme do campo escalar sem massa em FLRW conformalmente plano.
- $m>0,\xi=1/6$: só resta a variação localizada do termo $a^2m^2$.
- $\xi=0$: há também contribuição geométrica $-a''/a$.
- $q=\mu=0$: frequência assintótica nula; não há oscilador in/out de frequência positiva e o modo não deve ser processado pelo extrator padrão de Bogoliubov.

## 3. Experimento numérico

O verificador integra a equação complexa por DOP853, iniciando no modo de frequência positiva no extremo passado e extraindo $\alpha_q,\beta_q$ no extremo futuro por decomposição nas ondas livres. Usa $a_0=1$, $\varepsilon=0.2$, $\tau=1$ em unidades adimensionais, $X=18$, $q\in\{0.5,1,2\}$ e compara acoplamento mínimo e conforme, com massa nula e unitária.

Resultados de referência para $|\beta_q|$ (arredondados):

| $\xi$ | $\mu$ | $q=0.5$ | $q=1$ | $q=2$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0.191923 | 0.100520 | 0.012974 |
| 1/6 | 1 | 0.055858 | 0.023110 | 0.002079 |
| 0 | 0 | 0.255587 | 0.194271 | 0.027484 |
| 1/6 | 0 | 0 | 0 | 0 |

Para todos os casos oscilatórios listados, o verificador encontra $||\alpha|^2-|\beta|^2-1|$ abaixo de $3\times10^{-10}$ com a tolerância declarada. Os números são resultados de uma família e de parâmetros de teste, não previsões físicas do Espaço Nano-Oscilante.

## 4. Interpretação

A família fornece explicitamente um potencial localizado com os mesmos estados estáticos assintóticos. O campo massivo conforme ainda pode sofrer mistura porque a massa quebra a invariância conforme. O campo sem massa conforme é o controle nulo. O acoplamento mínimo inclui a curvatura e, neste exemplo, aumenta a mistura para os parâmetros escolhidos; isso não é uma ordenação universal.

A família de pulso não descreve expansão líquida e não foi derivada de uma fonte cosmológica. Uma geometria fisicamente admissível precisa satisfazer as equações de Einstein com um tensor energia-momento especificado, ou ser obtida de uma teoria gravitacional efetiva com domínio de validade claro. Em particular, um pulso de $a$ pode exigir matéria/pressões que violem condições de energia; esta etapa não testa tais condições.

## 5. Classificação epistêmica

**Demonstrado analiticamente:** a família escolhida é positiva para $\varepsilon>-1$, assintoticamente estática, e induz $\delta V$ localizado; os controles $\varepsilon=0$ e $m=0,\xi=1/6$ dão $\beta=0$.

**Verificado numericamente:** para os parâmetros listados, a integração preserva a identidade canônica e gera coeficientes $\beta$ não nulos nos casos não conformes ou massivos.

**Não demonstrado:** que essa geometria seja solução de Einstein com matéria física aceitável, que descreva o setor nano-oscilante ou que estabeleça escala em nanômetros.

**Em aberto:** reconstruir a fonte necessária, testar condições de energia e comparar com famílias de transição cosmológica líquida, sem atribuir realidade física ao ansatz antes disso.

## 6. Literatura consultada

- L. Parker, “Particle creation and particle number in an expanding universe”, *J. Phys. A* 45 (2012) 374023, [arXiv:1205.5616](https://arxiv.org/abs/1205.5616). Formulação de estados in/out e criação em FLRW.
- “Evolution of confined quantum scalar fields in curved spacetime. Part I”, *European Physical Journal C* (2020), [Springer](https://link.springer.com/article/10.1140/epjc/s10052-020-8369-9). Discute o modelo cosmológico de fator de escala assintoticamente constante e coeficientes de Bogoliubov.
- N. D. Birrell e P. C. W. Davies, *Quantum Fields in Curved Space* (1982), capítulos 3 e 5.

O pulso $\operatorname{sech}^2$ escolhido aqui é uma família de teste; não reivindicamos novidade nem identificação com um mecanismo físico original.
