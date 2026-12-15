# Sensibilidade à ordem adiabática da preparação em FLRW

**Data:** 15/12/2026

## Motivação

A convergência numérica anterior mostrou estabilidade ao corte, à malha e às tolerâncias do integrador. Falta separar essa robustez numérica da sensibilidade física à escolha do estado inicial. Esta etapa compara preparações WKB2 e WKB4.

## Protocolo

No fundo de referência \(a=\eta^2\), em \(\eta_0=1\), são preparados estados por \(W^{[2]}=\omega+W^{(2)}\) e \(W^{[4]}=\omega+W^{(2)}+W^{(4)}\). Para cada ordem, os dados físicos \(\varphi,\varphi'\) são impostos nos fundos \(p=2,2.5\). A evolução usa o mesmo conjunto de modos, parâmetros e transformações Bogoliubov do experimento de dados comuns.

WKB2 e WKB4 são estados iniciais diferentes. Logo, sua diferença é sensibilidade à preparação, não erro de integração nem convergência de um mesmo estado.

## Validações

O verificador audita positividade da frequência inicial, Wronskiano, reconstrução dos dados físicos, continuidade analítica e igualdade dos observáveis iniciais entre os fundos dentro de cada ordem. Resultados e conclusão serão acrescentados após a CI.
