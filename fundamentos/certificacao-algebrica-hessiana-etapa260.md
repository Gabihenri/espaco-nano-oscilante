# Certificação algébrica da Hessiana no instante de referência — Etapa 260

## Fundo exato
Em t=0:
\[
a=1,\ H=3/10,\ \dot\phi=\sqrt{2/5},\
V=7/100,\ V_\phi=-\frac9{10}\sqrt{\frac25},\ V_{\phi\phi}=8/5,\
V_{\phi\phi\phi}=\frac9{10\sqrt{2/5}},\ \kappa=1.
\]

## Identidade polinomial
Com multiplicadores independentes x,y,z,h:
\[
\widehat W=I+xA_p+yA_q+zA_r+hA_h.
\]
A dependência linear em h é mantida; a ausência de termos cruzados e de grau dois ou superior é verificada por derivadas simbólicas exatas do modelo. O coeficiente tensorial inclui entrada simétrica não nula de valor \(-1/900\).

## Certificado racional
Para cada \(A_i\), calcula-se exatamente \(s_i=\sum_{m,n}(A_i)_{mn}^2\) e constrói-se um racional \(U_i>0\) com a verificação exata \(U_i^2-s_i\geq0\). Definindo \\(C=U_p+U_q+U_r+U_h=30039/500000\\) e \\(r=1/(2C)=250000/30039\\), no cubo \\(|x|,|y|,|z|,|h|\\leq r\\):
\[
\lambda_{\min}(\widehat W)\geq1-rC=\frac12.
\]
O multiplicador h participa do cubo e de sua majorante, pois a Hessiana depende linearmente dele.

## Revalidação após a Etapa 263
A auditoria de consistência do fundo identificou que os valores anteriores \(V_\phi=0\) e \(V_{\phi\phi\phi}=0\) não eram compatíveis com o fundo temporal. O verificador da Etapa 260 foi corrigido para usar os valores acima, obtidos pela regra da cadeia no modelo autoconsistente. A CI de revalidação `49695696149` passou com seis testes. Os quatro \(\|A_i\|_F^2\), os majorantes racionais, \(C\), o raio \(r\) e a cota \(1/2\) permaneceram numericamente e simbolicamente idênticos após a substituição correta.

## Alcance
Certificação algébrica exata no instante t=0, para o modelo e truncagem codificados. Não se estende automaticamente a outros tempos, amplitudes físicas, tríades, polarizações ou estabilidade dinâmica completa. A equivalência ADM completa versus ação cúbica permanece em aberto.


Os majorantes usados são:
\[
U_p=\frac{5739}{250000},\quad
U_q=\frac{15639}{10^6},\quad
U_r=\frac{19911}{10^6},\quad
U_h=\frac{393}{250000}.
\]
A cota inferior obtida é exatamente \(1/2\).
