# Resíduo gravitacional e backreaction da modulação periódica

## 1. Definição do teste

Considere o background exato de três campos lineares \(\bar\chi^I=qx^I\) e a modulação
\[
\varphi^I=A(t)\cos(kx^I).
\]
A amplitude satisfaz
\[
\ddot A+3H\dot A+(k^2/a^2)A=0.
\]
O campo completo é \(\chi^I=\bar\chi^I+\epsilon\varphi^I\).

## 2. A equação de campo não é o problema em primeira ordem

Por linearidade da equação de Klein-Gordon sem potencial,
\[
\Box(\bar\chi^I+\epsilon\varphi^I)
=\Box\bar\chi^I+\epsilon\Box\varphi^I=0
\]
no FLRW prescrito. A equação de matéria é satisfeita exatamente para esse campo nesse espaço-tempo fixo.

## 3. O problema aparece nas equações de Einstein

O tensor energia-momento tem expansão
\[
T_{\mu\nu}=\bar T_{\mu\nu}
+\epsilon\,\delta T_{\mu\nu}
+\epsilon^2 T^{(2)}_{\mu\nu}.
\]
O termo linear é periódico e, em geral, não nulo localmente. Por exemplo,
\[
\delta T_{00}=\frac{q}{a^2}\sum_I[-kA\sin(kx^I)].
\]
Assim, a métrica FLRW sem perturbação deixa de resolver Einstein em ordem \(\epsilon\). É necessário resolver
\[
\delta G_{\mu\nu}[h]+\Lambda h_{\mu\nu}
=8\pi G\delta T_{\mu\nu},
\]
com uma escolha de gauge e condições iniciais que satisfaçam as restrições.

## 4. Média e ordem quadrática

A média espacial do termo linear em um domínio contendo períodos completos é zero para \(\delta T_{00}\), mas
\[
\langle T_{00}^{(2)}\rangle
=\frac34\left(\dot A^2+\frac{k^2}{a^2}A^2\right)>0
\]
para uma modulação não trivial. A energia média de segunda ordem altera a fonte homogênea. Além disso, produtos de termos lineares com a perturbação métrica contribuem para a equação média de segunda ordem; portanto, a expressão acima não é, sozinha, a backreaction gravitacional completa.

## 5. Hierarquia de cálculo necessária

1. Resolver as perturbações de Einstein em ordem \(\epsilon\), incluindo vínculos \(00\) e \(0i\).
2. Verificar conservação covariante e propagação dos vínculos.
3. Calcular o tensor completo de ordem \(\epsilon^2\), incluindo termos métricos.
4. Projetar a equação de segunda ordem sobre o setor homogêneo e sobre os harmônicos periódicos.
5. Determinar se a correção média pode ser absorvida em uma correção de \(a(t)\) e se surgem anisotropias residuais.

Uma média espacial nula da perturbação linear não garante solução FLRW na ordem seguinte.
