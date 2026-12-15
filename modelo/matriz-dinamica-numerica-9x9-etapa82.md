# Etapa 82 — matriz dinâmica numérica ordenada (9\times9)

## Benchmark e convenção

Usamos
\[
c_T^2=43/45,\quad c_L^2=13/15,\quad
c_1=1/2,\quad c_2=1,\quad \Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
O ângulo é fixado em
\[
\cos\theta=3/5,\qquad \sin\theta=4/5.
\]
Cada coluna é calculada com módulo do momento inicial (p_{\rm in}=1) para seu par de espécies. A amplitude é apresentada em unidades (p_{\rm in}^4/b). O momento final é determinado individualmente pela conservação de energia
\[
p_{\rm out}/p_{\rm in}=(v_a+v_b)/(v_c+v_d).
\]

## Base ordenada

Linhas representam estados finais; colunas representam estados iniciais:
\[
(TT_{yy},TT_{yz},TT_{zy},TT_{zz},TL_t,TL_z,LT_t,LT_z,LL).
\]
Os vetores transversais iniciais são (y,z), e os finais são (t=(-4/5,3/5,0)) e (z). As fases longitudinais seguem as convenções de pernas ordenadas dos verificadores anteriores.

## Matriz numérica

Na ordem acima, com arredondamento a 12 casas significativas:
\[
\mathcal M\simeq
\begin{pmatrix}
.549094033&0&0&.320209384&.291940790&0&-.291940790&0&-.696542995\\
0&.187357986&.194844059&0&0&.271562194&0&-.243833669&0\\
0&.194844059&.187357986&0&0&.243833669&0&-.271562194&0\\
.320209384&0&0&.970421176&-.008120050&0&.008120050&0&-.286257375\\
-.321500127&0&0&.008942214&-.123166500&0&.074570543&0&-.345809983\\
0&-.299058174&-.268522104&0&0&.196361573&0&-.232331461&0\\
-.321500127&0&0&.008942214&-.074570543&0&.123166500&0&-.345809983\\
0&-.268522104&-.299058174&0&0&.232331461&0&-.196361573&0\\
-.846750820&0&0&-.347988091&.381732252&0&-.381732252&0&.600030108
\end{pmatrix}.
\]

## Auditorias e regressões

O verificador monta cada elemento com o gerador de vértices da etapa 54: vértice quártico mais trocas (s,t,u), com propagadores longitudinais e transversais. Não há amplitudes hardcoded no cálculo da matriz.

**Conservação:** os 81 elementos passam as verificações de soma dos quatro momentos e das quatro energias assinadas.

**Bloco TT:** a submatriz ordenada reproduz os resultados das etapas 60 e 68. Em particular, os autovetores de troca no subespaço (yz,zy) têm amplitudes
\[
M_+=(F)=0.3822020455,\qquad
M_-=-0.0074860732,
\]
com (M_{\rm diag}=(F+M_-)/2) e (M_{\rm off}=(F-M_-)/2).

**Setor TT–LL:** após converter a normalização de cada coluna LL para a escala comum definida pelo momento transversal (k=1), as entradas reproduzem (C(c),E(c),G(c)) da etapa 61. O fator de conversão é
\[
(c_T/c_L)^4.
\]
Essa conversão é necessária porque aqui cada coluna começa com (p_{\rm in}=1), enquanto os verificadores TT–LL anteriores usavam (k=1) como escala de referência transversal.

## O que foi e não foi demonstrado

**Demonstrado neste ponto de teste:** uma matriz ordenada (9\times9) numérica, com 81 elementos calculados diretamente, conservação CM elemento a elemento e regressões independentes nos blocos TT e TT–LL.

**Ainda não demonstrado:** matriz angular completa para todo (\theta), transformação helicoidal global com fases contínuas, normalização de fluxo e densidade de estados multicanal, ondas parciais, limites de unitariedade ou estabilidade física do modelo. A matriz numérica bruta não deve ser diagonalizada como se já fosse uma matriz de ondas parciais.

## Verificador

\texttt{verificadores/matriz_dinamica_numerica_9x9_etapa82.py} usa cache de vértices para evitar recalcular contrações idênticas e compara resultados com as fórmulas publicadas nas etapas 60, 61 e 68. A execução SymPy conclui com código zero.

## Próxima etapa

Construir a matriz angular completa por blocos, mantendo as fases das pernas e os fatores de normalização explícitos. Depois transformar para a base helicoidal com (U_{\rm out}^\dagger\mathcal M U_{\rm in}), testando a transformação em um ângulo fixo antes de qualquer projeção em ondas parciais.
