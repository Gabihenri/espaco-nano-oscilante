# Etapa 79 — auditoria estrutural da matriz dinâmica de dois fônons

## Base ordenada

Adotamos a base cartesiana comum
\[
\mathcal B=(TT_{yy},TT_{yz},TT_{zy},TT_{zz},
TL_t,TL_z,LT_t,LT_z,LL).
\]
São nove estados, correspondentes a duas polarizações transversais e uma longitudinal em cada perna.

## Decomposição do setor TT

Sob a troca dos rótulos transversais:
\[
|TT_{yz}^{(+) }\rangle=
\frac{|TT_{yz}\rangle+|TT_{zy}\rangle}{\sqrt2},\qquad
|TT_{yz}^{(-)}\rangle=
\frac{|TT_{yz}\rangle-|TT_{zy}\rangle}{\sqrt2}.
\]
O espaço TT se decompõe em dimensão 3 simétrica
\[
(TT_{yy},TT_{zz},TT_{yz}^{(+)})
\]
e dimensão 1 antissimétrica
\[
(TT_{yz}^{(-)}).
\]

As etapas 60–61 fornecem o bloco angular simétrico TT e seus acoplamentos a LL. A etapa 68 fornece a amplitude diagonal do setor antissimétrico. Porém, a etapa 68 só diagonaliza o subbloco ordenado yz/zy; ela não demonstra, por si só, que o estado antissimétrico desacopla de todos os outros estados TT e de LL.

## Lacuna precisa

Faltam quatro amplitudes independentes:
\[
TT_{yz}^{(-)}\leftrightarrow TT_{yy},
\]
\[
TT_{yz}^{(-)}\leftrightarrow TT_{zz},
\]
\[
TT_{yz}^{(-)}\leftrightarrow TT_{yz}^{(+)},
\]
\[
TT_{yz}^{(-)}\leftrightarrow LL.
\]
A reciprocidade pode relacionar as orientações direta e reversa, mas não substitui o cálculo dos quatro elementos. Não os declaramos nulos.

Os blocos TT para mistos foram calculados nas etapas 72–73, incluindo entradas TT ordenadas yz e zy. Os blocos mistos TL/LT foram calculados nas etapas 69 e 74. As transições LL para TL/LT e suas auditorias cruzadas constam das etapas 70, 75 e 76. Os acoplamentos inversos devem manter as convenções de fase e cinemática de cada processo.

## Verificador

\texttt{verificadores/verificar_auditoria_matriz_etapa79.py} verifica:
- dimensão nove da base ordenada;
- ortogonalidade da transformação TT ordenada para a base de troca;
- involução e postos dos projetores de troca;
- identificação explícita dos quatro elementos independentes ainda abertos.

A execução não presume que elementos desconhecidos sejam zero.

## Estado da matriz

**Parcialmente estabelecido:** bloco TT simétrico, amplitude diagonal TT antissimétrica, blocos TT↔TL/LT calculados, blocos TL/LT entre si, e conexões documentadas com LL.

**Ainda aberto:** os quatro acoplamentos do setor TT antissimétrico com TT simétrico e LL; consolidação algébrica de todos os blocos em uma única matriz angular; transformação dinâmica helicoidal completa; projeção em ondas parciais e normalização de espaço de fase.

## Próxima etapa

Calcular diretamente, pelo gerador de vértices, os quatro elementos entre \(TT_{yz}^{(-)}\) e \((TT_{yy},TT_{zz},TT_{yz}^{(+)},LL)\), incluindo os processos reversos independentes. Só após isso será lícito afirmar que o setor TT está fechado.
