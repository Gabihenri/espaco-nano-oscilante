# Decomposição modal da fonte da modulação periódica

**Etapa 14 — estrutura de Fourier e conteúdo escalar da fonte linear.**

## 1. Background e perturbação

O background autoconsistente é
\[
ds^2=-dt^2+a^2(t)\delta_{ij}dx^idx^j,\qquad
\bar\chi^I=qx^I.
\]
A modulação é
\[
\delta\chi^I=A(t)\cos(kx^I),\qquad
\ddot A+3H\dot A+\frac{k^2}{a^2}A=0.
\]
O parâmetro físico de perturbação \(\epsilon\) multiplica \(\delta\chi^I\).

## 2. Fonte linear

Defina \(D_I=-kA\sin(kx^I)\) e \(S=D_1+D_2+D_3\). A fonte calculada na etapa 13 pode ser decomposta em densidade, pressão isotrópica, fluxo e tensão anisotrópica:
\[
\boxed{\delta\rho=\frac{q}{a^2}S,\qquad
\delta p=-\frac{q}{3a^2}S=-\frac13\delta\rho,}
\]
\[
\boxed{\delta T_{0i}=q\dot A\cos(kx^i)
=\partial_i U,\quad
U=\frac{q\dot A}{k}\sum_I\sin(kx^I),}
\]
\[
\boxed{\delta\Pi^i{}_j=
\frac{2q}{a^2}\delta^i{}_j
\left(D_i-\frac S3\right).}
\]
A tensão anisotrópica é não nula localmente. Não se pode impor \(\Phi=\Psi\) sem verificar a equação traceless espacial.

## 3. Conteúdo de Fourier

A densidade é soma de três ondas:
\[
\delta\rho=-\frac{qkA}{a^2}
[\sin(kx)+\sin(ky)+\sin(kz)].
\]
Seu suporte de Fourier está nos seis vetores
\[
\mathbf K=\pm k\hat{\mathbf x},\quad
\pm k\hat{\mathbf y},\quad
\pm k\hat{\mathbf z}.
\]
Para cada onda ao longo de um eixo, o fluxo é longitudinal em relação ao respectivo vetor de onda. A tensão anisotrópica daquele harmônico tem a estrutura escalar
\[
\left(\hat K_i\hat K_j-\frac13\delta_{ij}\right)\times
\text{amplitude}.
\]
Portanto, a fonte linear deste ansatz é escalar modo a modo; a soma dos três eixos preserva a simetria cúbica. Não há fonte vetorial transversal ou tensorial TT na ordem linear para este alinhamento especial.

## 4. Consequência para a resposta métrica

Como o background geométrico é FLRW homogêneo, o operador linearizado de Einstein tem coeficientes homogêneos. Assim, os modos de Fourier com vetores de onda distintos desacoplam na ordem linear. A resposta métrica terá os mesmos seis vetores de onda da fonte, sujeito às condições de contorno e à escolha de gauge.

Isto corrige uma possível extrapolação da etapa 11: o acoplamento de Bloch entre harmônicos é esperado quando o **background geométrico ou os coeficientes do operador** são espacialmente periódicos. Aqui o background métrico continua FLRW homogêneo e o gradiente linear dos campos gera uma fonte homogênea; a modulação é uma perturbação. Logo, não há mistura de \(k\) com \(k\pm2k\) no sistema linear deste benchmark.

## 5. O que acontece na segunda ordem

Produtos de modos de primeira ordem geram convoluções de Fourier. Para cada direção, aparecem um modo homogêneo e harmônicos em \(\pm2k\hat e_I\). Como os três campos são somados sem acoplamento cruzado na ação canônica, não aparecem termos cruzados entre eixos diretamente no tensor de matéria quadrático. Termos mistos podem surgir na resposta gravitacional não linear, pois a métrica comum acopla os setores.

## 6. Gauge

Como \(\bar\chi^I=qx^I\), uma transformação espacial desloca a perturbação do campo:
\[
\delta\chi^I\mapsto\delta\chi^I-q\,\xi^I
\]
na convenção ativa correspondente. Logo, \(\delta\chi^I\) isoladamente não é observável gauge-invariante. Pode-se usar variáveis invariantes ou, para \(q\ne0\), escolher coordenadas espaciais definidas pelos próprios campos (gauge \(\delta\chi^I=0\)); nesse gauge, os graus de liberdade aparecem na métrica. Não se deve combinar condições de gauge incompatíveis.

## 7. Conclusões e limites

- A fonte linear é calculada e tem conteúdo escalar modo a modo.
- Os modos \(\pm k\hat e_I\) desacoplam na ordem linear porque o operador de fundo é homogêneo.
- A tensão anisotrópica exige duas potenciais métricas escalares distintas em geral.
- A solução explícita das potenciais ainda requer resolver as restrições e equações de evolução de Einstein em um gauge consistente.
- A ordem quadrática gera novos harmônicos e correção homogênea.
