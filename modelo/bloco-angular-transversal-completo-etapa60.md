# Etapa 60 — bloco angular transversal completo

## Objetivo e convenções

Completar a matriz angular transversal incluindo as transições entre polarizações no plano e fora do plano, bem como o estado misto Bose-simetrizado.

Benchmark:
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15}.
\]
Tomamos \(b=k=1\), energia comum e momento longitudinal \(p/k=c_T/c_L=\sqrt{1677}/39\).

Defina \(c=\cos\theta\), \(s=\sqrt{1-c^2}\), \(\hat n=(c,s,0)\), \(\hat t=(-s,c,0)\). A base transversal inicial é \((\hat y,\hat z)\) e a final \((\hat t,\hat z)\). O estado misto é simetrizado:
\[
|tz_+\rangle=\frac{|t,z\rangle+|z,t\rangle}{\sqrt2}.
\]

## Método

Cada entrada é calculada diretamente do contato quártico e das trocas \(s,t,u\). Os vértices cúbicos internos são tratados como vetores no espaço dos campos. A soma dos propagadores é feita com:
\[
P_L=\frac{QQ^T}{Q^2},\qquad P_T=I-P_L,
\]
\[
\frac{P_L}{\Omega^2-c_L^2Q^2}
+\frac{P_T}{\Omega^2-c_T^2Q^2}.
\]
Para \(Q=0\), soma-se a base cartesiana completa com denominador comum \(\Omega^2\).

## Bloco transversal completo

Na base \((TT_{zz},TT_{tt},TT_{tz}^{(+)})\), em unidades \(k^4/b\):
\[
\boxed{
M_{TT}(c)=
\begin{pmatrix}
\frac{8(50625c^2+136969)}{1279395}
&
\frac{8(79335c^2+253747)}{7053075}
&0\\[4pt]
\frac{8(79335c^2+253747)}{7053075}
&
\frac{8(222750c^4+476645c^2+238607)}{6396975}
&0\\[4pt]
0&0&
\frac{16c(4250475c^2+9421109)}{275069925}
\end{pmatrix}.
}
\]

O bloco é simétrico. Os elementos que conectam o estado misto aos estados diagonais são nulos para esta geometria coplanar. A amplitude do estado misto consigo mesmo é ímpar em \(c\), e portanto se anula a \(90^\circ\), mas não para ângulo geral.

## Conversão do estado misto para o setor longitudinal

O cálculo explícito, incluindo contato e três canais de troca, fornece:
\[
\boxed{M_{TT_{tz}^{(+)}\to LL}(c)=0,\qquad
M_{LL\to TT_{tz}^{(+)}}(c)=0.}
\]
A anulação é compatível com a reflexão na direção perpendicular ao plano de espalhamento. É uma regra de seleção desta configuração e paridade, não universal para bases arbitrárias.

## Testes reproduzíveis

O verificador:
1. importa o gerador de vértices da etapa 54;
2. gera as nove entradas do bloco transversal;
3. confirma as quatro expressões analíticas;
4. testa reciprocidade elemento a elemento;
5. verifica as identidades em \(c=0\) contra a etapa 58;
6. calcula as duas conversões misto-longitudinal e confirma que se anulam.

## Classificação

**Demonstrado:** bloco angular \(3\times3\) completo do setor TT nesta base, reciprocidade, expressão não nula do canal misto e anulação das conversões mistas para LL.

**Ainda em aberto:** base completa de todos os canais com polarizações, transformação de helicidade para ondas parciais, normalização de Bose/fluxo, projeção angular e teste de unitariedade. O bloco TT não deve ser confundido com a matriz completa de espalhamento.

## Próxima etapa

Combinar o bloco transversal com os canais \(TT_{zz,tt}\leftrightarrow LL\) e \(LL\to LL\), verificar reciprocidade e construir a matriz angular completa na base escolhida. Depois, preparar a projeção em ondas parciais com os fatores de estado idêntico e velocidades distintas.
