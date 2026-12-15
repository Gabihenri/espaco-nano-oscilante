# Auditoria da ação escalar ADM total: correção algébrica e ressalva de gauge

**Etapa 33 — correção da soma formal e identificação de uma limitação estrutural.**

## 1. Convenções e fundo

Considere formalmente
\[
S=\frac{M_{\rm Pl}^2}{2}\int\sqrt{-g}(R-2\Lambda)
+\int\sqrt{-g}\,F(I_1,I_2),
\]
com \(F=-I_1/2+c_1I_1^2/\Lambda_{\rm EFT}^4+
c_2I_2/\Lambda_{\rm EFT}^4\), \(b=q^2/a^2\), e
\[
f=-\frac12+\frac{(6c_1+2c_2)b}{\Lambda_{\rm EFT}^4},\qquad
F_0=-\frac32b+\frac{(9c_1+3c_2)b^2}{\Lambda_{\rm EFT}^4}.
\]
As equações de fundo usadas são
\[
3M_{\rm Pl}^2H^2=M_{\rm Pl}^2\Lambda-F_0,\qquad
\dot H=\frac{bf}{M_{\rm Pl}^2}.
\]

## 2. Soma formal na parametrização escalar anterior

Usando a expansão extrínseca corrigida da etapa 32, a contribuição espacial da etapa 31 e a contribuição material da etapa 30, a expressão quadrática formal, antes de integrações temporais, é
\[
\begin{aligned}
S^{(2)}=\int a^3dt\,d^3x\bigg\{&
M_{\rm Pl}^2\left[-3\dot\zeta^2+2\dot\zeta L
-2H\alpha L+6H\alpha\dot\zeta-18H\zeta\dot\zeta
-\frac{27}{2}H^2\zeta^2+9H^2\alpha\zeta-3H^2\alpha^2
+\frac{(\partial\zeta)^2}{a^2}
+\frac{2\partial_i\alpha\partial_i\zeta}{a^2}\right]\\
&-\frac92M_{\rm Pl}^2\Lambda\zeta^2
-3M_{\rm Pl}^2\Lambda\alpha\zeta
+C_{\zeta\zeta}\zeta^2+C_{\alpha\zeta}\alpha\zeta
-\frac{fb}{a^2}(\partial_i\beta)^2\bigg\},
\end{aligned}
\]
onde
\[
C_{\zeta\zeta}=\frac92F_0-12bf+
\frac{(36c_1+12c_2)b^2}{\Lambda_{\rm EFT}^4},\qquad
C_{\alpha\zeta}=3F_0-6bf.
\]
Aqui \(L=a^{-2}\partial^2\beta\).

Após integrar \(-18H\zeta\dot\zeta\) por partes no tempo e usar as equações de fundo, a expressão formal simplifica-se para
\[
\begin{aligned}
S^{(2)}=\int a^3dt\,d^3x\bigg\{&
M_{\rm Pl}^2\left[-3\dot\zeta^2+2\dot\zeta L
-2H\alpha L+6H\alpha\dot\zeta-3H^2\alpha^2
+\frac{(\partial\zeta)^2}{a^2}
+\frac{2\partial_i\alpha\partial_i\zeta}{a^2}\right]\\
&-6bf\,\alpha\zeta+
\left[-3bf+\frac{(18c_1+6c_2)b^2}{\Lambda_{\rm EFT}^4}\right]\zeta^2
-\frac{fb}{a^2}(\partial_i\beta)^2\bigg\}.
\end{aligned}
\]
A correção essencial em relação à primeira versão da etapa 33 é
\[
-2\alpha L\quad\longrightarrow\quad-2H\alpha L,
\]
e o termo \(4H\zeta L\) foi removido.

## 3. Restrições formais que resultariam dessa expressão

Se variarmos formalmente a expressão acima em relação a \(\beta\) e \(\alpha\), obtemos, para Fourier \(k\ne0\) e \(p^2=k^2/a^2\):
\[
M_{\rm Pl}^2(\dot\zeta-H\alpha)+fb\beta=0,
\]
\[
2M_{\rm Pl}^2Hp^2\beta+
6M_{\rm Pl}^2H(\dot\zeta-H\alpha)
+2M_{\rm Pl}^2p^2\zeta-6bf\zeta=0.
\]
Essas relações são registradas apenas como consequência algébrica da parametrização formal, não como restrições físicas já validadas.

## 4. Limitação estrutural identificada

A etapa 30 impôs simultaneamente
\[
\chi^I=qx^I
\]
(gauge unitário para os três campos) e
\[
h_{ij}=a^2e^{2\zeta}\delta_{ij}
\]
(remoção do cisalhamento escalar espacial). A primeira condição usa as três difeomorfias espaciais para fixar as perturbações dos três campos. A segunda remove adicionalmente o modo escalar de cisalhamento por uma difeomorfia espacial que já foi utilizada.

Portanto, as duas condições não são, em geral, gauge-fixings independentes admissíveis simultaneamente. A ação escalar obtida nessa parametrização não pode ser considerada uma redução física consistente sem reintroduzir o cisalhamento espacial ou liberar a perturbação longitudinal dos campos.

A aparente eliminação do termo cinético ao substituir as restrições formais é um sinal de alerta compatível com essa sobre-fixação; não é evidência de ausência de um modo escalar físico.

## 5. Conclusão e correção do plano

**Confiável:** as expansões locais de cada setor sob as hipóteses e parametrizações declaradas, após correção dos coeficientes extrínsecos.

**Não validado:** a soma como ação física de um sistema completamente gauge-fixado, as restrições físicas, a ação reduzida e qualquer conclusão de estabilidade escalar cosmológica.

O próximo cálculo deve escolher uma das rotas:
1. gauge unitário \(\chi^I=qx^I\), mantendo o cisalhamento escalar \(E\) em \(h_{ij}\);
2. gauge sem cisalhamento escalar, mantendo a perturbação longitudinal \(\delta\chi^I=\partial^I\pi\).

Só depois de refazer a ação quadrática em uma dessas gauges consistentes será legítimo eliminar lapse e shift e calcular os autovalores cinéticos e a dispersão.
