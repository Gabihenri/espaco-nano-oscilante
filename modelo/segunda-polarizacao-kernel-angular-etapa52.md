# Segunda polarização transversal e auditoria do kernel — etapa 52

## 1. Auditoria tensorial

Ao generalizar os cálculos para a segunda polarização transversal, identifiquei um erro de índice em uma expressão intermediária usada nos verificadores das etapas 49–50. Os índices de \(B^{IJ}\) são índices do espaço dos campos, não os índices espaciais do vetor de onda.

Para
\[
B^{IJ}=-\dot\chi^I\dot\chi^J+
\partial_m\chi^I\partial_m\chi^J
\]
e duas ondas perturbativas \(a,b\), a parte bilinear correta é
\[
\boxed{
(D_{ab})^{IJ}
=(\omega_a\omega_b-\mathbf k_a\cdot\mathbf k_b)
(e_a^Ie_b^J+e_b^Ie_a^J).
}
\]
A expressão intermediária incorreta havia colocado \(\mathbf k_a,\mathbf k_b\) como vetores nos índices \(I,J\), em vez de contrair o índice espacial \(m\).

**Impacto auditado:** para as configurações especiais já publicadas em \(LL\to LL\) (etapa 49) e \(TT_{\hat z\hat z}\leftrightarrow LL\) (etapa 50), a substituição pela expressão tensorial correta preserva os coeficientes finais registrados. Os verificadores das duas etapas foram corrigidos. A generalização para a segunda polarização transversal exige os coeficientes recalculados abaixo.

## 2. Cinemática comum

Mantemos
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15},
\]
e energia comum no centro de massa:
\[
2c_Tk=2c_Lp,\qquad
r=\frac pk=\frac{c_T}{c_L}=\frac{\sqrt{1677}}{39}.
\]
Todas as amplitudes a seguir estão expressas em unidades \(k^4/b\).

A base angular restrita é:
- \(TT_{zz}\): ambos os modos transversais polarizados fora do plano de espalhamento;
- \(TT_{yy}\): ambos polarizados no plano, perpendicularmente aos momentos iniciais;
- \(LL\): par longitudinal.

Para os estados finais, as direções transversais são transportadas para a base perpendicular aos momentos finais. Ainda falta o estado misto simetrizado \(TT_{yz}\).

## 3. Status de auditoria das amplitudes

**Ressalva introduzida na etapa 53:** os seis coeficientes numéricos registrados abaixo ainda não têm uma derivação computacional independente reproduzível no verificador da etapa 52. O script anterior recebe as frações racionais como dados e verifica somente a matriz resultante, a simetria e seus autovalores. Ele não reconstrói os vértices cúbicos, o contato quártico e as três trocas.

Consequentemente, a tabela abaixo deve ser tratada como **provisória e não validada de ponta a ponta**, não como resultado estabelecido. A correção de (D_{ab}^{IJ}) é necessária, mas por si só não demonstra que todos os coeficientes foram recalculados corretamente.

## 3. Amplitudes árvore recalculadas

| Entrada | Amplitude em unidades \(k^4/b\) |
|---|---:|
| \(TT_{zz}\to TT_{zz}\) | \(0.8564610617\) |
| \(TT_{yy}\to TT_{yy}\) | \(0.2983997905\) |
| \(TT_{zz}\leftrightarrow TT_{yy}\) | \(0.2878143221\) |
| \(TT_{zz}\leftrightarrow LL\) | \(-0.2981474761\) |
| \(TT_{yy}\leftrightarrow LL\) | \(-0.9667182676\) |
| \(LL\to LL\), energia comum | \(0.3208136390\) |

A reciprocidade das entradas de conversão foi verificada com momentos de entrada e saída correspondentes à mesma energia. Os sinais fora da diagonal dependem das fases dos estados de polarização.

## 4. Kernel angular com peso de fase-espaco

No limite local \(\omega=cp\), a densidade radial de estados de dois corpos escala como \(c^{-3}\). Aplicando a convenção simétrica da etapa 51,
\[
K_{ab}=\sqrt{\rho_a\rho_b}\,\mathcal M_{ab},
\qquad \rho_T\propto c_T^{-3},\quad \rho_L\propto c_L^{-3},
\]
obtemos:
\[
\boxed{
K\simeq
\begin{pmatrix}
0.9169036682&0.3081261011&-0.3434393955\\
0.3081261011&0.3194586126&-1.1135735299\\
-0.3434393955&-1.1135735299&0.3976259170
\end{pmatrix}\frac{k^4}{b}.
}
\]
Autovalores:
\[
\boxed{
\lambda_1\simeq-0.7558976649,\quad
\lambda_2\simeq0.6566165192,\quad
\lambda_3\simeq1.7332693435.
}
\]

O kernel angular restrito não é positivo definido. Isso não constitui instabilidade física: uma amplitude de espalhamento árvore não é uma matriz de energia nem um Hessiano de estabilidade, e seus autovalores angulares podem ter sinais diferentes.

O maior autovalor desta submatriz é maior que o da submatriz \(2\times2\) da etapa 51. A inclusão da polarização no plano aumenta a mistura com o canal longitudinal nesta geometria.

## 5. Limitações

A matriz acima não é a matriz completa de canais. Ainda falta:
1. o estado transversal misto simetrizado \(TT_{yz}\);
2. todas as entradas em ângulo genérico, não apenas \(90^\circ\);
3. a projeção em ondas parciais, com normalização e simetria completas;
4. a análise de crossing e loops;
5. a faixa efetiva de validade da EFT.

Portanto, nem o autovalor \(1.73327\,k^4/b\) nem o sinal negativo de outro autovalor podem ser usados como limite de unitariedade ou critério de estabilidade.

## 6. Correções de verificadores anteriores

Foram corrigidas as funções de construção de \(D_{ab}\) nos verificadores das etapas 49 e 50 para usar a contração espacial \(\mathbf k_a\cdot\mathbf k_b\) e manter os índices de campo \(I,J\) nos vetores de polarização. Os resultados numéricos das configurações específicas dessas etapas permanecem inalterados; a correção é essencial para extensões de polarização geral.

## 7. Próxima etapa

Adicionar o estado \(TT_{yz}\) simetrizado e construir a matriz angular \(4\times4\) na base de pares de polarização escolhida. Depois, obter a dependência angular antes de projetar em ondas parciais.
