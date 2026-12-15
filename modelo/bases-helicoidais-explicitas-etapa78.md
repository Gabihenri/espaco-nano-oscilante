# Etapa 78 — construção explícita da base helicoidal

## Convenções

Usamos eixo polar (z), plano de espalhamento (xy), direção inicial (+x) e direção final
\[
\hat n=(\cos\alpha,\sin\alpha,0),\qquad c=\cos\alpha,\quad s=\sin\alpha.
\]
Para uma direção no plano (xy), definimos
\[
e_\theta=(0,0,-1),\qquad e_\phi=(-\sin\phi,\cos\phi,0).
\]
As polarizações são
\[
\epsilon_\pm=(e_\theta\pm i e_\phi)/\sqrt2,\qquad
\epsilon_0=\hat k.
\]
A ordem das colunas de cada matriz (U(\hat k)) é ((+,0,-)).

## Quatro pernas

\[
U_{+x}=\begin{pmatrix}
0&1&0\\ i/\sqrt2&0&-i/\sqrt2\\-1/\sqrt2&0&-1/\sqrt2
\end{pmatrix},\quad
U_{-x}=\begin{pmatrix}
0&-1&0\\-i/\sqrt2&0&i/\sqrt2\\-1/\sqrt2&0&-1/\sqrt2
\end{pmatrix}.
\]
Para a direção final:
\[
U_n=\begin{pmatrix}
-is/\sqrt2&c&is/\sqrt2\\
ic/\sqrt2&s&-ic/\sqrt2\\
-1/\sqrt2&0&-1/\sqrt2
\end{pmatrix},
\quad
U_{-n}=\begin{pmatrix}
is/\sqrt2&-c&-is/\sqrt2\\
-ic/\sqrt2&-s&ic/\sqrt2\\
-1/\sqrt2&0&-1/\sqrt2
\end{pmatrix}.
\]
Cada matriz satisfaz (U^\dagger U=I_3).

## Espaço de dois fônons

As transformações de produto tensorial são
\[
U_{\rm in}=U_{+x}\otimes U_{-x},\qquad
U_{\rm out}=U_n\otimes U_{-n}.
\]
Logo,
\[
U_{\rm in}^\dagger U_{\rm in}
=U_{\rm out}^\dagger U_{\rm out}=I_9.
\]
Os nove rótulos helicoidais ordenados e as diferenças (\lambda=\lambda_1-\lambda_2) são:
\[
(++,+0,+-;0+,00,0-;-+, -0,--),
\]
\[
(0,1,2;-1,0,1;-2,-1,0).
\]

## Regra de transformação da amplitude

Se (M_{\rm cart}) for a matriz dinâmica completa na base cartesiana comum às duas pernas, então
\[
M_{\rm hel}=U_{\rm out}^\dagger M_{\rm cart}U_{\rm in}.
\]
Esta fórmula é uma mudança de base, não um método para preencher elementos ausentes. As matrizes publicadas anteriormente estão em bases lineares adaptadas às polarizações e direções de cada canal; não constituem ainda uma única matriz cartesiana (9\times9). Portanto, a transformação dinâmica completa não foi realizada nesta etapa.

## Verificação

O verificador SymPy constrói os quatro referenciais, verifica sua unitariedade e verifica as duas matrizes (9\times9) de produto tensorial. Execução concluída com código zero.

## Limitações e próximo passo

As fases foram fixadas pela convenção esférica indicada. Mudanças de fase dos vetores helicoidais conjugam as amplitudes por matrizes diagonais; observáveis não podem depender dessa escolha se a transformação for aplicada consistentemente.

Ainda faltam os elementos dinâmicos nas bases lineares ausentes e a matriz completa (M_{\rm cart}(\theta)). A próxima etapa deve mapear os blocos lineares já calculados para referenciais cartesianos comuns, identificando explicitamente o que pode e o que não pode ser combinado. Só depois será lícito construir (M_{\rm hel}(\theta)) e projetar em funções de Wigner.
