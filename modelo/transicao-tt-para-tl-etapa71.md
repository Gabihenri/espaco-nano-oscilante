# Etapa 71 — primeira transição tensorial para estado misto

## Escopo

Esta etapa inicia o cálculo das transições entre o setor tensorial e os estados mistos. Não pretende fechar a matriz angular multicanal: calcula um elemento com convenções explícitas e o processo reverso independente.

## Benchmark

\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15},
\quad c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10}.
\]
Usam-se unidades \(k^4/b\), \(c=\cos\theta\), \(n=(c,\sqrt{1-c^2},0)\) e \(t=(-\sqrt{1-c^2},c,0)\).

Para \(TT\to TL\), a conservação de energia exige
\[
2c_Tk=(c_T+c_L)r,\qquad
\frac rk=\frac{2c_T}{c_T+c_L}
=\frac{2\sqrt{215}}{\sqrt{215}+\sqrt{195}}.
\]
Os dois momentos finais têm módulos iguais e sentidos opostos. A energia de cada perna é determinada pela sua espécie.

## Elemento calculado

Na base linear escolhida, para entrada \(TT_{zz}\) e saída \(TL_t\), o verificador encontra
\[
\boxed{
\mathcal M(TT_{zz}\to TL_t;c)=
\frac{32c\sqrt{1-c^2}\,
(1845\sqrt{1677}\,c^2+261225c^2-410478+1804\sqrt{1677})}
{7053075(\sqrt{1677}+41)(c^2-1)}
}
\]
onde a expressão foi simplificada usando \((c-1)(c+1)=c^2-1\). O sinal e a forma dependem da convenção de fases declarada no código.

Para a polarização transversal \(TL_z\), no mesmo arranjo coplanar, o elemento correspondente testado é zero:
\[
\mathcal M(TT_{zz}\to TL_z;c)=0.
\]
Esse zero é específico deste canal e desta geometria; não é uma regra universal.

## Verificações

O script monta o vértice quártico e as três trocas a partir do gerador da etapa 54. Foram verificados:
- conservação de energia e momento no centro de massa;
- fator correto \(r/k\);
- cálculo independente do processo reverso;
- igualdade das amplitudes direta e reversa na convenção usada.

SymPy terminou com código de saída zero.

## Limitações e continuação

Ainda faltam os demais elementos \(TT\to TL,LT\), incluindo as combinações ordenadas \(TT_{yz}\), \(TT_{zy}\), os estados \(TT_{yy}\) e as transições reversas em base explicitamente ordenada. Não se deve inferir a matriz completa, as regras de seleção gerais ou ondas parciais a partir deste elemento isolado.
