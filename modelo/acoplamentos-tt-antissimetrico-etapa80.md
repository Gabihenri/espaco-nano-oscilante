# Etapa 80 — fechamento dos acoplamentos do TT antissimétrico

## Benchmark e convenções

Mantemos
\[
c_T^2=43/45,\qquad c_L^2=13/15,
\]
\[
c_1=1/2,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
A amplitude é medida em unidades \(k^4/b\). O eixo inicial é \(x\), a direção final é
\[
n=(c,\sqrt{1-c^2},0),\qquad
t=(-\sqrt{1-c^2},c,0).
\]
Definimos
\[
|A\rangle=|TT_{yz}^{(-)}\rangle
=\frac{|TT_{yz}\rangle-|TT_{zy}\rangle}{\sqrt2},
\]
e
\[
|S\rangle=|TT_{yz}^{(+)}\rangle
=\frac{|TT_{yz}\rangle+|TT_{zy}\rangle}{\sqrt2}.
\]

Para processos com duas pernas TT em cada lado, \(r=k\). Para \(A\leftrightarrow LL\), a conservação de energia requer
\[
2c_Tk=2c_Lp,\qquad p/k=c_T/c_L.
\]
Cada par tem momentos opostos e módulos iguais. As frequências são calculadas com a velocidade de cada ramo.

## Resultado direto

O gerador de vértices cúbicos e quárticos da etapa 54, com contato e trocas \(s,t,u\), fornece:
\[
\boxed{
\begin{aligned}
\mathcal M(A\to TT_{yy})&=0,\\
\mathcal M(A\to TT_{zz})&=0,\\
\mathcal M(A\to S)&=0,\\
\mathcal M(A\to LL)&=0.
\end{aligned}}
\]

## Processos reversos

Os quatro processos reversos foram montados independentemente, com as espécies finais como estados iniciais e a configuração inversa de momentos. Os resultados também são:
\[
\boxed{
\mathcal M(TT_{yy}\to A)=
\mathcal M(TT_{zz}\to A)=
\mathcal M(S\to A)=
\mathcal M(LL\to A)=0.}
\]
Logo, a reciprocidade é satisfeita elemento a elemento neste benchmark.

## Regressão do autocanal

Como controle independente da implementação, o autocanal antissimétrico reproduz exatamente a expressão da etapa 68:
\[
\boxed{
\mathcal M(A\to A)=
-\frac{32(431505c^2-90992)}{275069925}.}
\]
Isso verifica que a combinação de estados ordenados e os sinais relativos da projeção antissimétrica estão consistentes com o resultado previamente publicado.

## Interpretação

No benchmark e na geometria coplanar considerados, o estado TT antissimétrico é desacoplado dos três estados TT simétricos e de LL. Assim, o bloco TT se separa em um setor simétrico de dimensão três e um canal antissimétrico unidimensional.

Este é um resultado calculado para o modelo EFT truncado, parâmetros, cinemática e convenções acima. Não é um teorema geral para outros coeficientes, fundos, geometrias ou ordens perturbativas. Também não prova unitariedade.

## Verificador

O script \texttt{verificadores/verificar_couplings_tt_antissim_etapa80.py}:
- gera os vértices diretamente pelo módulo da etapa 54;
- soma contato e trocas \(s,t,u\);
- verifica conservação de energia e momento em cada canal;
- calcula os quatro processos reversos separadamente;
- reproduz o autocanal da etapa 68.

Execução SymPy: código de saída zero.

## Próxima etapa

Consolidar a matriz angular TT completa em base ordenada e de troca, confrontando os blocos simétrico e antissimétrico e mantendo os canais mistos. Em seguida, auditar a matriz global de nove canais antes da transformação helicoidal.
