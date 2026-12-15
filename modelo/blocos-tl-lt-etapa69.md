# Etapa 69 — blocos ordenados TL/LT

## Benchmark e convenções
\[
c_T^2=43/45,\quad c_L^2=13/15,\quad c_1=1/2,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
Unidades de amplitude: \(k^4/b\). Defina \(c=\cos\theta\), \(R=\sqrt{1677}\), \(n=(c,\sqrt{1-c^2},0)\), \(t=(-\sqrt{1-c^2},c,0)\). A base transversal ordenada é \((y,z)\) na entrada e \((t,z)\) na saída.

Para espalhamento elástico \(TL\to TL\), \(LT\to LT\) e conversões \(TL\leftrightarrow LT\), a conservação de energia exige
\[
(c_T+c_L)k=(c_T+c_L)r,\qquad r=k.
\]
Não se deve usar aqui os fatores \(2c_T/(c_T+c_L)\) e \(2c_L/(c_T+c_L)\), que pertencem às transições inelásticas \(TT\to TL\) e \(LL\to TL\).

## Polinômios auxiliares
\[
P_t(c)=124517250c^6-95002650c^5+8391150Rc^5-2336474Rc^4+424194829c^4
\]
\[
+124862193c^3+6483449Rc^3-72187287c^2+2592703Rc^2-5259607Rc
-70222443c-82772168-1242033R,
\]
\[
P_z(c)=1416825c^4-1415445c^3+59220Rc^3-5844Rc^2+3418817c^2+1030859c+60788Rc-3426R+80170.
\]
\[
Q_t(c)=124517250c^6+(95002650-8391150R)c^5+(424194829-2336474R)c^4
-(124862193+6483449R)c^3
\]
\[
+(2592703R-72187287)c^2+(70222443+5259607R)c-82772168-1242033R,
\]
\[
Q_z(c)=1416825c^4+(1415445-59220R)c^3+(3418817-5844R)c^2
-(1030859+60788R)c-3426R+80170.
\]

## Quatro blocos calculados
Com linhas finais \((t,z)\) e colunas iniciais \((y,z)\):
\[
\boxed{\mathcal M_{TL\to TL}(c)=
\begin{pmatrix}
\dfrac{8P_t(c)}{2132325[1677c^2-8c+82Rc+1673]}&0\\
0&\dfrac{8P_z(c)}{2132325(43c+2+R)}
\end{pmatrix}}
\]
\[
\boxed{\mathcal M_{LT\to LT}(c)=-\mathcal M_{TL\to TL}(c)}
\]
\[
\boxed{\mathcal M_{TL\to LT}(c)=
\begin{pmatrix}
\dfrac{8Q_t(c)}{2132325[1677c^2-82Rc+8c+1673]}&0\\
0&\dfrac{8Q_z(c)}{2132325(43c-R-2)}
\end{pmatrix}}
\]
\[
\boxed{\mathcal M_{LT\to TL}(c)=-\mathcal M_{TL\to LT}(c)}
\]
Os sinais relativos decorrem da convenção de fase dos vetores longitudinais nas pernas cruzadas; não indicam, isoladamente, violação de reciprocidade.

## Verificações
O script monta cada elemento a partir do vértice quártico e das trocas \(s,t,u\), com propagadores dos projetores longitudinais e transversais. Foram verificados conservação dos quatro momentos e energias assinados; processo reverso calculado diretamente para cada elemento; igualdade com a transposta do processo reverso; zeros fora da diagonal; relações de sinal entre os blocos. SymPy terminou com código zero.

## Correção documental da etapa 67
A execução direta do verificador da etapa 67, usando o gerador original recuperado do repositório, fornece sinal positivo para as duas amplitudes elásticas \(TL_t\to TL_t\) e \(TL_z\to TL_z\). O texto da etapa 67 havia registrado sinal negativo. Este documento corrige essa discrepância.

## Limitações
Esta etapa calcula os quatro blocos ordenados \(TL/LT\) entre si, na geometria coplanar e na base linear escolhida. Os zeros fora da diagonal são específicos dessa geometria. Ainda faltam as transições entre estes canais e os setores \(TT\) simétrico/antissimétrico e \(LL\), além da transformação helicoidal completa, projeção em ondas parciais e análise de unitariedade.
