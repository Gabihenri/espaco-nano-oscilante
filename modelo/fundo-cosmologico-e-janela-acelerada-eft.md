# Fundo cosmológico e janela local de aceleração na EFT mínima

**Etapa 27 — consistência do fundo Einstein–EFT e exemplo de parâmetros localmente saudável.**

## 1. Modelo e variáveis adimensionais

Mantemos
\[
F=-\frac12 I_1+\frac{c_1}{\Lambda^4}I_1^2+
\frac{c_2}{\Lambda^4}I_2,
\]
com fundo \(\chi^I=qx^I\) e
\[
b=\frac{q^2}{a^2},\qquad
x=\frac{c_1b}{\Lambda^4},\quad
y=\frac{c_2b}{\Lambda^4}.
\]
Os parâmetros \(x,y\) variam com a expansão, pois \(b\propto a^{-2}\), se \(c_i,\Lambda,q\) forem constantes.

O coeficiente que controla a matriz cinética local é
\[
f=-\frac12+6x+2y.
\]

## 2. Fundo Einstein–EFT

No fundo isotrópico, os resultados da etapa anterior podem ser escritos:
\[
\rho=b\left[\frac32-9x-3y\right],
\]
\[
p=b\left[-\frac12-3x-y\right].
\]
A combinação relevante é
\[
\boxed{\rho+p=-2bf=b(1-12x-4y).}
\]
E
\[
\boxed{\rho+3p=-6b(3x+y).}
\]

Para a ação gravitacional \(M_{\rm Pl}^2(R-2\Lambda)/2\), as equações de fundo são
\[
3M_{\rm Pl}^2H^2=M_{\rm Pl}^2\Lambda+\rho,
\]
\[
\dot H=-\frac{\rho+p}{2M_{\rm Pl}^2}
=\frac{bf}{M_{\rm Pl}^2},
\]
\[
\boxed{
\frac{\ddot a}{a}=\frac{\Lambda}{3}
+\frac{b(3x+y)}{M_{\rm Pl}^2}.
}
\]
Assim, para \(\Lambda=0\), o setor de campos produz aceleração do fundo se
\[
3x+y>0.
\]
Isso não significa automaticamente que o modelo seja uma descrição viável de energia escura: estabilidade gravitacional, perturbações completas, amplitude cosmológica e validade da EFT ainda precisam ser estabelecidas.

A conservação do tensor de energia-momento é satisfeita no fundo. Como \(\dot b=-2Hb\), verifica-se identicamente
\[
\dot\rho+3H(\rho+p)=0.
\]
O ansatz de gradientes constantes resolve as equações de campo dos escalares porque o fluxo espacial \(\sqrt{-g}F_{,B^{IJ}}g^{ij}\partial_j\chi^J\) é espacialmente constante no fundo isotrópico.

## 3. Condições locais de estabilidade herdadas da etapa 26

No limite local de gravidade desacoplada, ausência de ghost exige
\[
f<0
\quad\Longleftrightarrow\quad
6x+2y<\frac12.
\]
Ausência de instabilidade de gradiente requer
\[
6x+4y<\frac12
\quad (T),
\]
\[
10x+6y<\frac12
\quad (L).
\]
As velocidades são
\[
c_T^2=1+\frac{2y}{f},\qquad
c_L^2=1+\frac{4(x+y)}{f}.
\]
Para velocidades positivas, as duas condições de gradiente acima devem ser estritas.

Se, adicionalmente, exigirmos neste modelo truncado velocidades não superiores à unidade, com \(f<0\), obtemos
\[
y\ge0,\qquad x+y\ge0.
\]
Essa última exigência é uma condição adicional adotada para explorar uma região subluminal no limite local; não é consequência necessária da ausência de ghosts/gradientes e não substitui uma análise causal da completude UV.

## 4. Exemplo algébrico de uma região não vazia

Escolha ilustrativa em uma época:
\[
x=0.01,\qquad y=-0.02.
\]
Então
\[
f=-0.48<0,
\]
\[
c_T^2=c_L^2=\frac{13}{12}\simeq1.0833.
\]
As três desigualdades cinética/gradiente são satisfeitas. Também temos
\[
\rho=1.47b>0,\qquad p=-0.51b,
\]
e
\[
3x+y=0.01>0.
\]
Portanto, para \(\Lambda=0\), o fundo tem
\[
\frac{\ddot a}{a}=0.01\frac{b}{M_{\rm Pl}^2}>0
\]
naquela época, enquanto os modos longitudinais e transversais do cálculo local têm velocidades positivas, porém superluminais neste truncamento.

Esse exemplo demonstra apenas que as desigualdades algébricas do limite local e a condição de aceleração podem coexistir em um ponto do espaço de parâmetros. Como \(x,y\propto a^{-2}\), a região pode não persistir durante toda a evolução. Não foi demonstrado que as perturbações gravitacionais acopladas sejam saudáveis, nem que a EFT permaneça abaixo do cutoff ao longo da história.

## 5. O que foi verificado e o que permanece aberto

**Verificado algebricamente no fundo:**
- equações de Friedmann e Raychaudhuri com a fonte EFT;
- conservação \(\dot\rho+3H(\rho+p)=0\);
- critério de aceleração;
- existência de um ponto ilustrativo que satisfaz as desigualdades locais de ghost/gradiente e aceleração; ele não satisfaz a condição adicional de subluminalidade.

**Ainda não verificado:**
- matriz cinética completa após eliminar lapse e shift;
- espectro escalar gravitacional e mistura com os fônons;
- setor vetorial e tensorial para \(F(I_1,I_2)\) deformado;
- estabilidade durante a evolução cosmológica, e não apenas em uma época;
- cutoff e escala de forte acoplamento;
- validade na escala física de 1 nm.

## 6. Próxima etapa

A próxima etapa deve derivar a ação escalar quadrática acoplada à gravidade para esta EFT mínima. O lapse e o shift escalar são variáveis auxiliares; devem ser eliminados pelas restrições antes de declarar os sinais cinéticos dos graus de liberdade físicos. O cálculo deve ser feito para \(F(I_1,I_2)\), não reutilizando automaticamente as fórmulas do caso canônico.
