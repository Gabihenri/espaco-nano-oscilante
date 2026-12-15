# Simetrias e operadores da teoria efetiva do triplo-gradiente

**Etapa 25 — classificação inicial de operadores permitidos e limites da ação canônica.**

## 1. Por que introduzir uma teoria efetiva

O benchmark estudado até aqui usa três campos escalares canônicos,
\[
S_0=\int d^4x\sqrt{-g}\left[
\frac{M_{\rm Pl}^2}{2}(R-2\Lambda)
-\frac12\sum_{I=1}^3g^{\mu\nu}\partial_\mu\chi^I\partial_\nu\chi^I
\right],
\]
com fundo \(\bar\chi^I=qx^I\).

A ação canônica é uma escolha específica, não a forma mais geral compatível com as simetrias. Se o modelo pretende representar uma fase material/geométrica com três campos que definem coordenadas internas, é necessário declarar as simetrias que protegem a estrutura e classificar os operadores admitidos.

Nesta etapa adotamos, como hipótese explícita de EFT:
1. invariância por difeomorfismos do espaço-tempo;
2. simetrias internas de deslocamento \(\chi^I\mapsto\chi^I+c^I\);
3. simetria de rotação interna \(SO(3)\), combinada no fundo com rotações espaciais;
4. paridade interna/espacial, para excluir invariantes pseudoescalares nesta primeira classificação.

Essas simetrias são uma escolha de construção do modelo, não uma consequência já demonstrada da natureza.

## 2. Matriz de invariantes sem derivadas adicionais

Definimos
\[
B^{IJ}=g^{\mu\nu}\partial_\mu\chi^I\partial_\nu\chi^J.
\]
Sob deslocamentos internos, \(B^{IJ}\) é invariante; sob \(SO(3)\) interno transforma como tensor simétrico de segunda ordem. Os três invariantes independentes para uma matriz simétrica \(3\times3\) podem ser tomados como
\[
I_1=\operatorname{Tr}B,\qquad
I_2=\operatorname{Tr}(B^2),\qquad
I_3=\det B.
\]
Uma ação sem derivadas adicionais tem a forma
\[
\boxed{
S_{\rm solid}=\int d^4x\sqrt{-g}\,F(I_1,I_2,I_3).
}
\]
O modelo canônico corresponde a \(F=-I_1/2\). Termos não lineares em \(I_1,I_2,I_3\) representam respostas elásticas e interações que não estão presentes na escolha canônica linear.

Uma parametrização equivalente usa invariantes adimensionais, por exemplo
\[
X=I_1,\quad
Y=\frac{I_2}{I_1^2},\quad
Z=\frac{I_3}{I_1^3},
\]
quando \(I_1\ne0\). Para o fundo isotrópico espacial \(B^{IJ}=b\delta^{IJ}\):
\[
X=3b,\qquad Y=\frac13,\qquad Z=\frac1{27}.
\]
A parametrização por \(X,Y,Z\) é singular quando \(I_1=0\); nesse caso devem-se usar diretamente \(I_1,I_2,I_3\).

## 3. Expansão de operadores e escala de supressão

Em quatro dimensões, tomando \([\chi]=1\), temos \([B]=4\) em unidades de massa. Uma expansão esquemática em torno da ação canônica pode incluir
\[
F=-\frac12 I_1
+\frac{c_1}{\Lambda^4}I_1^2
+\frac{c_2}{\Lambda^4}I_2
+\frac{c_3}{\Lambda^8}I_1^3
+\frac{c_4}{\Lambda^8}I_1I_2+\cdots.
\]
Os \(c_i\) são coeficientes adimensionais e \(\Lambda\) é uma escala de supressão a determinar. A expressão é uma lista ilustrativa de operadores, não uma expansão completa nem uma escolha de coeficientes.

No fundo \(B^{IJ}=b\delta^{IJ}\), esses termos modificam a densidade, pressão e as derivadas de \(F\) que controlam as respostas longitudinal e transversal. Assim, as relações de dispersão derivadas para \(F=-I_1/2\) não são universais para toda EFT com as mesmas simetrias.

## 4. Operadores com derivadas adicionais

As simetrias também permitem operadores contendo derivadas de \(B^{IJ}\), por exemplo
\[
\Delta S=\int d^4x\sqrt{-g}\left[
\frac{d_1}{\Lambda^2}\nabla_\mu B^{IJ}\nabla^\mu B^{IJ}
+\frac{d_2}{\Lambda^2}\nabla_\mu I_1\nabla^\mu I_1
+\cdots\right].
\]
Há também contrações distintas com índices internos e espaço-temporais, bem como operadores construídos com curvatura e \(B^{IJ}\). Parte de uma lista aparente pode ser redundante por integração por partes, identidades geométricas ou redefinições de campo. Uma base independente requer análise sistemática de operadores e não foi concluída aqui.

Operadores com derivadas superiores não devem ser tratados automaticamente como novas equações fundamentais de ordem alta. Numa EFT, sua contribuição é organizada perturbativamente abaixo do cutoff; graus de liberdade espúrios que aparecem ao truncar e resolver exatamente equações de ordem superior podem estar fora do domínio da expansão.

## 5. Condições de saúde: o que precisa ser testado

Para uma escolha concreta de \(F\) e de coeficientes dos operadores superiores, a análise deve incluir:

- matriz cinética das perturbações: autovalores positivos para os graus de liberdade físicos;
- gradientes: sinais corretos dos termos espaciais e ausência de instabilidades de gradiente no domínio de validade;
- velocidades de propagação: reais e compatíveis com a faixa de frequências em que a EFT é aplicada;
- restrições gravitacionais: lapse e shift eliminados sem introduzir modos espúrios;
- hierarquia EFT: frequências, números de onda físicos e invariantes do fundo abaixo da escala de supressão apropriada;
- interações: amplitudes entre modos canonizados pequenas o bastante para justificar a expansão perturbativa.

A condição \(K_V(k)>0\) obtida para o modelo canônico é apenas um teste do setor vetorial quadrático desse benchmark. Não garante as condições acima para uma função geral \(F\).

## 6. Consequência para a escala nanométrica

Um comprimento de onda físico \(\lambda_{\rm phys}\) corresponde a
\[
k_{\rm phys}=\frac{2\pi}{\lambda_{\rm phys}}.
\]
Para \(\lambda_{\rm phys}=1\,\mathrm{nm}\), \(k_{\rm phys}\simeq6.28\times10^9\,\mathrm{m}^{-1}\). A aplicação da EFT requer comparar essa escala, bem como a frequência física do modo, com o cutoff físico \(\Lambda_{\rm phys}\). A relação entre frequência e número de onda depende da dispersão; não se deve assumir \(\omega=k\) para todos os operadores.

Não há ainda valor determinado para \(\Lambda_{\rm phys}\), nem para os coeficientes \(c_i,d_i\), nem uma origem microscópica para eles. Portanto, não é possível afirmar que o modelo canônico ou sua extensão permaneça válido até 1 nm.

## 7. Relação com a literatura e classificação

A estrutura \(F(B^{IJ})\) é a linguagem padrão de modelos do tipo solid/solid inflation, em que três campos com simetrias internas descrevem um meio isotrópico no fundo. Um antecedente central é:

- Endlich, Nicolis & Wang (2013), *Solid Inflation*, JCAP 10 (2013) 011, DOI: 10.1088/1475-7516/2013/10/011, arXiv:1210.0569.

Essa referência é antecedente direto para a construção de sólidos cosmológicos com campos escalares e simetrias internas. A classificação apresentada aqui não é reivindicada como nova.

**Derivado nesta etapa:** a forma geral sem derivadas adicionais compatível com as simetrias explicitamente adotadas, invariantes independentes e exemplos de operadores superiores.

**Não demonstrado:** base completa de operadores, coeficientes físicos, estabilidade para função geral \(F\), cutoff, origem microscópica e validade nanométrica.

## 8. Próxima etapa

Escolher uma deformação mínima e controlada,
\[
F(I_1,I_2)=-\frac12 I_1+
\frac{c_1}{\Lambda^4}I_1^2+
\frac{c_2}{\Lambda^4}I_2,
\]
e calcular, sem fixar sinais por expectativa, a densidade e pressão do fundo, além das matrizes cinética e de gradiente dos modos longitudinais e transversais. O resultado deverá ser expresso em termos de \(b,c_1,c_2,\Lambda\), identificando as desigualdades necessárias para ausência de ghost e instabilidade de gradiente.
