# Cotas de Gershgorin em aritmética intervalar — Etapa 266

## Fórmula e decisão
Para uma matriz real simétrica \(W\), o teorema de Gershgorin implica
\[
\lambda_{\min}(W)\ge
\min_i\left(W_{ii}-\sum_{j\ne i}|W_{ij}|\right).
\]
Com entradas intervalares, calculamos
\[
G_i=W_{ii}-\sum_{j\ne i}|W_{ij}|
\]
mantendo módulo, soma e subtração no contexto mpmath.iv. A decisão positiva requer \(\underline{G_i}>0\) em todas as linhas.

## Resultados da CI
Execução [49696749174](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49696749174), concluída com sucesso. Cinco testes passaram após reforço da suíte para exigir explicitamente a positividade da caixa ampla e a simetria da matriz intervalar.

Limites inferiores observados nos logs:
- Referência \(t=0\), amplitudes nulas: \(1\) em todas as linhas.
- \(t\in[-0.01,0.01]\), amplitudes \([-0.1,0.1]^4\): mínimo entre as linhas \(0.9826757216\).
- \(t\in[-1,1]\), amplitudes \([-2,2]^4\): mínimo entre as linhas \(0.7998071246\).

As linhas da Hessiana foram envolvidas por intervalos e a matriz foi testada como simétrica entrada a entrada. Assim, pelo critério de Gershgorin, a Hessiana truncada avaliada é positiva definida em cada uma dessas caixas, condicionada à validade das operações intervalares empregadas.

## Implementação
O verificador verificadores/etapa266_gershgorin_intervalar.py não converte extremos para mp.mpf padrão no cálculo da cota. O extremo inferior é consultado apenas para decidir se o intervalo G_i está estritamente acima de zero.

## Escopo e ressalvas
A certificação refere-se à matriz truncada e às caixas indicadas, não à dinâmica completa, à Hessiana de ordem superior ou a todo o domínio temporal. A garantia matemática depende das propriedades de inclusão e arredondamento de mpmath.iv; esta etapa não constitui auditoria formal independente da biblioteca. Gershgorin é suficiente, mas não necessário: uma caixa não certificada seria inconclusiva, não prova de instabilidade.
