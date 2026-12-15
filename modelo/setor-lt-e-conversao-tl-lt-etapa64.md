# Etapa 64 — setor LT e conversão TL ↔ LT

## Estado e benchmark

HEAD de \`main\` antes desta etapa: \`f308bce94291ebfcaae300c5c8d8e7e9a9a0eda3\`.

Mantemos o benchmark das etapas 59–63:
\[
c_1=\frac12,\quad c_2=1,\quad \Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15},\qquad
\frac pk=\frac{\sqrt{1677}}{39}.
\]
As expressões abaixo são em unidades \(k^4/b\), com \(k=b=1\) no cálculo simbólico e \(c=\cos\theta\).

## 1. Convenção longitudinal

A polarização longitudinal é escolhida paralela ao momento físico de cada perna. Ao inverter o momento, o vetor de polarização longitudinal também inverte. Esse fato afeta o sinal dos elementos da matriz quando trocamos a ordem dos modos \(TL\) e \(LT\).

Não se deve comparar amplitudes \(TL\) e \(LT\) sem transportar essa convenção junto com os momentos.

## 2. Resultados elásticos

Seja \(F_z(c)\) a expressão obtida na etapa 63 para \(TL_z\to TL_z\):
\[
F_z(c)=
\frac{8N_z(c)}{6403371975(\sqrt{1677}c+41)},
\]
com
\[
\begin{aligned}
N_z(c)={}&109095525\sqrt{1677}c^4
-122523555\sqrt{1677}c^3
+8204669550c^3\\
&-2261431662c^2+299765011\sqrt{1677}c^2
+49035391\sqrt{1677}c\\
&+9124105328c-758171098+14032434\sqrt{1677}.
\end{aligned}
\]
O canal ordenado inversamente fornece
\[
\boxed{\mathcal M_{LT_z\to LT_z}(c)=-F_z(c).}
\]

Para a polarização transversal no plano, seja
\[
F_t(c)=
\frac{8N_t(c)}
{6403371975(1677c^2+82\sqrt{1677}c+1681)},
\]
onde
\[
\begin{aligned}
N_t(c)={}&412276614750c^6-380960249670c^5
+29454225570\sqrt{1677}c^5\\
&-12638668704\sqrt{1677}c^4
+1607273958837c^4+253735338819c^3\\
&+25443490483\sqrt{1677}c^3
-287641116955c^2+9841883847\sqrt{1677}c^2\\
&-20229243397\sqrt{1677}c-119773979985c
-312193702592-3234746619\sqrt{1677}.
\end{aligned}
\]
Então
\[
\boxed{\mathcal M_{TL_t\to TL_t}(c)=F_t(c),\qquad
\mathcal M_{LT_t\to LT_t}(c)=-F_t(c).}
\]
Os sinais são relativos à convenção de polarizações longitudinais declarada acima.

## 3. Conversões e reciprocidade

Na geometria coplanar considerada:
\[
\boxed{\mathcal M_{TL_z\to TL_t}(c)=0,\qquad
\mathcal M_{LT_z\to LT_t}(c)=0.}
\]
São regras de seleção para esta configuração, não afirmações universais sobre qualquer base ou geometria.

A conversão entre os canais ordenados mistos é não nula em geral. Calculamos
\[
\mathcal M_{TL_z\to LT_z}(c)
\]
e, independentemente, o processo fisicamente reverso, com os momentos iniciais e finais trocados e as polarizações longitudinais reorientadas. A diferença simbólica é exatamente zero:
\[
\boxed{
\mathcal M_{TL_z\to LT_z}
=\mathcal M_{LT_z\to TL_z}^{\rm reverso}.
}
\]
A comparação preliminar da etapa exploratória que não respeitava essa inversão física dos momentos não deve ser usada como teste de reciprocidade; o teste válido é o reproduzido no verificador desta etapa.

## 4. Verificação computacional

O script usa o gerador de vértices cúbico e quártico da etapa 54 e soma contato mais trocas \(s,t,u\). SymPy verifica:
- a relação de sinal entre os canais elásticos \(TL\) e \(LT\);
- as duas anulações de polarização mista na geometria coplanar;
- igualdade entre conversão \(TL\to LT\) e o processo reverso físico.

Execução concluída com código de saída zero.

## 5. Classificação e limites

**Demonstrado nesta etapa:** elementos elásticos selecionados dos setores \(LT\), relações de sinal sob troca da ordem dos modos, duas regras de seleção e reciprocidade de uma conversão \(TL\leftrightarrow LT\).

**Ainda não demonstrado:** todas as entradas \(TT\leftrightarrow TL,LT\), \(LL\leftrightarrow TL,LT\), os canais mistos com todas as combinações de polarização, a matriz completa dos nove estados ordenados e sua transformação helicoidal. Não há ainda projeção em ondas parciais nem teste de unitariedade.

## Próxima etapa

Completar as transições entre os estados mistos e os setores \(TT\) e \(LL\), construir a matriz linear ordenada completa e auditar suas relações de Bose antes da mudança para helicidades.


## Correção posterior — auditoria cinemática da etapa 66

**Todos os resultados mistos desta etapa ficam invalidados**, inclusive os elementos elásticos TL, LT, a relação de sinal entre eles, as conversões TL↔LT, e as afirmações de reciprocidade/anulação associadas. A parametrização usou módulos k≠p para os dois momentos espaciais de um estado misto no centro de massa; isso viola a conservação de momento, que exige momentos opostos de mesmo módulo.

Não usar as expressões desta etapa em uma matriz de espalhamento. A formulação correta está em modelo/correcao-cinematica-mistos-etapa66.md.
