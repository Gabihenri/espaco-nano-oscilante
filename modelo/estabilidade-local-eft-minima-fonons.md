# Fundo e estabilidade dos fônons na EFT mínima F(I1,I2)

**Etapa 26 — cálculo quadrático local para uma deformação mínima da ação.**

## 1. Modelo e hipótese de cálculo

Consideramos
\[
F(I_1,I_2)=-\frac12 I_1+
\frac{c_1}{\Lambda^4}I_1^2+
\frac{c_2}{\Lambda^4}I_2,
\]
com
\[
B^{IJ}=g^{\mu\nu}\partial_\mu\chi^I\partial_\nu\chi^J,
\quad I_1=\operatorname{Tr}B,\quad I_2=\operatorname{Tr}(B^2).
\]
O fundo é \(\bar\chi^I=qx^I\). Para obter os coeficientes locais de propagação, trabalhamos em referencial ortonormal com fator de escala congelado durante o período de oscilação, desprezando perturbações gravitacionais e termos de ordem \(H/\omega\). Assim, este é o limite local de campo de teste/sub-horizonte, não a análise cosmológica acoplada completa.

Definimos
\[
b=q_{\rm phys}^2=\frac{q^2}{a^2}>0.
\]
As flutuações são \(\chi^I=q_{\rm phys}x^I+\pi^I\), com derivadas físicas no referencial local.

## 2. Fundo: densidade e pressão

No fundo, \(B^{IJ}=b\delta^{IJ}\), portanto
\[
I_1=3b,\qquad I_2=3b^2.
\]
Logo
\[
F_0=-\frac32b+\frac{(9c_1+3c_2)b^2}{\Lambda^4}.
\]
A derivada matricial é
\[
\left.\frac{\partial F}{\partial B^{IJ}}\right|_0
=f\delta_{IJ},\qquad
f=F_{,I_1}+2bF_{,I_2}
=-\frac12+\frac{(6c_1+2c_2)b}{\Lambda^4}.
\]
Com a convenção \(T_{\mu\nu}=Fg_{\mu\nu}-2F_{,B^{IJ}}\partial_\mu\chi^I\partial_\nu\chi^J\), obtemos
\[
\boxed{\rho=-F_0=
\frac32b-\frac{(9c_1+3c_2)b^2}{\Lambda^4}}
\]
e
\[
\boxed{p=F_0-2bf=
-\frac12b-\frac{(3c_1+c_2)b^2}{\Lambda^4}.}
\]
Para \(c_1=c_2=0\), recupera-se \(\rho=3b/2\), \(p=-b/2\) e \(w=-1/3\).

## 3. Expansão quadrática das perturbações

Escrevemos
\[
B=b\mathbf 1+\delta B_1+\delta B_2,
\]
onde
\[
(\delta B_1)_{ij}=q_{\rm phys}(\partial_i\pi_j+\partial_j\pi_i),
\]
\[
\operatorname{Tr}\delta B_2=
(\partial_j\pi_i)(\partial_j\pi_i)-\dot\pi_i\dot\pi_i.
\]
A expansão de \(F\) até segunda ordem fornece
\[
\boxed{
\mathcal L_2=
-f\dot\pi_i\dot\pi_i
+f(\partial_j\pi_i)^2
+\frac{c_2b}{\Lambda^4}
(\partial_i\pi_j+\partial_j\pi_i)^2
+\frac{4c_1b}{\Lambda^4}(\partial_i\pi_i)^2.
}
\]
Aqui os índices espaciais são contraídos com a métrica euclidiana local. A expressão é para os três campos de deslocamento no limite de gravidade desacoplada; não inclui lapse, shift ou perturbações métricas.

## 4. Decomposição transversal e longitudinal

Para um modo de Fourier, decompomos
\[
\pi_i=\pi_i^{T}+\hat k_i\pi^L,
\qquad k_i\pi_i^T=0.
\]
Usando
\[
(\partial_i\pi_j+\partial_j\pi_i)^2
\to
\begin{cases}
2k^2|\pi^T|^2,& k_i\pi_i^T=0,\\
4k^2|\pi^L|^2,& \pi_i\parallel k_i,
\end{cases}
\]
a ação local quadrática separa-se em
\[
\mathcal L_{2,T}=
(-f)|\dot\pi^T|^2+
\left(f+\frac{2c_2b}{\Lambda^4}\right)k^2|\pi^T|^2,
\]
\[
\mathcal L_{2,L}=
(-f)|\dot\pi^L|^2+
\left(f+\frac{4(c_1+c_2)b}{\Lambda^4}\right)k^2|\pi^L|^2.
\]
As velocidades locais são
\[
\boxed{c_T^2=
\frac{f+2c_2b/\Lambda^4}{f}
=1-\frac{2c_2b}{f\Lambda^4}}
\]
e
\[
\boxed{c_L^2=
\frac{f+4(c_1+c_2)b/\Lambda^4}{f}
=1-\frac{4(c_1+c_2)b}{f\Lambda^4}.}
\]

## 5. Condições locais de ausência de ghost e instabilidade de gradiente

A matriz cinética é proporcional a \(-f\). Ausência de ghost requer
\[
\boxed{f<0
\quad\Longleftrightarrow\quad
\frac{(6c_1+2c_2)b}{\Lambda^4}<\frac12.}
\]
Com \(f<0\), velocidades estritamente positivas requerem os coeficientes espaciais também negativos:
\[
\boxed{
f+\frac{2c_2b}{\Lambda^4}<0
\quad\Longleftrightarrow\quad
\frac{(6c_1+4c_2)b}{\Lambda^4}<\frac12,
}
\]
\[
\boxed{
f+\frac{4(c_1+c_2)b}{\Lambda^4}<0
\quad\Longleftrightarrow\quad
\frac{(10c_1+6c_2)b}{\Lambda^4}<\frac12.
}
\]
Essas desigualdades são condições locais para os modos de campo de teste no truncamento escolhido. Não são condições suficientes de estabilidade do sistema gravitacional completo. A positividade da densidade de fundo, se exigida, acrescenta
\[
\rho>0\quad\Longleftrightarrow\quad
\frac{(6c_1+2c_2)b}{\Lambda^4}<1.
\]
A condição de ghost já implica esta última no domínio considerado.

Não impusemos \(c_{L,T}^2\le1\): subluminalidade requer análise causal da EFT e de sua completude UV, não decorre apenas da ausência de instabilidades.

## 6. Verificações e limites

- No limite canônico \(c_1=c_2=0\): \(f=-1/2\), \(c_T^2=c_L^2=1\).
- As desigualdades são independentes em geral; a condição de ghost isolada não garante gradientes estáveis.
- Os resultados dependem do truncamento em \(I_1^2,I_2\); operadores com derivadas adicionais podem alterar a dispersão em grandes \(k\).
- O acoplamento à gravidade pode modificar os autovalores físicos e introduzir mistura entre modos; é necessário resolver as restrições ADM antes de transportar essas condições para o sistema cosmológico.
- A aproximação local requer frequências e números de onda físicos grandes comparados à taxa de variação do fundo, mas ainda abaixo do cutoff da EFT.

## 7. Conclusão classificada

**Derivado no limite local desacoplado:** \(\rho\), \(p\), coeficiente cinético, velocidades transversal/longitudinal e desigualdades de estabilidade de gradiente para a EFT mínima escolhida.

**Ainda não demonstrado:** estabilidade cosmológica acoplada, cutoff, validade em 1 nm, causalidade UV e estabilidade não linear.

A próxima etapa deve incluir as perturbações gravitacionais e as restrições lapse/shift para verificar se as condições locais sobrevivem no sistema Einstein–EFT completo.
