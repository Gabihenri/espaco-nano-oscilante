# Curvatura extrínseca na parametrização por pullback: fórmula exata e redução geométrica

**Etapa 37 — expressão ADM exata para \(K^i{}_j\) antes da expansão quadrática.**

## 1. Parametrização e convenções

Usamos a extensão não linear da etapa 36:
\[
y^a=x^a+\partial^aE(t,\mathbf x),\qquad
J^a{}_i=\delta^a_i+\partial_i\partial^aE,
\]
\[
h_{ij}=a^2\delta_{ab}J^a{}_iJ^b{}_j.
\]
O lapse e o shift covariante são
\[
N=1+\alpha,\qquad N_i=\partial_i\beta.
\]
Defina
\[
K_{ij}=\frac1{2N}(\dot h_{ij}-D_iN_j-D_jN_i),
\qquad
K^i{}_j=h^{ik}K_{kj}.
\]
A ação ADM cinética é
\[
S_K=\frac{M_{\rm Pl}^2}{2}
\int dt\,d^3x\,N\sqrt h
\left[K^i{}_jK^j{}_i-(K^i{}_i)^2\right].
\]

## 2. Inversa, derivada temporal e conexão

Em notação matricial:
\[
h=a^2J^TJ,\qquad
h^{-1}=a^{-2}J^{-1}J^{-T},
\]
\[
\dot h=a^2[2H J^TJ+\dot J^TJ+J^T\dot J].
\]
Como \(J^a{}_i=\partial_i y^a\) é um Jacobiano, a conexão espacial é
\[
\boxed{
\Gamma^k{}_{ij}=(J^{-1})^k{}_a\,\partial_iJ^a{}_j.
}
\]
A simetria em \(i,j\) decorre de \(J^a{}_j=\partial_jy^a\).

Assim,
\[
D_iN_j=\partial_i\partial_j\beta
-\Gamma^k{}_{ij}\partial_k\beta.
\]

## 3. Fórmula exata para a curvatura extrínseca mista

Defina
\[
\mathcal Q_{ij}=\partial_i\partial_j\beta
-\Gamma^k{}_{ij}\partial_k\beta.
\]
Então
\[
\boxed{
K^i{}_j=\frac1{1+\alpha}
\left[
H\delta^i_j+
\frac12(h^{-1})^{ik}\dot h_{kj}
-(h^{-1})^{ik}\mathcal Q_{kj}
\right].
}
\]
Esta fórmula é exata para a parametrização declarada, não uma expansão perturbativa. Ela fornece um ponto de partida inequívoco para a expansão até segunda ordem.

O determinante é
\[
\sqrt h=a^3\det J
\]
para \(\det J>0\). A curvatura intrínseca é
\[
{}^{(3)}R=0
\]
exatamente, pois \(h\) é o pullback da métrica euclidiana por um mapa localmente invertível.

## 4. Ação gravitacional na forma exata

Substituindo a expressão de \(K^i{}_j\), a parte gravitacional ADM torna-se
\[
\boxed{
S_g=\frac{M_{\rm Pl}^2}{2}
\int dt\,d^3x\,a^3(1+\alpha)\det J
\left[
\operatorname{Tr}(\mathsf K^2)-(\operatorname{Tr}\mathsf K)^2
-2\Lambda
\right],
}
\]
onde \(\mathsf K\) é a matriz mista definida na seção 3. O termo \({}^{(3)}R\) não contribui nesta parametrização.

Essa expressão exata ainda contém lapse, shift e \(E\). Não é a ação quadrática reduzida.

## 5. Controles e limites

1. Fundo \(E=\alpha=\beta=0\): \(K^i{}_j=H\delta^i_j\), logo \(K^i{}_jK^j{}_i-K^2=-6H^2\), como esperado.
2. Shift nulo e \(E=0\): \(K^i{}_j=H(1+\alpha)^{-1}\delta^i_j\).
3. A conexão \(\Gamma^k{}_{ij}\) não pode ser descartada quando \(E\ne0\); ela contribui a ordem quadrática por seu produto com \(\partial_k\beta\).
4. A expressão requer \(J\) invertível. Configurações em que \(\det J=0\) não pertencem a esta carta de coordenadas.

## 6. Estado do cálculo

**Derivado:** expressão exata de \(K^i{}_j\), conexão, determinante, ação ADM e anulação exata de \({}^{(3)}R\) para o pullback plano.

**Ainda não derivado:** expansão quadrática explícita de \(\operatorname{Tr}(\mathsf K^2)-(\operatorname{Tr}\mathsf K)^2\), ação total quadrática, restrições e ação reduzida. Portanto, não se declara estabilidade escalar.

## 7. Próxima etapa

Expandir a expressão matricial em \(E,\dot E,\alpha,\beta\) até segunda ordem, integrar divergências espaciais sob condições periódicas ou contornos apropriados, somar a ação material da etapa 36 e o termo cosmológico, e então variar as variáveis auxiliares. O modo homogêneo \(k=0\) deve ser tratado separadamente.
