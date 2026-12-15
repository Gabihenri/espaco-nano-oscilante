# Etapa 74 — conversões ordenadas TL ↔ LT

## Escopo e benchmark

Recalculamos os blocos de conversão entre estados mistos, partindo do gerador simbólico da etapa 54, sem usar amplitudes tabuladas como entrada.

\[
c_T^2=43/45,\quad c_L^2=13/15,\quad
c_1=1/2,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]

Defina \(c=\cos\theta\), \(R=\sqrt{1677}\), \(n=(c,\sqrt{1-c^2},0)\), \(t=(-\sqrt{1-c^2},c,0)\). A base transversal de entrada é \((y,z)\) e a de saída \((t,z)\).

## Cinemática

Para conversões elásticas TL ↔ LT, a energia inicial e final é \((c_T+c_L)k\) e \((c_T+c_L)r\), respectivamente. Logo:
\[
\boxed{r=k.}
\]
Os fatores \(2c_T/(c_T+c_L)\) e \(2c_L/(c_T+c_L)\) não se aplicam a estes canais elásticos.

## Blocos ordenados

Com linhas de saída \((t,z)\) e colunas de entrada \((y,z)\), o bloco TL → LT é:
\[
\boxed{
\mathcal M_{TL\to LT}(c)=
\begin{pmatrix}
\dfrac{8Q_t(c)}{2132325\,[1677c^2-82Rc+8c+1673]}&0\\
0&\dfrac{8Q_z(c)}{2132325\,(43c-R-2)}
\end{pmatrix}}
\]
onde
\[
\begin{aligned}
Q_t(c)={}&124517250c^6+(95002650-8391150R)c^5
+(424194829-2336474R)c^4\\
&-(124862193+6483449R)c^3
+(2592703R-72187287)c^2\\
&+(70222443+5259607R)c-82772168-1242033R,
\end{aligned}
\]
\[
Q_z(c)=1416825c^4+(1415445-59220R)c^3
+(3418817-5844R)c^2-(1030859+60788R)c-3426R+80170.
\]

O bloco reverso, na mesma convenção de fases, satisfaz:
\[
\boxed{\mathcal M_{LT\to TL}(c)=-\mathcal M_{TL\to LT}(c).}
\]

As matrizes são diagonais nesta geometria coplanar e nesta base linear. Os elementos fora da diagonal anulam-se no cálculo; não se afirma uma regra universal fora desta configuração.

## Auditoria

O verificador monta vértice de contato e trocas s, t e u usando o gerador da etapa 54. Para os oito elementos ordenados dos dois blocos, verifica:
- soma dos quatro momentos espaciais igual a zero;
- soma das quatro energias assinadas igual a zero;
- processo reverso calculado independentemente;
- reciprocidade como transposta do bloco reverso;
- relação \(M_{LT\to TL}+M_{TL\to LT}=0\).

Execução SymPy: código de saída 0.

## Correção de consistência documental

O arquivo da etapa 67 registrava sinais negativos para os dois autocanais elásticos TL. A execução de seu verificador original e a rederivação da etapa 69 mostram sinais positivos. O documento da etapa 67 foi corrigido para evitar contradição com os cálculos reproduzidos posteriormente.

## Limitações

O resultado fecha apenas os blocos mistos elásticos TL/LT para o benchmark e convenções indicados. Não completa a matriz ordenada de nove canais: ainda são necessárias as conexões de TL/LT com TT simétrico, TT antissimétrico e LL, além da transformação helicoidal e da projeção em ondas parciais. Nenhuma conclusão de unitariedade é extraída nesta etapa.
