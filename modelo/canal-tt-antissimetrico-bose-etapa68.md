# Etapa 68 — canal tensorial antissimétrico e simetrização de Bose

## Benchmark e convenções

Mantêm-se
\[
c_T^2=43/45,\quad c_L^2=13/15,\quad
c_1=1/2,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
Usam-se unidades \(k^4/b\), \(c=\cos\theta\), eixo inicial \(x\), direção final \(n=(c,\sqrt{1-c^2},0)\), e \(t=(-\sqrt{1-c^2},c,0)\). Os quatro processos são \(TT_{yz}\to TT_{tz}\), \(TT_{yz}\to TT_{zt}\), \(TT_{zy}\to TT_{tz}\), \(TT_{zy}\to TT_{zt}\). Cada perna tem momento de módulo \(k\); conservação de energia e momento foi verificada.

## Matriz ordenada

O gerador da etapa 54 fornece:
\[
\mathcal M_{\rm ord}(c)=
\frac{8}{275069925}
\begin{pmatrix}
4250475c^3-863010c^2+9421109c+181984&
4250475c^3+863010c^2+9421109c-181984\\
4250475c^3+863010c^2+9421109c-181984&
4250475c^3-863010c^2+9421109c+181984
\end{pmatrix}.
\]
A matriz é simétrica. A combinação simétrica e a antissimétrica diagonalizam esse bloco:
\[
|+\rangle=(|yz\rangle+|zy\rangle)/\sqrt2,\qquad
|-\rangle=(|yz\rangle-|zy\rangle)/\sqrt2.
\]
As amplitudes próprias são:
\[
\boxed{\mathcal M_{+\to+}(c)=
\frac{16c(4250475c^2+9421109)}{275069925}}
\]
e
\[
\boxed{\mathcal M_{-\to-}(c)=
-\frac{32(431505c^2-90992)}{275069925}.}
\]
O elemento de mistura \(+\leftrightarrow-\) é identicamente zero.

O canal simétrico reproduz a amplitude do estado \(TT_{tz}^{(+)}\) obtida na etapa 60. A nova informação é o canal antissimétrico, que não constava da matriz da etapa 61.

## Auditorias

O script:
- verifica conservação de energia e momento nos quatro processos;
- calcula os quatro elementos ordenados a partir dos vértices de contato e trocas \(s,t,u\);
- confirma a simetria da matriz;
- diagonaliza exatamente nos setores simétrico/antissimétrico;
- verifica reciprocidade do canal antissimétrico pelo processo reverso independente.

SymPy terminou com código de saída zero.

## Interpretação e limites

O resultado completa o subespaço de duas polarizações transversais mistas considerado nesta geometria. A simetrização de Bose separa os setores \(+\) e \(-\) neste bloco específico. Isso não completa a matriz de nove canais: ainda faltam os blocos \(TL\), \(LT\), suas conversões, e as amplitudes entre estes estados e \(TT\), \(LL\). Tampouco é ainda a base helicoidal de Wigner, pois as polarizações lineares dependem do plano de espalhamento.

Não foram calculadas ondas parciais nem unitariedade perturbativa.
