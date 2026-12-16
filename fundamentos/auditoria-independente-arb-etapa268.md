# Auditoria independente com Arb — Etapa 268

## Motivação
As Etapas 262–267 usam mpmath.iv. Esta etapa reconstrói a avaliação intervalar da Hessiana truncada com Arb, por meio do pacote python-flint, evitando reutilizar o motor intervalar do mpmath.

## Método
- Aritmética de bolas Arb com precisão decimal configurada em 60 dígitos.
- Enclosures do fundo FLRW reconstruídos a partir de monotonicidade de \(\tanh\), \(\operatorname{sech}\) e do fator de escala.
- As expressões simbólicas da Hessiana truncada da Etapa 254 são avaliadas com substituições Arb.
- As cotas de Gershgorin são construídas usando \(\operatorname{abs\_upper}\), que fornece limite superior rigoroso para o módulo, e limites inferiores arredondados para fora nas diagonais.
- O workflow fixa python-flint 0.9.0 e SymPy.

## Critérios
1. A matriz no ponto de referência deve conter a identidade.
2. A partição temporal em 16 células deve cobrir \([-1,1]\) sem lacunas e todas as células devem receber cotas de Gershgorin estritamente positivas.
3. A caixa temporal não subdividida deve permanecer inconclusiva.
4. Uma caixa local pequena deve receber certificado positivo.

## Independência e limites
Arb/FLINT é um motor de bolas com propagação rigorosa de erro, independente do mpmath.iv. Contudo, a reconstrução ainda importa as expressões simbólicas do modelo da Etapa 254: a independência é numérica/intervalar, não uma derivação física ou algébrica independente. A correção do modelo simbólico e da tradução das fórmulas continua sendo uma hipótese auditável.

Um sucesso pode corroborar a inclusão e a positividade computada na Etapa 267 para a mesma Hessiana truncada e a mesma caixa. Não demonstra estabilidade dinâmica completa, não estende a amplitudes ou tempos fora da caixa, e não prova que a truncagem represente toda a teoria física.
