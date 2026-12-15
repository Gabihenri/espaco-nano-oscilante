# Região analítica de aceleração e propagação subluminal na EFT mínima

**Etapa 29 — caracterização do domínio de parâmetros no limite local desacoplado.**

## 1. Condições simultâneas

Usamos
\[
x=\frac{c_1b}{\Lambda^4},\qquad
y=\frac{c_2b}{\Lambda^4},\qquad
f=-\frac12+6x+2y,
\]
e
\[
c_T^2=1+\frac{2y}{f},\qquad
c_L^2=1+\frac{4(x+y)}{f}.
\]
Queremos simultaneamente:
- aceleração do fundo para \(\Lambda=0\): \(3x+y>0\);
- ausência de ghost: \(f<0\);
- ausência de gradiente: \(f+2y<0\) e \(f+4(x+y)<0\);
- velocidades não superiores à unidade: \(y\ge0\) e \(x+y\ge0\).

Todas as condições são locais e pertencem à aproximação desacoplada da gravidade usada na etapa 26.

## 2. Redução das desigualdades

De \(y\ge0\) e \(3x+y>0\), segue
\[
x> -\frac y3,
\]
e portanto
\[
x+y>\frac{2y}{3}\ge0.
\]
Logo, a condição \(x+y\ge0\) é redundante no domínio acelerado com \(y\ge0\).

Além disso,
\[
10x+6y=(3x+y)+(7x+5y).
\]
Como \(x>-y/3\),
\[
7x+5y>\frac{8y}{3}\ge0.
\]
Assim, a condição longitudinal
\[
10x+6y<\frac12
\]
implica \(3x+y<1/2\), e, portanto, também implica positividade da densidade
\[
\rho/b=\frac32-9x-3y>0.
\]

A mesma condição longitudinal implica a condição transversal e a ausência de ghost, porque
\[
(10x+6y)-(6x+4y)=4x+2y>0,
\]
\[
(10x+6y)-(6x+2y)=4x+4y>0
\]
no domínio considerado.

Portanto, o conjunto completo reduz-se a
\[
\boxed{
y\ge0,\qquad
x>-\frac y3,\qquad
10x+6y<\frac12.
}
\]
Esta é uma região não vazia no plano \((x,y)\).

## 3. Limites explícitos

Para um valor fixo de \(y\), temos
\[
-\frac y3<x<\frac1{20}-\frac{3y}{5}.
\]
A existência de intervalo para \(x\) exige
\[
0\le y<\frac3{16}.
\]
Logo:
\[
\boxed{
0\le y<\frac3{16},\qquad
-\frac y3<x<\frac1{20}-\frac{3y}{5}.
}
\]
A borda inferior é aberta porque a aceleração deve ser estritamente positiva; a borda superior é aberta porque a condição de gradiente longitudinal deve ser estrita.

## 4. Exemplo interior simples

Escolhendo
\[
x=0.01,\qquad y=0,
\]
obtemos
\[
f=-0.44,\quad
c_T^2=1,\quad
c_L^2=\frac{10}{11}\simeq0.9091,
\]
\[
\rho/b=1.41>0,\quad
3x+y=0.03>0.
\]
É um ponto estritamente interior quanto à aceleração, ausência de ghost e gradiente, com o modo transversal exatamente luminal e o longitudinal subluminal.

## 5. Duração da janela sob expansão

Se os parâmetros microscópicos forem constantes, \(x,y\propto a^{-2}\). Para uma trajetória com \(x=x_0s\), \(y=y_0s\), onde \(s=(a_0/a)^2\), as condições homogêneas mantêm a mesma razão \(x/y\), enquanto a desigualdade superior se torna
\[
s(10x_0+6y_0)<\frac12.
\]
Se \(10x_0+6y_0>0\), isso exige
\[
0<s<\frac{1}{2(10x_0+6y_0)}.
\]
No exemplo \(x_0=0.01,y_0=0\), resulta \(0<s<5\). Nesse intervalo o fundo acelera, a densidade é positiva, os coeficientes cinéticos são positivos e os dois modos locais não apresentam instabilidade de gradiente nem velocidade superluminal no truncamento.

## 6. Interpretação e limite

Este resultado é uma caracterização algébrica completa das condições especificadas para o modelo truncado \(F(I_1,I_2)\), no limite local de gravidade desacoplada. Ele demonstra que a janela não é vazia e que pode persistir durante uma faixa finita de expansão.

Não demonstra:
- estabilidade após incluir lapse e shift;
- estabilidade do modo escalar gravitacional;
- estabilidade vetorial/tensorial na EFT deformada;
- causalidade da completude UV;
- hierarquia entre frequência física e cutoff;
- validade até 1 nm ou ausência de forte acoplamento.

## 7. Próximo passo

Derivar a ação escalar quadrática ADM acoplada à gravidade para a mesma função \(F(I_1,I_2)\), começando no domínio interior acima. A eliminação explícita das variáveis auxiliares deverá mostrar se a janela local sobrevive como região saudável dos graus de liberdade físicos.
