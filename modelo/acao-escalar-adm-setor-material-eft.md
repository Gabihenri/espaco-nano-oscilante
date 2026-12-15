# Setor material escalar em gauge unitário: expansão ADM até segunda ordem

**Etapa 30 — contribuição explícita da EFT mínima à ação escalar quadrática.**

## 1. Objetivo e escopo

Consideramos a EFT
\[
F(I_1,I_2)=-\frac12 I_1+
\frac{c_1}{\Lambda^4}I_1^2+
\frac{c_2}{\Lambda^4}I_2,
\]
com
\[
B^{IJ}=g^{\mu\nu}\partial_\mu\chi^I\partial_\nu\chi^J,
\quad I_1=\operatorname{Tr}B,\quad I_2=\operatorname{Tr}(B^2),
\]
e fundo \(\bar\chi^I=qx^I\).

Nesta etapa calculamos explicitamente a contribuição da matéria à ação escalar quadrática usando ADM e gauge unitário. Ainda não somamos a expansão quadrática gravitacional completa; portanto, não eliminamos lapse e shift nem afirmamos estabilidade física acoplada.

## 2. Parametrização ADM e escolha de gauge

A decomposição ADM é
\[
ds^2=-N^2dt^2+h_{ij}(dx^i+N^idt)(dx^j+N^jdt).
\]
Fixamos as três perturbações dos campos por difeomorfismos espaciais:
\[
\chi^I=qx^I.
\]
No setor escalar, escolhemos
\[
N=1+\alpha,\qquad N_i=\partial_i\beta,
\qquad h_{ij}=a^2e^{2\zeta}\delta_{ij}.
\]
Aqui \(\alpha\) é o lapse perturbado, \(\beta\) o potencial de shift e \(\zeta\) a curvatura escalar espacial. Esta é uma escolha de gauge; não se deve adicionar simultaneamente uma perturbação escalar espacial independente em \(h_{ij}\).

Com \(N^i=h^{ij}N_j\), temos
\[
B^{IJ}=q^2(h^{IJ}-N^IN^J/N^2).
\]
Definindo \(b=q^2/a^2\), até segunda ordem:
\[
B^{IJ}=b\left[
(1-2\zeta+2\zeta^2)\delta^{IJ}
-\frac{1}{a^2}\partial^I\beta\partial^J\beta
\right]+O(3).
\]
A contribuição do shift começa quadraticamente, pois o fundo tem \(N^i=0\).

## 3. Expansão de F

No fundo:
\[
I_{1,0}=3b,\qquad I_{2,0}=3b^2,
\]
\[
F_0=-\frac32b+\frac{(9c_1+3c_2)b^2}{\Lambda^4}.
\]
A derivada matricial no fundo é
\[
F_{,B^{IJ}}=f\delta_{IJ},\qquad
f=-\frac12+\frac{(6c_1+2c_2)b}{\Lambda^4}.
\]
Usando a expansão de Taylor de \(F\):
\[
F=F_0-6bf\zeta+6bf\zeta^2
+\frac{(36c_1+12c_2)b^2}{\Lambda^4}\zeta^2
-\frac{fb}{a^2}(\partial_i\beta)^2+O(3).
\]
Os termos indicados como \(O(3)\) são de ordem cúbica ou superior nas perturbações.

## 4. Multiplicação pelo volume ADM

O determinante é
\[
N\sqrt h=a^3(1+\alpha)e^{3\zeta}
=a^3\left[1+\alpha+3\zeta+
\frac92\zeta^2+3\alpha\zeta\right]+O(3).
\]
Multiplicando por \(F\) e retendo os termos quadráticos, obtemos
\[
\boxed{
S_{m,s}^{(2)}=\int dt\,d^3x\,a^3
\left[
C_{\zeta\zeta}\zeta^2+
C_{\alpha\zeta}\alpha\zeta
-\frac{fb}{a^2}(\partial_i\beta)^2
\right],
}
\]
com
\[
\boxed{
C_{\zeta\zeta}=\frac92F_0-12bf+
\frac{(36c_1+12c_2)b^2}{\Lambda^4},
}
\]
\[
\boxed{
C_{\alpha\zeta}=3F_0-6bf.
}
\]
Não aparece termo \(\alpha^2\) no setor material nesta gauge e para esta classe \(F(B)\). Também não aparece termo \(\dot\zeta\) na ação material: as velocidades gravitacionais entram pela ação ADM de Einstein-Hilbert.

Como controle, no limite canônico \(c_1=c_2=0\):
\[
C_{\zeta\zeta}=-\frac34b,\qquad
C_{\alpha\zeta}=-\frac32b,\qquad
- fb=\frac b2.
\]
Esses coeficientes também são obtidos diretamente de
\[
N\sqrt h F=-\frac32a^3b(1+\alpha)e^{\zeta}
\]
quando o shift é nulo.

## 5. Relação com as condições locais anteriores

O coeficiente \(f\) que aparece no termo quadrático do shift é o mesmo derivado na análise local dos fônons. Isso fornece uma ligação entre o cálculo em gauge unitário e a resposta cinética/transversal encontrada no limite desacoplado.

Entretanto, o termo de shift material não é, por si só, o coeficiente cinético de um grau de liberdade físico. O shift é auxiliar e mistura-se com os termos gravitacionais. Seu efeito só pode ser avaliado após somar a ação de Einstein-Hilbert e resolver a restrição de momento.

Da mesma forma, o termo \(C_{\alpha\zeta}\alpha\zeta\) não determina sozinho a dinâmica de \(\zeta\). O lapse é auxiliar e sua equação depende da ação total.

## 6. O que foi efetivamente estabelecido

**Derivado nesta etapa:**
- escolha de gauge unitário e parametrização ADM escalar;
- expansão de \(B^{IJ}\) até segunda ordem;
- expansão da função \(F(I_1,I_2)\);
- contribuição material completa até segunda ordem para as variáveis escalares escolhidas;
- controles no limite canônico.

**Ainda não derivado:**
- expansão escalar quadrática de Einstein-Hilbert com todos os termos e convenções;
- equações de restrição do lapse e shift;
- ação reduzida para \(\zeta\);
- matriz cinética física e velocidade do modo escalar gravitacional;
- estabilidade escalar acoplada.

## 7. Próxima etapa

Somar a expansão ADM gravitacional, incluindo \({}^{(3)}R\), \(K_{ij}K^{ij}-K^2\) e o termo cosmológico. Em seguida, usar as equações variacionais de \(\alpha\) e \(\beta\) para eliminá-los. Só depois disso será legítimo classificar o sinal cinético do modo escalar físico.
