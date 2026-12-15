# Etapa 75 — transição inelástica LL para LT

## Escopo e benchmark

Esta etapa calcula, a partir do gerador de vértices da etapa 54, os canais ordenados
\[
LL\longrightarrow LT_t,\qquad LL\longrightarrow LT_z.
\]
Mantém-se o benchmark
\[
c_T^2=43/45,\quad c_L^2=13/15,\quad
c_1=1/2,\quad c_2=1,\quad \Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
As amplitudes são expressas em unidades \(k^4/b\), com \(c=\cos\theta\) e
\(R=\sqrt{1677}\).

## Cinemática de centro de massa

Como o estado inicial tem duas pernas longitudinais e o final uma longitudinal e uma transversal,
\[
2c_L k=(c_L+c_T)r,
\qquad
\boxed{\frac rk=\frac{2c_L}{c_L+c_T}
=\frac{2\sqrt{195}}{\sqrt{195}+\sqrt{215}}.}
\]
Os momentos de cada par são opostos e de mesmo módulo. As energias dependem da espécie de cada perna.

## Resultados

Na geometria coplanar e na base transversal final \((t,z)\):
\[
\boxed{\mathcal M(LL\to LT_z)=0.}
\]
O canal \(LL\to LT_t\) é não nulo. Sua expressão algébrica fatorada, com coeficientes racionais e \(R=\sqrt{1677}\), é gerada integralmente pelo verificador reproduzível:
`verificadores/verificar_transicoes_ll_para_lt_etapa75.py`.
O script imprime a expressão exata, sem aproximação numérica nem amplitudes pré-carregadas.

## Auditoria

O cálculo soma o contato quártico e as trocas \(s,t,u\), usando os propagadores transversais e longitudinais. Para os dois canais, o verificador testa:
- soma dos quatro momentos espaciais igual a zero;
- soma das quatro energias assinadas igual a zero;
- processo reverso montado independentemente;
- igualdade da amplitude direta e reversa na convenção de fase escolhida.

Resultado computacional: SymPy terminou com código zero; ambos os canais passaram pelos testes.

## Limitações

O zero de \(LL\to LT_z\) é uma regra de seleção desta geometria coplanar e polarizações escolhidas, não uma afirmação geral. Esta etapa completa apenas as duas saídas LT do estado LL. Ainda faltam a organização Bose/helicidade global, a matriz angular completa de nove canais e a projeção em ondas parciais. Nenhuma conclusão de unitariedade é extraída aqui.
