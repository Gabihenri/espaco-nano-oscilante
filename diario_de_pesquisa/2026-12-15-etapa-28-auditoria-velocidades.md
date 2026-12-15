# Auditoria de sinal das velocidades e evolução do exemplo acelerado

**Etapa 28 — correção formal das etapas 26–27.**

## 1. Erro identificado

A ação quadrática local foi escrita na forma
\[
\mathcal L_2=A\dot\pi^2+Ck^2\pi^2,
\qquad A=-f.
\]
A equação de movimento dá
\[
A\ddot\pi-Ck^2\pi=0,
\qquad \omega^2=-\frac{C}{A}k^2.
\]
Como \(A=-f\), segue
\[
\boxed{c^2=\frac{C}{f},}
\]
não \(-C/f\).

Os coeficientes espaciais são
\[
C_T=f+2y,\qquad C_L=f+4(x+y),
\]
com \(x=c_1b/\Lambda^4\), \(y=c_2b/\Lambda^4\) e
\[
f=-\frac12+6x+2y.
\]
As velocidades corretas são
\[
\boxed{c_T^2=1+\frac{2y}{f},\qquad
c_L^2=1+\frac{4(x+y)}{f}.}
\]

## 2. O que muda e o que permanece

Para ausência de ghost, continua necessário \(f<0\). Com essa condição, ausência de instabilidade de gradiente requer
\[
C_T<0,\quad C_L<0,
\]
ou seja,
\[
6x+4y<\frac12,\qquad
10x+6y<\frac12.
\]
As desigualdades de ghost e gradiente da etapa 26 permanecem corretas. O erro estava na conversão dos coeficientes em velocidades e na interpretação de subluminalidade.

Com \(f<0\), as condições adicionais \(c_T^2\le1\) e \(c_L^2\le1\), neste truncamento local, são
\[
y\ge0,\qquad x+y\ge0.
\]

## 3. Reavaliação do exemplo da etapa 27

Para
\[
x=0.01,\qquad y=-0.02,
\]
temos
\[
f=-0.48,\qquad C_T=C_L=-0.52.
\]
Logo
\[
\boxed{c_T^2=c_L^2=\frac{13}{12}\simeq1.0833.}
\]
O ponto satisfaz as condições locais de ausência de ghost e gradiente e produz aceleração do fundo para \(\Lambda=0\), mas suas velocidades são superluminais neste truncamento. Ele não é um exemplo subluminal.

## 4. Evolução cosmológica desse exemplo

Defina
\[
s=\left(\frac{a_0}{a}\right)^2,
\quad x=0.01s,\quad y=-0.02s.
\]
Então
\[
f(s)=-\frac12+0.02s,
\qquad
C_T(s)=C_L(s)=-\frac12-0.02s.
\]
As condições locais de ghost e gradiente são satisfeitas para
\[
0<s<25.
\]
As velocidades são
\[
\boxed{
c_T^2(s)=c_L^2(s)=
\frac{0.5+0.02s}{0.5-0.02s}
}
\]
e são maiores que um para todo \(s>0\) nesse intervalo. Quando \(s\to25^-\), o coeficiente cinético tende a zero e as velocidades divergem. A descrição perturbativa perde controle antes de alcançar a degenerescência.

A aceleração é
\[
\frac{\ddot a}{a}=0.01s\frac{b}{M_{\rm Pl}^2}>0,
\]
e
\[
\rho=b(1.5-0.03s)>0
\]
para \(s<50\). Logo, no intervalo \(0<s<25\), coexistem densidade positiva, aceleração e estabilidade local de ghost/gradiente, mas não subluminalidade.

## 5. Existe uma região local acelerada e subluminal?

Sim. As desigualdades não formam um conjunto vazio. Um ponto simples é
\[
x=0.01,\qquad y=0.
\]
Nesse ponto:
\[
f=-0.44,\quad C_T=-0.44,\quad C_L=-0.40,
\]
\[
c_T^2=1,\qquad c_L^2=\frac{10}{11}\simeq0.9091,
\]
\[
3x+y=0.03>0,\qquad \rho/b=1.41>0.
\]
Portanto, no limite local desacoplado, esse ponto satisfaz aceleração do fundo, ausência de ghost, ausência de instabilidade de gradiente e velocidades não superiores à unidade. Isso é apenas uma janela algébrica local, não estabilidade gravitacional completa.

Ao longo da evolução, tome \(x=0.01s\), \(y=0\), com \(s=(a_0/a)^2\). Então
\[
f=-0.5+0.06s,\qquad C_L=-0.5+0.10s.
\]
As condições cinética e longitudinal são satisfeitas para \(0<s<5\). Nesse intervalo,
\[
c_L^2=\frac{0.5-0.10s}{0.5-0.06s}
\]
fica entre zero e um; o modo transversal tem \(c_T^2=1\), e a aceleração permanece positiva. A janela local persiste durante esse intervalo de expansão, mas sua validade cosmológica completa não foi demonstrada.

## 6. Interpretação cautelosa

Velocidade de fase/grupo superluminal em uma EFT truncada é um alerta que merece análise, mas não prova isoladamente violação causal da teoria completa. A conclusão depende da dispersão, da definição do cone efetivo, da validade da expansão derivativa e das condições de completude UV. Não há, neste trabalho, demonstração de uma completude UV.

Também não se pode concluir que o exemplo seja fisicamente viável apenas porque passa pelos testes locais de ghost e gradiente: ainda faltam os modos gravitacionais acoplados e a escala de forte acoplamento.

## 7. Correções documentais realizadas

Foram atualizados:
- `modelo/estabilidade-local-eft-minima-fonons.md`: sinal correto das velocidades;
- `modelo/fundo-cosmologico-e-janela-acelerada-eft.md`: velocidades e classificação do exemplo corrigidas.

A etapa 27 não deve mais ser citada como demonstração de uma janela subluminal para \(x=0.01,y=-0.02\). O resultado mais restrito é a coexistência de aceleração e condições locais de ausência de ghost/gradiente, com propagação superluminal no exemplo escolhido. A janela subluminal é ilustrada separadamente por \(x=0.01,y=0\).

## 8. Próximo passo

Derivar a ação escalar quadrática com gravidade dinâmica para a EFT mínima. Lapse e shift devem ser eliminados pelas restrições ADM antes de declarar os sinais cinéticos dos graus de liberdade físicos. A região local identificada é apenas um ponto de partida para esse cálculo.
