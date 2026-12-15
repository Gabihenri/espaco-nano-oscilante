# Ação escalar ADM total da EFT mínima: soma dos setores e restrições

**Etapa 33 — combinação das expansões gravitacional e material, com auditoria das equações de fundo.**

## 1. Escopo e convenções

Usamos
\[
S=\frac{M_{\rm Pl}^2}{2}\int d^4x\sqrt{-g}(R-2\Lambda)
+\int d^4x\sqrt{-g}\,F(I_1,I_2),
\]
\[
F=-\frac12 I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2
+\frac{c_2}{\Lambda_{\rm EFT}^4}I_2,
\qquad \bar\chi^I=qx^I.
\]
Para evitar colisão de notação, \(\Lambda\) sem subscrito denota a constante cosmológica; \(\Lambda_{\rm EFT}\) é a escala de corte da EFT. Definimos
\[
b=\frac{q^2}{a^2},\quad
f=-\frac12+\frac{(6c_1+2c_2)b}{\Lambda_{\rm EFT}^4},
\]
\[
F_0=-\frac32b+\frac{(9c_1+3c_2)b^2}{\Lambda_{\rm EFT}^4},
\quad
L=a^{-2}\partial^2\beta.
\]
A parametrização é \(N=1+\alpha\), \(N_i=\partial_i\beta\),
\(h_{ij}=a^2e^{2\zeta}\delta_{ij}\).

## 2. Fundo e equações de consistência

Para esse fundo,
\[
\rho=-F_0,\qquad p=F_0-2bf,
\]
e as equações de Friedmann são
\[
3M_{\rm Pl}^2H^2=M_{\rm Pl}^2\Lambda-F_0,
\qquad
\dot H=\frac{bf}{M_{\rm Pl}^2}.
\]
A segunda relação equivale a \(-2M_{\rm Pl}^2\dot H=\rho+p\), pois
\(\rho+p=-2bf\). Essas relações são usadas somente depois de somar os setores.

## 3. Soma quadrática antes de simplificar pelo fundo

Da etapa 32 auditada, da etapa 31 e da etapa 30:
\[
\begin{aligned}
S^{(2)}=\int dt\,d^3x\,a^3\bigg\{&
M_{\rm Pl}^2\left[
-3\dot\zeta^2+2\dot\zeta L+4H\zeta L-2\alpha L
+6H\alpha\dot\zeta-18H\zeta\dot\zeta\right.\\
&\left.\qquad
-\frac{27}{2}H^2\zeta^2+9H^2\alpha\zeta
-3H^2\alpha^2
+\frac{(\partial_i\zeta)^2}{a^2}
+\frac{2\partial_i\alpha\partial_i\zeta}{a^2}
\right]\\
&-\frac{9}{2}M_{\rm Pl}^2\Lambda\zeta^2
-3M_{\rm Pl}^2\Lambda\alpha\zeta
+C_{\zeta\zeta}\zeta^2+C_{\alpha\zeta}\alpha\zeta
-\frac{fb}{a^2}(\partial_i\beta)^2
\bigg\},
\end{aligned}
\]
onde
\[
C_{\zeta\zeta}=\frac92F_0-12bf+
\frac{(36c_1+12c_2)b^2}{\Lambda_{\rm EFT}^4},
\qquad
C_{\alpha\zeta}=3F_0-6bf.
\]
Nesta expressão, ainda não foram integrados por partes os termos temporais nem usados os vínculos.

## 4. Termos lineares: teste independente do fundo

A expansão de primeira ordem, antes da integração temporal, é
\[
S^{(1)}=\int dt\,d^3x\,a^3
\left[
(3M_{\rm Pl}^2H^2-M_{\rm Pl}^2\Lambda+F_0)\alpha
-6M_{\rm Pl}^2H\dot\zeta
+\mathcal C_\zeta\zeta
\right],
\]
com
\[
\mathcal C_\zeta=
-9M_{\rm Pl}^2H^2-3M_{\rm Pl}^2\Lambda
+3F_0-6bf.
\]
Integrando o termo \(-6M_{\rm Pl}^2H\dot\zeta\) por partes no tempo, o coeficiente total de \(\zeta\) passa a
\[
6M_{\rm Pl}^2\dot H+9M_{\rm Pl}^2H^2
-3M_{\rm Pl}^2\Lambda+3F_0-6bf.
\]
As duas equações de fundo acima anulam tanto o coeficiente de \(\alpha\) quanto o de \(\zeta\). Este é um controle importante da expansão quadrática.

## 5. Forma quadrática após integração temporal e uso do fundo

Integramos \(-18M_{\rm Pl}^2H\zeta\dot\zeta\) por partes no tempo e aplicamos as duas relações de fundo. A ação torna-se
\[
\boxed{
\begin{aligned}
S^{(2)}=\int dt\,d^3x\,a^3\bigg\{&
M_{\rm Pl}^2\left[
-3\dot\zeta^2+2\dot\zeta L+4H\zeta L-2\alpha L
+6H\alpha\dot\zeta
-3H^2\alpha^2\right.\\
&\left.\qquad
+\frac{(\partial_i\zeta)^2}{a^2}
+\frac{2\partial_i\alpha\partial_i\zeta}{a^2}
\right]
-6bf\,\alpha\zeta\\
&+\left[-3bf+
\frac{(18c_1+6c_2)b^2}{\Lambda_{\rm EFT}^4}\right]\zeta^2
-\frac{fb}{a^2}(\partial_i\beta)^2
\bigg\}.
\end{aligned}
}
\]
A integração espacial do termo misto pode ser escrita como
\[
\frac{2M_{\rm Pl}^2}{a^2}\partial_i\alpha\partial_i\zeta
=-\frac{2M_{\rm Pl}^2}{a^2}\alpha\partial^2\zeta
\]
sob condições de contorno apropriadas.

## 6. Restrições lineares de shift e lapse

Para modos espaciais não homogêneos (\(k\ne0\)), a variação em relação a \(\beta\) dá
\[
\boxed{
M_{\rm Pl}^2(\dot\zeta+2H\zeta-\alpha)+fb\,\beta=0.
}
\]
A variação em relação a \(\alpha\), após integrar o termo \(\partial_i\alpha\partial_i\zeta\) por partes, fornece
\[
\boxed{
-2M_{\rm Pl}^2L+6M_{\rm Pl}^2H\dot\zeta
-6bf\,\zeta-6M_{\rm Pl}^2H^2\alpha
-\frac{2M_{\rm Pl}^2}{a^2}\partial^2\zeta=0.
}
\]
Essas são as restrições lineares para os modos \(k\ne0\), sob a parametrização e convenções declaradas. O modo \(k=0\) requer tratamento separado: a equação obtida dividindo por \(\partial^2\) não se aplica.

## 7. O que foi estabelecido e o que permanece aberto

**Estabelecido nesta etapa:**
- soma explícita dos três setores da ação;
- cancelamento dos termos lineares usando as equações de fundo;
- ação quadrática total antes e depois de integração temporal;
- equações variacionais lineares de shift e lapse para \(k\ne0\).

**Ainda não estabelecido:**
- solução simultânea das restrições para \(\alpha\) e \(\beta\);
- ação reduzida apenas em \(\zeta\);
- coeficiente cinético e dispersão do modo escalar físico;
- estabilidade escalar acoplada em todo o espaço de parâmetros;
- validade da EFT para frequências e números de onda próximos ao cutoff.

A próxima etapa deve resolver as duas restrições em Fourier para \(k\ne0\), inserir a solução na ação e verificar o resultado por substituição direta nas equações variacionais. Não se deve inferir estabilidade apenas pelo sinal de \(-3\dot\zeta^2\) antes da eliminação das variáveis auxiliares.
