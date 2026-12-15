# Sensibilidade à ordem adiabática da preparação em FLRW

**Data:** 15/12/2026

## Motivação

A convergência numérica anterior mostrou estabilidade ao corte, à malha e às tolerâncias do integrador. Falta separar essa robustez numérica da sensibilidade física à escolha do estado inicial. Esta etapa compara preparações WKB2 e WKB4.

## Protocolo

No fundo de referência \(a=\eta^2\), em \(\eta_0=1\), são preparados estados por \(W^{[2]}=\omega+W^{(2)}\) e \(W^{[4]}=\omega+W^{(2)}+W^{(4)}\). Para cada ordem, os dados físicos \(\varphi,\varphi'\) são impostos nos fundos \(p=2,2.5\). A evolução usa o mesmo conjunto de modos, parâmetros e transformações Bogoliubov do experimento de dados comuns.

WKB2 e WKB4 são estados iniciais diferentes. Logo, sua diferença é sensibilidade à preparação, não erro de integração nem convergência de um mesmo estado.

## Validações

O verificador audita positividade da frequência inicial, Wronskiano, reconstrução dos dados físicos, continuidade analítica e igualdade dos observáveis iniciais entre os fundos dentro de cada ordem. Resultados e conclusão serão acrescentados após a CI.


## Resultado da CI

A execução [49638192438](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49638192438) foi aprovada.

- \(W^{[2]}_{\min}=0.4992104340\); \(W^{[4]}_{\min}=1.000000000\), ambos positivos.
- Erro máximo do Wronskiano: \(4.441\times10^{-16}\).
- Reconstrução dos dados físicos comuns: \(8.882\times10^{-16}\).
- Resíduo relativo máximo da continuidade analítica: \(3.578\times10^{-11}\).
- Desacordo geométrico inicial máximo dentro de cada preparação: \(1.416\times10^{-15}\).

Maior diferença absoluta entre as respostas WKB2 e WKB4, agregando seis estados e dois fundos: \(3.52488132\times10^{-1}\) em \(\eta=1\), \(4.19597754\times10^{-2}\) em \(\eta=1.2\), \(3.80627835\times10^{-3}\) em \(\eta=1.5\) e \(2.14823951\times10^{-3}\) em \(\eta=2\).

A preparação adiabática influencia quantitativamente a resposta. WKB2 e WKB4 são estados diferentes, portanto não se trata de erro numérico. Nenhum deles é declarado estado Hadamard exato; a escolha física continua sem derivação a partir do mecanismo nano-oscilante.
