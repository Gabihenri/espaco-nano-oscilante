# Etapa 77 — simetrização de Bose na base helicoidal

## Objetivo

Separar corretamente os nove estados ordenados de dois fônons antes de projetar amplitudes em ondas parciais. O fônon longitudinal e os dois estados transversais são tratados como três polarizações do mesmo setor de excitações vetoriais sob rotações espaciais.

## Base ordenada

Na convenção helicoidal:
\[
\lambda\in\{+1,0,-1\},
\]
com \(+1,-1\) transversais e \(0\) longitudinal. A base ordenada é
\[
|\lambda_1,\lambda_2\rangle,
\qquad 3\times3=9.
\]

A troca simples dos rótulos é representada por
\[
P_{12}|\lambda_1,\lambda_2\rangle
=|\lambda_2,\lambda_1\rangle,
\qquad P_{12}^2=I.
\]

## Convenção Jacob–Wick e Bose

Para duas excitações vetoriais idênticas, na convenção de fases Jacob–Wick adotada, a troca das partículas em um estado de momento angular total \(J\) introduz o fator
\[
(-1)^{J-s_1-s_2}=(-1)^J,
\qquad s_1=s_2=1.
\]
A condição bosônica seleciona o autovalor de troca compatível com esse fator. Assim, para \(J\) par usamos o subespaço simétrico dos rótulos helicoidais; para \(J\) ímpar, o antissimétrico. Esta afirmação é dependente da convenção de fases Jacob–Wick explicitada; uma mudança de fase das bases deve ser aplicada simultaneamente aos estados e às amplitudes.

Os projetores de rótulos são
\[
P_+=\frac{I+P_{12}}2,\qquad
P_-=\frac{I-P_{12}}2.
\]
Eles satisfazem
\[
P_+^2=P_+,\quad P_-^2=P_-,\quad
P_+P_-=0,\quad P_++P_-=I.
\]

## Bases ortonormais

O setor simétrico tem dimensão seis:
\[
\begin{aligned}
&|++\rangle,\quad |00\rangle,\quad |--\rangle,\\
&\frac{|+0\rangle+|0+\rangle}{\sqrt2},\\
&\frac{|+-\rangle+|-+\rangle}{\sqrt2},\\
&\frac{|0-\rangle+|-0\rangle}{\sqrt2}.
\end{aligned}
\]

O setor antissimétrico tem dimensão três:
\[
\begin{aligned}
&\frac{|+0\rangle-|0+\rangle}{\sqrt2},\\
&\frac{|+-\rangle-|-+\rangle}{\sqrt2},\\
&\frac{|0-\rangle-|-0\rangle}{\sqrt2}.
\end{aligned}
\]

Portanto,
\[
\boxed{\dim\mathcal H_+=6,\qquad
\dim\mathcal H_-=3,\qquad 6+3=9.}
\]

Consequência: os canais diagonais \(++\), \(00\), \(--\) não possuem combinação antissimétrica independente. Os canais mistos devem ser combinados, não descartados.

## Verificação computacional

O verificador constrói a matriz de troca \(9\times9\), calcula os projetores, testa idempotência, ortogonalidade, completude, posto e ortonormalidade das bases. SymPy conclui com código zero.

## O que este resultado não faz

Esta etapa resolve a álgebra de simetrização do espaço de estados ordenados. Não calcula a matriz dinâmica de amplitudes nos nove canais, não substitui a transformação de polarizações lineares para helicidades e não demonstra que cada bloco de paridade orbital já está diagonal. A dependência angular das bases de helicidade e as funções de Wigner \(d^J_{mm'}\) ainda precisam ser incorporadas.

Em particular, não se deve projetar a matriz linear parcial das etapas anteriores como se ela já fosse a matriz helicoidal completa.

## Próxima etapa

Construir a transformação explícita entre a base linear transversal/longitudinal e a base helicoidal para as direções inicial e final, com vetores de polarização e fases contínuas. Em seguida, testar numericamente e simbolicamente a transformação dos blocos já calculados, sem preencher elementos ausentes por simetria presumida.
