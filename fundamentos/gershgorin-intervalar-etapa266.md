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

## Resultado final da CI
Execução [49697741482](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49697741482), concluída com sucesso: cinco testes aprovados. A suíte exige explicitamente simetria da Hessiana intervalar, positividade na caixa local e na caixa temporal/amplitudes herdada da Etapa 265, e inclui uma caixa maior de controle que deve permanecer inconclusiva.

Limites inferiores observados:
- Referência \(t=0\), amplitudes nulas: \(1\) em todas as linhas.
- \(t\in[-0.01,0.01]\), amplitudes \([-0.1,0.1]^4\): mínimo entre as linhas \(0.9826757216\).
- \(t\in[-0.1,0.1]\), amplitudes \([-1,1]^4\): mínimo entre as linhas \(0.7998071246\).

Na caixa maior \(t\in[-1,1]\), amplitudes \([-2,2]^4\), três limites inferiores são negativos (mínimo aproximado \(-2.79066\)); o critério não certifica positividade. Isso é inconclusivo e não demonstra instabilidade.

## Implementação
O verificador verificadores/etapa266_gershgorin_intervalar.py não converte extremos para mp.mpf padrão no cálculo da cota. O extremo inferior é consultado apenas para decidir se o intervalo G_i está estritamente acima de zero.

## Escopo e ressalvas
A documentação oficial do mpmath descreve iv como aritmética intervalar com garantia básica de inclusão, mas também alerta que o suporte permanece experimental e que algumas funções ainda não suportam intervalos corretamente: https://mpmath.org/doc/current/contexts.html. Portanto, o resultado é um certificado computacional condicionado à correta inclusão das funções efetivamente usadas pelo fundo e pela Hessiana; não é prova formal independente da biblioteca.

A certificação refere-se à matriz truncada e às caixas indicadas, não à dinâmica completa, à Hessiana de ordem superior ou a todo o domínio temporal. Gershgorin é suficiente, mas não necessário: uma caixa não certificada é inconclusiva, não prova de instabilidade.
