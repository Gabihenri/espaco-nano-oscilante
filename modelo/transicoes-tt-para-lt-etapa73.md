# Etapa 73 — bloco tensorial para estado misto LT

## Escopo e convenções

Calculamos o bloco ordenado TT -> LT, mantendo as pernas como partículas distintas: na saída, a primeira perna é longitudinal e a segunda transversal. Benchmark:
\[
c_T^2=43/45,\quad c_L^2=13/15,\quad c_1=1/2,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
Unidades de amplitude \(k^4/b\), \(c=\cos\theta\), \(n=(c,\sqrt{1-c^2},0)\), \(t=(-\sqrt{1-c^2},c,0)\).

A conservação de energia impõe:
\[
2c_Tk=(c_T+c_L)r,\qquad r/k=2c_T/(c_T+c_L).
\]
Os momentos finais são opostos e de mesmo módulo; a energia de cada perna é ponderada pela velocidade da espécie correspondente.

## Matriz ordenada calculada

Entradas TT: \(TT_{yy},TT_{yz},TT_{zy},TT_{zz}\). Saídas LT: \(LT_t,LT_z\).

| Entrada | Saída LT_t | Saída LT_z |
|---|---:|---:|
| TT_yy | não nulo | 0 |
| TT_yz | 0 | não nulo |
| TT_zy | 0 | não nulo |
| TT_zz | não nulo | 0 |

As seis amplitudes não nulas/zero foram produzidas simbolicamente pelo verificador; a forma exata completa é impressa em sua saída. O script inclui o vértice quártico e as trocas s,t,u, não valores de amplitude inseridos manualmente.

Como exemplo, o elemento \(TT_{zz}\to LT_t\) é:
\[
\mathcal M=
\frac{32c\sqrt{1-c^2}(1845\sqrt{1677}c^2+261225c^2-410478+1804\sqrt{1677})}
{7053075(\sqrt{1677}+41)(c^2-1)}.
\]
O resultado coincide com o canal correspondente TT_zz -> TL_t na convenção adotada para as fases transversais; a permuta da posição da perna longitudinal/transversal é explicitamente representada no código.

## Auditoria

Para os oito elementos ordenados (quatro estados TT por duas polarizações LT), foram verificados:
- conservação do quadrimomento assinado no centro de massa;
- fator cinemático correto;
- amplitude reversa calculada separadamente;
- igualdade simbólica entre processo direto e reverso.

SymPy terminou com código de saída zero. Um aviso externo de warmup da interface não alterou o retorno do processo Python.

## Limitações

O bloco é específico da base linear, da geometria coplanar e do benchmark. Não é ainda a matriz completa de nove canais, nem uma projeção em helicidades ou ondas parciais. As relações de Bose devem ser aplicadas somente depois de conservar a informação das pernas ordenadas.
