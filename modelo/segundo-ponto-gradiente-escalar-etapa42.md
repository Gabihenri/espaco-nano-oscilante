# Segundo ponto da EFT: persistência do sinal de gradiente escalar

**Etapa 42 — teste independente dentro da janela acelerada e localmente subluminal.**

## 1. Escolha do ponto

Escolhemos
\[
x=\frac{c_1b}{\Lambda_{\rm EFT}^4}=\frac1{200},
\qquad
y=\frac{c_2b}{\Lambda_{\rm EFT}^4}=\frac1{100},
\]
com \(\Lambda=0\), \(M_{\rm Pl}=b=q=1\). Esse ponto é distinto do benchmark da etapa 41.

Os parâmetros de fundo são
\[
f=-\frac9{20},\qquad
F_0=-\frac{57}{40},\qquad
H^2=\frac{19}{40},
\]
\[
C_E=\frac{129}{400}>0.
\]
A aceleração ocorre porque
\[
3x+y=\frac1{40}>0.
\]
As velocidades locais desacopladas são
\[
c_T^2=1+\frac{2y}{f}=\frac{43}{45},
\qquad
c_L^2=1+\frac{4(x+y)}{f}=\frac{13}{15}.
\]
Ambas são positivas e menores que um. Também \(f<0\), satisfazendo o critério cinético local de ausência de ghost.

## 2. Ação escalar reduzida

Com
\[
r=\frac{k^2}{a^2b}\ge0,
\]
a ação reduzida corrigida das etapas 39–40 assume
\[
\mathcal L_{\rm red}^{(2)}=K(r)\dot u^2+\mathcal G(r)u^2,
\]
onde
\[
\boxed{K(r)=\frac9{20r+27}>0,}
\]
\[
\boxed{
\mathcal G(r)=
\frac{3(17200r^2+63240r+57267)}
{400(20r+27)^2}>0.
}
\]
A positividade é explícita para todo \(r\ge0\). A equação do modo é
\[
\ddot u+\frac{\dot K}{K}\dot u-\frac{\mathcal G}{K}u=0.
\]

## 3. Limite de grande momento

A assíntota é
\[
K(r)\sim\frac9{20r},\qquad
\mathcal G(r)\longrightarrow\frac{129}{400}.
\]
Portanto
\[
\frac{\mathcal G}{K}
\sim\frac{43}{60}r.
\]
Na parte principal da equação, dentro de uma eventual janela sub-horizonte e abaixo do cutoff,
\[
\omega^2\simeq-\frac{43}{60}\frac{p_{\rm phys}^2}{b}
\quad (b=1).
\]
O sinal é novamente o de uma instabilidade de gradiente, com
\[
\boxed{c_{\rm efetivo}^2=-\frac{43}{60}.}
\]

No limite formal \(r\to0\),
\[
K(0)=\frac13,\qquad
\mathcal G(0)=\frac{707}{1200}.
\]
Como antes, isso não substitui uma análise separada do modo exatamente homogêneo.

## 4. O que o segundo ponto estabelece

O segundo ponto também tem:
- aceleração de fundo;
- \(f<0\) e coeficiente cinético reduzido positivo;
- velocidades locais desacopladas positivas e subluminais;
- coeficiente \(\mathcal G(r)>0\) na ação reduzida;
- sinal de gradiente adverso na assíntota de grande momento.

Logo, a instabilidade não é peculiar ao primeiro conjunto de parâmetros testado. Dois pontos distintos da janela apresentam o mesmo problema.

## 5. Resultado algébrico mais geral

Na normalização \(M_{\rm Pl}=b=1\), \(\Lambda=0\), a assíntota de grande \(r\) das fórmulas reduzidas é
\[
K\sim-\frac f r,\qquad \mathcal G\longrightarrow C_E,
\]
de modo que
\[
c_{\rm eff}^2=\lim_{r\to\infty}
\left(-\frac{\mathcal G}{Kr}\right)
=\frac{C_E}{f}.
\]
Para a EFT quadrática considerada,
\[
C_E=\frac{1+22x+18y}{4}.
\]
Na região local usada nas etapas 29 e 41,
\[
y\ge0,\qquad x>-\frac y3,\qquad f<0.
\]
Então
\[
1+22x+18y>
1+\frac{32}{3}y>0,
\]
portanto \(C_E>0\) e
\[
\boxed{c_{\rm eff}^2=\frac{C_E}{f}<0}
\]
em toda essa região, **desde que as fórmulas da ação reduzida e o limite de grande momento permaneçam dentro do regime de validade do truncamento**.

Esta é uma conclusão analítica condicional mais forte que os dois exemplos numéricos. Não prova que o regime assintótico esteja abaixo do cutoff físico.

## 6. Limite de validade e questões abertas

A EFT só pode ser usada para frequências e momentos abaixo de seu cutoff apropriado. Não temos ainda uma normalização física de \(\Lambda_{\rm EFT}\), nem demonstramos uma hierarquia
\[
H\ll p_{\rm phys}\ll\Lambda_{\rm EFT}
\]
na qual a assíntota negativa já esteja estabelecida. Operadores de ordem superior podem modificar a dispersão antes desse regime.

Assim, o resultado atual é: **a EFT mínima quadrática, dentro da redução calculada, tem sinal de gradiente adverso na assíntota formal para toda a janela local acelerada considerada**. A afirmação física sobre uma instabilidade observável exige a auditoria do cutoff e dos operadores superiores.

## 7. Reprodutibilidade e próxima etapa

O script verificadores/verificar_segundo_ponto_gradiente_etapa42.py usa racionais exatos e verifica \(K(r)\), \(\mathcal G(r)\), os limites e as identidades do fundo.

Próximo: auditar dimensionalmente o cutoff e a escala de fundo, determinar se há uma janela sub-horizonte dentro da EFT, e avaliar se operadores superiores podem inverter o sinal antes que a aproximação assintótica seja atingida.
