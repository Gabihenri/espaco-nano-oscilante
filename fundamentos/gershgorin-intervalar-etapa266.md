# Cotas de Gershgorin em aritmética intervalar — Etapa 266

## Fórmula
Para uma matriz real simétrica W, cada disco de Gershgorin fornece
\[
\lambda_{\min}(W)\ge
\min_i\left(W_{ii}-\sum_{j\ne i}|W_{ij}|\right).
\]
Se cada entrada está envolvida por um intervalo, calculamos diretamente, com operações intervalares,
\[
G_i=W_{ii}-\sum_{j\ne i}|W_{ij}|.
\]
A decisão positiva só é emitida quando o extremo inferior de cada G_i é estritamente positivo.

## Implementação
O verificador verificadores/etapa266_gershgorin_intervalar.py mantém soma, módulo e subtração no contexto mpmath.iv. Não converte extremos para mp.mpf padrão no cálculo da cota. Uma caixa é certificada pelo critério de Gershgorin somente se todos os intervalos G_i têm extremo inferior positivo.

## Escopo e ressalvas
A validade depende das garantias de inclusão e arredondamento da implementação mpmath.iv e das operações utilizadas. A presente etapa verifica a lógica da propagação e os casos de referência; não é uma auditoria formal independente da biblioteca. O critério pode ser inconclusivo em caixas largas, mesmo quando a matriz é positiva definida. Um resultado positivo aplica-se apenas à caixa efetivamente avaliada e à matriz truncada especificada.
