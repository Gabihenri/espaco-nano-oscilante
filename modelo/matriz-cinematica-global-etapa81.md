# Etapa 81 — matriz cinemática global dos nove canais

## Objetivo

Uniformizar a cinemática antes de reunir os blocos de amplitudes. A matriz desta etapa é cinemática, não a matriz dinâmica de espalhamento.

## Centro de massa

Para um par inicial de espécies (a,b), com momentos de módulos iguais (p), a energia total é
\[
E_{\rm in}=(v_a+v_b)p.
\]
Para o par final (c,d), com módulo comum (p'),
\[
E_{\rm out}=(v_c+v_d)p'.
\]
Logo,
\[
\boxed{\frac{p'}p=\frac{v_a+v_b}{v_c+v_d}.}
\]
Os momentos das duas pernas em cada par são antiparalelos. As energias individuais podem diferir em canais mistos, mas a energia total é conservada.

## Benchmark

\[
c_T=\sqrt{43/45},\qquad c_L=\sqrt{13/15}.
\]
Ordenamos os tipos de pares como (TT,TL,LT,LL). A matriz exata (R_{ij}=p_{\rm out}/p_{\rm in}) é
\[
R=
\begin{pmatrix}
1 & \frac{2c_T}{c_T+c_L} & \frac{2c_T}{c_T+c_L} & \frac{c_T}{c_L}\\
\frac{c_T+c_L}{2c_T} & 1 & 1 & \frac{c_T+c_L}{2c_L}\\
\frac{c_T+c_L}{2c_T} & 1 & 1 & \frac{c_T+c_L}{2c_L}\\
\frac{c_L}{c_T} & \frac{2c_L}{c_T+c_L} & \frac{2c_L}{c_T+c_L} & 1
\end{pmatrix}.
\]
Numericamente,
\[
R\simeq
\begin{pmatrix}
1&1.024404771&1.024404771&1.050030525\\
0.976176633&1&1&1.025015262\\
0.976176633&1&1&1.025015262\\
0.952353267&0.975595229&0.975595229&1
\end{pmatrix}.
\]
Cada elemento satisfaz (R_{ij}R_{ji}=1), como exige a reversão cinemática.

## Contagem dos canais

A base ordenada de nove estados tem multiplicidades:
- (TT): quatro polarizações;
- (TL): duas;
- (LT): duas;
- (LL): uma.

Assim, a matriz dinâmica ordenada tem (9\times9=81) elementos. A matriz (R) fornece o fator cinemático comum a cada subbloco espécie-espécie, mas não determina amplitudes, zeros ou fases.

## Limite do resultado

A etapa não afirma que os blocos de amplitude anteriores já formem uma matriz cartesiana comum. Suas polarizações foram definidas em referenciais locais distintos, e as convenções de fases das pernas devem ser transportadas explicitamente. A matriz dinâmica global ainda requer essa reconstrução.

## Verificador

\texttt{verificadores/verificar_matriz_cinematica_global_etapa81.py} verifica simbolicamente as 16 razões, as identidades de reversão e a contagem dos 81 elementos. SymPy termina sem erro.

## Próxima etapa

Construir uma rotina única que receba quatro ondas externas e calcule cada elemento da matriz (9\times9), usando o gerador de vértices, a cinemática de (R) e bases transversais explícitas para cada direção. Comparar elementos comuns com os resultados das etapas 58–80 antes de declarar a matriz consolidada.
