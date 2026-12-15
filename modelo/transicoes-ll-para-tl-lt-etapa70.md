# Etapa 70 — transições do canal LL para TL/LT

## Escopo

Esta etapa calcula uma parte delimitada do bloco multicanal: o estado inicial longitudinal-longitudinal (LL) convertido em estados mistos TL e LT. Não se declara concluída a matriz de nove canais.

## Benchmark

\[
c_T^2=43/45,\qquad c_L^2=13/15,
\]
\[
c_1=1/2,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]

A amplitude é expressa em unidades \(k^4/b\), com \(c=\cos\theta\), eixo inicial \(x\), direção final \(n=(c,\sqrt{1-c^2},0)\) e polarização transversal no plano \(t=(-\sqrt{1-c^2},c,0)\). O canal transversal fora do plano usa \(z\).

## Cinemática

Para \(LL\to TL\) ou \(LL\to LT\), conservação de energia e momento dá:
\[
2c_L k=(c_T+c_L)r,
\qquad
\boxed{\frac r k=\frac{2c_L}{c_T+c_L}}.
\]
Os dois momentos finais são opostos e têm o mesmo módulo. Suas energias diferem conforme as velocidades dos ramos.

## Resultado

O gerador de vértices da etapa 54, incluindo contato e trocas \(s,t,u\), produz:
\[
\mathcal M(LL\to TL_t)
=
\mathcal M(LL\to LT_t)
=\mathcal A_{\parallel}(c),
\]
onde a expressão exata fatorada, contendo \(\sqrt{1677}\), \(c\) e \(\sqrt{1-c^2}\), é impressa e reproduzida pelo verificador desta etapa.

Para as polarizações transversais fora do plano:
\[
\boxed{\mathcal M(LL\to TL_z)=
\mathcal M(LL\to LT_z)=0.}
\]
Estes zeros são resultados da geometria coplanar e das polarizações escolhidas; não são regras universais para todo ângulo, base ou processo.

## Auditoria

O script verifica:
- conservação de energia e momento para os quatro processos;
- amplitudes reversas calculadas independentemente;
- reciprocidade elemento a elemento;
- igualdade das amplitudes no plano para TL e LT;
- anulação dos dois canais fora do plano.

A execução SymPy terminou com código de saída zero.

## Limitações

Esta etapa não calcula as transições \(TT\leftrightarrow TL/LT\), nem completa a matriz de nove canais. A matriz helicoidal, as ondas parciais, fatores de fluxo completos e unitariedade permanecem em aberto. A expressão fechada integral é preservada no script executável, evitando transcrição manual de um polinômio extenso.

## Próximo passo

Calcular as conversões dos quatro estados tensoriais ordenados \(TT_{yy},TT_{yz},TT_{zy},TT_{zz}\) para os quatro estados mistos ordenados \(TL_y,TL_z,LT_y,LT_z\), com a cinemática \(r/k=2c_T/(c_T+c_L)\), e só depois projetar as combinações de Bose.
