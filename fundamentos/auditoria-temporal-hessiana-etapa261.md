# Auditoria temporal do cubo de amplitudes — Etapa 261

## Construção
A Hessiana modal normalizada é avaliada em \(t\in[-3,3]\). Para cada tempo, a matriz no vetor nulo e os quatro coeficientes de amplitude são reconstruídos a partir das avaliações nos vetores canônicos. A reconstrução é confrontada com avaliações diretas em amplitudes intermediárias.

## Cubo herdado
O raio usado é \(r_0=250000/30039\), obtido na Etapa 260 exclusivamente para \(t=0\). Em cada nó temporal são examinados os 81 vértices de \(\{-r_0,0,r_0\}^4\).

## Limite lógico
A positividade em uma malha temporal finita não prova positividade em todo o intervalo. Um único autovalor não positivo em um nó refuta a preservação do cubo nesse intervalo. O experimento não é um certificado intervalar nem substitui uma prova uniforme.

## Reprodutibilidade
O verificador usa o modelo simbólico compartilhado da Etapa 254 e a função de amplitudes independentes introduzida na Etapa 258. A CI registra os menores autovalores e seus vetores de amplitude para cada nó.
