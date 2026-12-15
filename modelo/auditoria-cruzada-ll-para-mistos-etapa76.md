# Etapa 76 — auditoria cruzada das transições LL para TL/LT

## Objetivo
Consolidar e reproduzir independentemente as transições inelásticas do estado longitudinal-longitudinal para estados mistos, comparando as ordenações finais TL e LT.

## Benchmark
\[
c_T^2=43/45,\qquad c_L^2=13/15,\qquad
c_1=1/2,\quad c_2=1,\quad \Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
As amplitudes são expressas em unidades \(k^4/b\). A direção inicial é \(x\), a direção final \(n=(c,\sqrt{1-c^2},0)\), a polarização transversal no plano é \(t=(-\sqrt{1-c^2},c,0)\), e a polarização fora do plano é \(z\).

## Cinemática
\[
2c_Lk=(c_L+c_T)r,\qquad
\boxed{r/k=2c_L/(c_L+c_T)
=2\sqrt{195}/(\sqrt{195}+\sqrt{215}).}
\]
Os momentos de cada par são opostos, com módulos iguais. As frequências são próprias dos ramos longitudinais e transversais.

## Resultado cruzado
A avaliação independente dos dois estados finais fornece:
\[
\boxed{\mathcal M(LL\to TL_t)=\mathcal M(LL\to LT_t)
=\mathcal A_{\parallel}(c),}
\]
com expressão exata reproduzida pelo script.
Na direção fora do plano:
\[
\boxed{\mathcal M(LL\to TL_z)=\mathcal M(LL\to LT_z)=0.}
\]
Os zeros são específicos da geometria coplanar e das polarizações escolhidas.

## Auditoria
O verificador monta novamente vértices cúbicos e quárticos do gerador da etapa 54, soma contato e trocas \(s,t,u\), e calcula os processos reversos pela inversão independente das pernas externas. Confirma:
- conservação de energia e momento;
- igualdade entre os dois canais no plano;
- anulação dos dois canais fora do plano;
- igualdade entre amplitude direta e reversa para cada elemento.

Execução SymPy concluída com código de saída zero.

## Interpretação e limites
A igualdade TL/LT no plano é uma propriedade verificada para este benchmark, esta cinemática e esta convenção de fases. Não é uma identidade universal de qualquer teoria ou base. Esta etapa fecha uma auditoria específica das transições LL para estados mistos; não completa a matriz de nove canais, a simetrização de Bose geral, a base helicoidal nem as ondas parciais. Nenhuma conclusão de unitariedade perturbativa é extraída.

## Próximo passo
Prosseguir com a organização sistemática das amplitudes em uma base de dois-fônons com estados ordenados e simetrizados, incluindo explicitamente fatores de normalização e densidades de estados dos ramos com velocidades distintas.
