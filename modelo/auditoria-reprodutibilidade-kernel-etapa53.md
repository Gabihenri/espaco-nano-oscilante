# Etapa 53 — auditoria de reprodutibilidade do kernel de polarizações

## 1. Constatação

A revisão do arquivo \`verificadores/verificar_kernel_polarizacoes_etapa52.py\` revelou que ele não calcula os vértices da EFT. As seis amplitudes são introduzidas diretamente como frações racionais. O programa então verifica a cinemática \(p/k=c_T/c_L\), monta a matriz ponderada, verifica sua simetria e calcula os autovalores.

Isso é uma verificação algébrica condicional, não uma reprodução independente das amplitudes.

## 2. Classificação corrigida

Os valores da etapa 52:
\[
M_{TT_{zz}},\ M_{TT_{yy}},\ M_{zz,yy},\
M_{zz,L},\ M_{yy,L},\ M_{LL}
\]
ficam classificados como **provisórios, sem derivação de ponta a ponta verificada**.

O kernel numérico e seus autovalores também são condicionais a essas entradas. A matriz é diagonalizada corretamente para os dados inseridos, mas isso não certifica que os dados sejam as amplitudes da EFT.

A expressão tensorial correta para a contribuição bilinear é:
\[
(D_{ab})^{IJ}=
(\omega_a\omega_b-\mathbf k_a\cdot\mathbf k_b)
(e_a^Ie_b^J+e_b^Ie_a^J).
\]
Sua correção nos verificadores anteriores não substitui a rederivação dos diagramas.

## 3. O que permanece verificável

Com as velocidades do benchmark:
\[
c_T^2=43/45,\qquad c_L^2=13/15,
\]
a condição de energia comum implica:
\[
p/k=c_T/c_L=\sqrt{1677}/39.
\]
Para dispersão linear em três dimensões, a parte radial da densidade de estados de dois corpos escala como \(c^{-3}\). Portanto, dada uma tabela de amplitudes corretamente calculada, a ponderação simétrica por \(\sqrt{\rho_a\rho_b}\) e a diagonalização subsequente podem ser verificadas separadamente.

O novo script faz somente essas verificações condicionais. Não alega derivar os coeficientes de amplitude.

## 4. Plano de correção científica

Antes de publicar uma matriz angular \(4\times4\), será necessário:

1. reconstruir \(A_a^{IJ}\) e \(D_{ab}^{IJ}\) a partir de \(B^{IJ}\), mantendo distintos índices de campo e espaciais;
2. gerar os vértices cúbicos por diferenciação funcional da ação expandida;
3. gerar o contato quártico com todas as permutações externas;
4. calcular as trocas \(s,t,u\), somando explicitamente os três modos internos;
5. testar cada canal com polarizações transversais independentes e longitudinal;
6. verificar reciprocidade sob troca entrada/saída e re-faseamento;
7. só então construir a matriz angular e projetar em ondas parciais.

## 5. Resultado da etapa

**Resultado positivo:** identificada e documentada a lacuna de reprodutibilidade; a parte cinemática e espectral do kernel condicional é separável e verificável.

**Resultado não estabelecido:** as amplitudes gerais da etapa 52 e o espectro correspondente não podem ainda ser considerados resultados físicos confirmados.

**Decisão:** suspender a ampliação para \(4\times4\) até completar a derivação independente dos vértices. Isso evita propagar coeficientes não auditados para uma análise de unitariedade.

## 6. Próxima etapa

A etapa 54 deverá implementar a expansão de \(B^{IJ}\) em ondas planas e derivar automaticamente os vértices cúbico e quártico a partir da ação, começando por um conjunto de testes de consistência de índices e simetrias.
