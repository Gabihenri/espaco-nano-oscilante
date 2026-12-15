# Etapa 58 — matriz angular de polarizações a 90 graus

## 1. Objetivo e benchmark

Construir a matriz de amplitudes a partir do gerador da etapa 54, incluindo duas polarizações transversais e o estado misto Bose-simetrizado. Não são usadas as seis amplitudes provisórias como dados de entrada.

Benchmark:
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15}.
\]
Tomamos \(k=b=1\). A conservação de energia entre canais exige:
\[
p/k=c_T/c_L=\sqrt{1677}/39.
\]

## 2. Base de estados

A base angular ordenada é:
\[
\mathcal B=(TT_{zz},TT_{yy},TT_{yz}^{(+)} ,LL).
\]
- \(TT_{zz}\): ambas as polarizações fora do plano.
- \(TT_{yy}\): ambas no plano, perpendiculares aos momentos.
- \(TT_{yz}^{(+)}=(|y,z\rangle+|z,y\rangle)/\sqrt2\): par misto simetrizado.
- \(LL\): par longitudinal.

Os momentos iniciais estão em \(\pm\hat x\) e os finais em \(\pm\hat y\). **A base de polarizações finais foi rodada junto com a direção do momento:** para os estados transversais, a direção no plano é \(\hat x\), e para os longitudinais as polarizações seguem \(\pm\hat y\). Esta rotação é essencial para obter reciprocidade.

## 3. Matriz bruta gerada

O script deriva cada entrada usando o contato quártico e as trocas \(s,t,u\), somando os três modos internos \(L,T_1,T_2\). Em unidades \(k^4/b\), obtemos:
\[
\boxed{
M=
\begin{pmatrix}
0.8564610617&0.2878143221&0&-0.2981474761\\
0.2878143221&0.2983997905&0&-0.9667182676\\
0&0&0&0\\
-0.2981474761&-0.9667182676&0&0.3208136390
\end{pmatrix}\frac{k^4}{b}.
}
\]
A matriz exata gerada é:
\[
\begin{pmatrix}
\frac{1095752}{1279395}&\frac{2029976}{7053075}&0&-\frac{5213128}{17485065}\\
\frac{2029976}{7053075}&\frac{1908856}{6396975}&0&-\frac{1155047336}{1194812775}\\
0&0&0&0\\
-\frac{5213128}{17485065}&-\frac{1155047336}{1194812775}&0&
\frac{346828024}{1081088775}
\end{pmatrix}.
\]

A matriz é simétrica. O estado \(TT_{yz}^{(+)}\) desacopla nesta geometria de \(90^\circ\); suas quatro entradas são zero. Isso é uma regra de seleção para a configuração e base específicas, não uma afirmação para ângulo geral.

## 4. Peso de fase-espaço

Para dispersão linear, a densidade radial de estados de dois corpos escala como \(c^{-3}\). Usando a convenção simétrica:
\[
K_{ab}=\sqrt{\rho_a\rho_b}M_{ab},\qquad
\rho_T\propto c_T^{-3},\quad \rho_L\propto c_L^{-3}.
\]
O fator comum de normalização para pares idênticos foi omitido em todos os canais; portanto, \(K\) é um kernel angular ponderado, não uma matriz de ondas parciais normalizada.

Numericamente:
\[
K\simeq
\begin{pmatrix}
0.9169036682&0.3081261011&0&-0.3434393955\\
0.3081261011&0.3194586126&0&-1.1135735299\\
0&0&0&0\\
-0.3434393955&-1.1135735299&0&0.3976259170
\end{pmatrix}\frac{k^4}{b},
\]
com autovalores:
\[
\boxed{-0.7558976649,\quad0,\quad0.6566165192,\quad1.7332693435.}
\]
O bloco não nulo reproduz a matriz \(3\times3\) condicional da etapa 52, mas agora as entradas foram geradas diretamente da ação.

## 5. Testes e classificação

O script SymPy:
1. gera todas as 16 entradas sem hardcoding de amplitudes;
2. verifica conservação de energia entre setores;
3. usa base interna completa, inclusive tratamento degenerado em \(Q=0\);
4. verifica simetria \(M=M^T\);
5. verifica o desacoplamento do estado misto nessa geometria;
6. compara os resultados com as frações exatas produzidas.

**Resultado demonstrado:** matriz angular de amplitudes árvore na base escolhida, em um único ângulo e benchmark específico.

**Não demonstrado:** matriz angular para todos os ângulos, ondas parciais, normalização completa de estados, unitariedade perturbativa, correções de loop, cutoff físico ou estabilidade gravitacional. Autovalores de \(K\) não são, por si, limites de unitariedade nem critérios de estabilidade.

## 6. Próxima etapa

Derivar a dependência em \(\cos\theta\) de todas as entradas não nulas, mantendo as bases de polarização transportadas continuamente. Em seguida, projetar em ondas parciais com os fatores de simetria de Bose e a normalização de fluxo apropriada aos dois valores de velocidade.
