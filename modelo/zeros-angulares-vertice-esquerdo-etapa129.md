# Etapa 129 — classificação algébrica dos zeros de \(V_L\)

## 1. Estado inicial

Branch \`main\`; HEAD inicial verificado: \`41be5b956012fcd29a26fb3ade1b51695231d75a\`. Foram relidos o relatório e o verificador da Etapa 128 e a identidade de \(V_R\) da Etapa 127.

Esta etapa classifica os zeros angulares do vértice esquerdo na curva longitudinal \(D_L=0\), sem extrapolar para outros canais ou polarizações.

## 2. Fatorização geral

Da Etapa 128,
\[
V_L=-\frac{4iPQb}{a}\sin\delta(\lambda-1)
(P+Q\lambda-Q)\,H(\cos\delta),
\]
onde
\[
H(x)=-a^2(2c_1+c_2)
+x[-2c_1+(2a^2-3)c_2].
\]
Na carta física considerada, \(P,Q,a,b>0\), \(0<\lambda<1\), e a polarização transversal exige \(|\mathbf r|>0\). A condição on-shell \(b|\mathbf r|=a[P-Q(1-\lambda)]\) então implica \(P+Q\lambda-Q>0\). Portanto, os fatores cinemáticos fora de \(\sin\delta\) e \(H\) não anulam o vértice nesse domínio.

## 3. Direções de cancelamento para \(a^2=1/3\)

Nesse caso,
\[
H(x)=-\frac{1}{3}\left[(6c_1+7c_2)x+(2c_1+c_2)\right].
\]
Se \(6c_1+7c_2\ne0\), a raiz formal é
\[
\boxed{x_*=\cos\delta_*=-\frac{2c_1+c_2}{6c_1+7c_2}.}
\]
Ela corresponde a duas direções \(\delta_*=\pm\arccos x_*\) módulo \(2\pi\), quando \(|x_*|<1\).

Para coeficientes reais não nulos simultaneamente, com \(c_1+c_2\ne0\), a condição estrita \(|x_*|<1\) equivale a
\[
\boxed{(c_1+c_2)(2c_1+3c_2)>0.}
\]
A identidade usada é
\[
(6c_1+7c_2)^2-(2c_1+c_2)^2
=16(c_1+c_2)(2c_1+3c_2).
\]
Se \(2c_1+3c_2=0\) e \(c_1+c_2\ne0\), a raiz cai em \(x_*=-1\), isto é, \(\delta=\pi\), onde \(\sin\delta=0\) já anula \(V_L\). Se o produto \((c_1+c_2)(2c_1+3c_2)\) for negativo, não há raiz interior adicional de \(H\). Se \(6c_1+7c_2=0\), \(H\) é constante; para coeficientes não ambos nulos, não há raiz angular de \(H\).

A raiz algébrica só representa um zero físico adicional se a solução da conservação de energia \(\lambda(\delta_*)\) existir no trecho admissível, com \(0<\lambda<1\) e \(|\mathbf r|>0\). A análise desta etapa não presume existência global da curva para todos os ângulos.

## 4. Zeros universais e comportamento de \(V_R\)

Para qualquer escolha dos coeficientes, \(\sin\delta=0\) dá zeros de \(V_L\) em \(\delta=0,\pi\), desde que os demais fatores estejam regulares.

Em \(\delta=0\),
\[
H(1)=-2(a^2+1)c_1+(2a^2-4)c_2.
\]
Para \(a^2=1/3\), \(H(1)=-\frac83(c_1+c_2)\). Logo, se \(c_1+c_2\ne0\), o zero em \(\delta=0\) é genericamente simples, pois \(\sin\delta\sim\delta\) e os demais fatores são não nulos.

Pela Etapa 127,
\[
V_R=-i\,24(1-a^2)\lambda(1-\lambda)Q^3(c_1+c_2).
\]
Assim, em todo o trecho admissível, \(V_R\ne0\) quando \(a^2\ne1\), \(Q>0\), \(0<\lambda<1\) e \(c_1+c_2\ne0\). Consequentemente, os zeros de \(V_L\) classificados aqui são zeros isolados do produto de fatorização \(N_L=V_LV_R\), não um cancelamento identicamente persistente ao longo da curva. Em pontos próximos onde \(V_L\ne0\), o numerador de fatorização volta a ser não nulo.

Isso não decide a extensão da amplitude exatamente no ponto isolado: seria necessário estudar a aproximação fora da curva \(D_L=0\), incluindo a ordem conjunta de \(N_L\) e \(D_L\).

## 5. Exemplo de regiões de coeficientes

- \(c_1=c_2=1\): \(x_*=-3/13\), raiz interior; \(V_R\ne0\).
- \(c_1=1,c_2=0\): \(x_*=-1/3\), raiz interior; \(V_R\ne0\).
- \(c_1=1,c_2=-1/2\): \(x_*=-3/5\), raiz interior; \(V_R\ne0\).
- \(c_1=1,c_2=-2/3\): \(x_*=-1\), raiz na direção \(\delta=\pi\), já anulada por \(\sin\delta\).
- \(c_1=1,c_2=-1\): \(c_1+c_2=0\); caso especial das Etapas 127–128, com \(V_R\equiv0\) e fator cúbico em \(V_L\) próximo de \(\delta=0\).

Os exemplos classificam raízes angulares algébricas. A admissibilidade global de cada \(\delta_*\) depende da solução \(\lambda(\delta_*)\).

## 6. Classificação

**Demonstrado algebricamente:** fator linear \(H(\cos\delta)\) e sua raiz formal para \(a^2=1/3\).

**Demonstrado algebricamente:** condição \((c_1+c_2)(2c_1+3c_2)>0\) para a raiz angular estritamente interior, quando \(c_1+c_2\ne0\).

**Demonstrado usando a Etapa 127:** \(V_R\ne0\) no trecho admissível quando \(c_1+c_2\ne0\) e \(a^2\ne1\).

**Condicionado à cinemática global:** existência de \(\lambda(\delta_*)\) admissível para cada raiz formal.

**Em aberto:** extensão/regularidade da amplitude no ponto isolado de cancelamento; expansão transversal conjunta de \(N_L,D_L\); contato, canais cruzados, outras polarizações e loops.

**Não afirmado:** cancelamento de polo em uma vizinhança inteira, regularidade da amplitude total ou originalidade bibliográfica.

## 7. Próxima etapa

Escolher uma raiz angular interior com parâmetros concretos, resolver a conservação de energia nesse ângulo e calcular a expansão fora da curva \(D_L=0\). O objetivo será decidir se o zero isolado de \(N_L\) remove o polo naquele ponto ou apenas desloca a singularidade para direções transversais.
