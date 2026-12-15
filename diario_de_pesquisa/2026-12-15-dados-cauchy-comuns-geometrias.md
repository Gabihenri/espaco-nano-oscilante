# Resposta geométrica com dados quânticos iniciais comuns em FLRW

**Data:** 15/12/2026

## Motivação

O estudo anterior definiu um estado WKB4 de referência separadamente em cada geometria. Isso misturava a resposta dinâmica do fundo com diferenças na preparação do estado. Nesta etapa, fixamos dados físicos de Cauchy comuns para o campo escalar e sua derivada conforme em \(\eta=1\).

## Método

Os dados comuns são obtidos uma única vez do estado WKB4 finito no fundo \(a=\eta^2\). Em seguida, são convertidos em dados de \(v=a\varphi\) para cada geometria \(a=\eta^p\), com \(p=2,2.5\). A mesma transformação de Bogoliubov gaussiana é aplicada em ambos os fundos.

A comparação acompanha \(\Delta\rho\) e \(\Delta P\), diferenças entre o estado excitado e a referência na mesma geometria. Contratermos locais comuns cancelam. A conservação é testada com derivada analítica dos integrandos exatos.

O estado comum é uma preparação WKB4 em tempo finito; não é afirmado como Hadamard exato. A geometria é prescrita, sem retroação semiclassica ou ação do setor nano-oscilante.


## Resultado validado

CI aprovada: [run 49637162723](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49637162723).

O erro de reconstrução dos dados físicos comuns foi \(1.110\times10^{-16}\); o erro do Wronskiano, \(3.331\times10^{-16}\); e o resíduo relativo máximo de conservação, \(2.747\times10^{-11}\). A diferença inicial entre os dois fundos para \((\Delta\rho,\Delta P)\) foi somente \(7.841\times10^{-16}\).

Para \(b=0.1,\theta=0\), em \(\eta=1.2\), \(\Delta\rho=8.648711\times10^{-3}\) para \(p=2\) e \(7.126625\times10^{-3}\) para \(p=2.5\). Em \(\eta=1.5\), os valores são \(1.501306\times10^{-4}\) e \(2.502970\times10^{-4}\). O estado inicial é comum; a separação surge pela evolução em fundos distintos.

Conclusão: há dependência geométrica da resposta para dados físicos de Cauchy comuns, dentro do protocolo e corte numérico usados. A preparação WKB4 é finita no tempo e não foi demonstrada como Hadamard exata; não há retroação nem ação nano-oscilante.
