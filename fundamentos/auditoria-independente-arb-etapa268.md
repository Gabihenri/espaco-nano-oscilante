# Auditoria independente com Arb — Etapa 268

## Motivação
As Etapas 262–267 usam mpmath.iv. Esta etapa reconstrói a avaliação intervalar da Hessiana truncada com Arb, por meio do pacote python-flint, evitando reutilizar o motor intervalar do mpmath.

## Método
- Aritmética de bolas Arb/FLINT com precisão configurada em 70 dígitos.
- Enclosures do fundo FLRW reconstruídos a partir da monotonicidade de \(\tanh\), \(\operatorname{sech}\) e do fator de escala.
- As expressões simbólicas da Hessiana truncada da Etapa 254 são avaliadas com substituições Arb.
- As cotas de Gershgorin usam \(\operatorname{abs\_upper}\), limite superior rigoroso para o módulo, e limites inferiores arredondados para fora nas diagonais.
- O workflow fixa python-flint 0.9.0, SymPy e NumPy.

## Resultado da CI
Execução [49698400703](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49698400703), concluída com sucesso: **8 testes aprovados**. A suíte inclui simetria simbólica exata dos blocos, identidade no ponto de referência, caixa local positiva, refinamentos temporais e rejeição de intervalo invertido.

Resultados reproduzidos nos logs Arb:
| Células temporais em \([-1,1]\) | Células inconclusivas | Menor limite inferior entre as linhas/células |
|---:|---:|---:|
| 1 | 1 | inconclusivo |
| 2 | 1 | -1.1139097225 |
| 4 | 0 | 0.2523503689 |
| 8 | 0 | 0.2911756818 |
| 16 | 0 | 0.3008797865 |

A partição em 16 células cobre \([-1,1]\) sem lacunas. Todas as células obtêm limites inferiores estritamente positivos para as quatro linhas. A partição em 4 e 8 células também passa; 1 e 2 células não certificam o domínio inteiro.

## Confronto com a Etapa 267
A Etapa 267, via mpmath.iv, obteve mínimo de aproximadamente \(0.3024782\) na partição em 16 células. Arb obteve \(0.3008797865\). A diferença é compatível com enclosures conservadores distintos; o ponto relevante é que os dois limites inferiores permanecem positivos e certificam a mesma caixa matemática, sob as hipóteses de inclusão de cada backend.

## Independência e limites
Arb/FLINT é um motor de bolas com propagação rigorosa de erro, independente do mpmath.iv. Referências: https://python-flint.readthedocs.io/en/stable/arb.html e https://flintlib.org/doc/arb/index.html.

A independência é numérica/intervalar, não uma derivação física ou algébrica independente: a avaliação importa as expressões simbólicas do modelo da Etapa 254. A tradução das fórmulas para o backend Arb e os enclosures de monotonicidade também permanecem auditáveis.

O resultado corrobora a positividade da mesma Hessiana truncada em
\[
t\in[-1,1],\qquad (x,y,z,h)\in[-1,1]^4.
\]
Não demonstra estabilidade dinâmica completa, não estende a amplitudes ou tempos fora da caixa e não prova que a truncagem represente toda a teoria física.
