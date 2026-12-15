# Etapa 138 — coeficiente exato do vértice direito

## 1. Estado inicial

HEAD inicial confirmado em \`main\`: \`80bf82b86cc21173c047def6d92aa99573b348a0\`.
Relidos os três artefatos da Etapa 137 e as fórmulas das Etapas 127 e 136.

## 2. Derivação exata de B

Na família em estudo, \(c_1=1\), \(c_2=t=-1-\varepsilon\), logo
\[
c_1+c_2=-\varepsilon.
\]
A fatorização previamente obtida para o vértice direito é
\[
V_R=24i(a^2-1)(c_1+c_2)\lambda(1-\lambda)Q^3.
\]
Com \(a^2=1/3\), resulta
\[
\frac{V_R}{i\varepsilon}
=16\lambda(1-\lambda)Q^3.
\]
Na fronteira, \(\lambda\to S_*/Q\), onde
\[
S_*=\frac{400\sqrt3-569}{230},\qquad Q=\frac7{10}.
\]
Portanto
\[
B=16\frac{S_*}{Q}\left(1-\frac{S_*}{Q}\right)Q^3
=16S_*(Q-S_*)Q.
\]
A simplificação exata fornece
\[
\boxed{B=-\frac{2507036}{13225}
+\frac{290976\sqrt3}{2645}}.
\]
Numericamente,
\[
B=0.97467515431441941831464146163051714311897978553093\ldots.
\]
Esse valor coincide com o limite numérico independente observado na Etapa 137.

## 3. O coeficiente A

Permanece o candidato
\[
A=13.34130768862018005147268858071492461136\ldots
\]
para \(V'_L/(i\varepsilon)\). Ainda não há uma expressão algébrica certificada para \(A\). A expressão exata de \(B\), por si só, não prova a expansão completa de \(V'_L\) nem a ordem do produto.

## 4. Consequência condicional

Se o limite \(A\) existir com o valor candidato, então
\[
N'_L=V'_LV_R
=-AB\,\varepsilon^2+o(\varepsilon^2).
\]
A conclusão permanece condicional até a derivação de \(A\).

## 5. Classificação

- **Demonstrado algebricamente:** expressão exata de \(B\), a partir da fatorização da Etapa 127 e do limite cinemático da Etapa 136.
- **Verificação numérica:** concordância de \(B\) com a sequência de alta precisão da Etapa 137.
- **Conjectural:** valor e existência do limite \(A\), e portanto o coeficiente exato do produto.
- **Em aberto:** expansão simbólica de \(V'_L\), certificado intervalar e sinal global.

## 6. Próxima etapa

Derivar \(A\) diretamente do vértice esquerdo, usando diferenciação em \(\theta\) antes da passagem ao limite \(z\to0^+\). A normalização das polarizações internas deve ser tratada em uma base local regular, evitando expandir a expressão integral não simplificada.
