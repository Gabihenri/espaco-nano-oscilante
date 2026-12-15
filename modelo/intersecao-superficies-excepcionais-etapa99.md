# Etapa 99 — interseção das superfícies excepcionais

## 1. Interseção algébrica

As superfícies são
\[
\mathcal B=2c_1(a^2+1)+c_2(3-a^2)=0,
\qquad c_1+c_2=0.
\]
Substituindo (c_2=-c_1):
\[
\mathcal B=c_1(3a^2-1).
\]
Assim, para (c_1\ne0), a interseção exige
\[
\boxed{a=c_L=1/\sqrt3.}
\]
Se (c_1=0), então (c_2=0) e ambas as superfícies são satisfeitas para qualquer (a); trata-se do caso degenerado sem interações cúbicas e quárticas nesse truncamento.

## 2. Comparação independente dos coeficientes

Substituímos (a=1/\sqrt3) nas fórmulas gerais de (C_{\mathcal B}) (etapa 97) e (C_-) (etapa 98). A diferença simplifica identicamente a zero.

O coeficiente comum é
\[
\boxed{
C_{\cap}=
-\frac{96c_1}{
\ell^2 Z^3(3b-\sqrt3)^2(3b+\sqrt3)^3}
\left[
-\sqrt3\ell Z(3b^2-1)^2
+c_1q^2(36\sqrt3 b^2+96b-12\sqrt3)
\right].
}
\]
Aqui (b=c_T), (\ell=\Lambda_{\rm EFT}^4), e
\[
\mathcal M_t=C_{\cap}s+o(s).
\]

## 3. Cancelamento adicional

Para (b>a=1/\sqrt3), o fator
(36\sqrt3 b^2+96b-12\sqrt3) é positivo. Para (c_1\ne0), o coeficiente linear zera exatamente quando
\[
\boxed{
\frac{c_1q^2}{\ell Z}
=
\frac{\sqrt3(3b^2-1)^2}
{36\sqrt3 b^2+96b-12\sqrt3}.
}
\]
Esta é uma condição de cancelamento do coeficiente líder na expansão frontal. Não prova que a amplitude inteira seja nula: seria necessário calcular o próximo termo da expansão, (O(s^3)) ou outro termo permitido pela estrutura analítica.

Para (b\in(1/\sqrt3,1)), a condição é algebricamente regular. Sua compatibilidade com as restrições físicas completas da EFT, incluindo estabilidade gravitacional e validade perturbativa, ainda precisa ser examinada.

## 4. Auditoria e classificação

O verificador reconstrói as expressões (C_{\mathcal B}) e (C_-) a partir dos polinômios publicados nas etapas 97 e 98, prova a igualdade exata na interseção e confirma a condição de cancelamento.

- **Demonstrado algebricamente:** a interseção não degenerada exige (c_L^2=1/3).
- **Demonstrado algebricamente:** os coeficientes das etapas 97 e 98 coincidem na interseção.
- **Demonstrado algebricamente:** condição necessária e suficiente para (C_{\cap}=0) sob (c_1\ne0), (b>1/\sqrt3), (ell Z\ne0).
- **Em aberto:** próximo coeficiente da expansão no locus de cancelamento; compatibilidade com a janela de estabilidade completa; loops, unitariedade e validade perturbativa.
