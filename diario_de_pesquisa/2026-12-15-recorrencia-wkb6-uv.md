# Recorrência WKB de sexta ordem e teste UV

**Data:** 15/12/2026

## Pergunta

Aumentar a ordem de preparação adiabática de WKB4 para WKB6 melhora a cauda ultravioleta da transformação de Bogoliubov e a convergência da energia de excitação relativa?

## Método e correção

Para o campo escalar massivo minimamente acoplado no fundo prescrito \(a(\eta)=\eta^2\), \(m=1\), \(\eta_0=1\), foram coletados diretamente os coeficientes \(C_2,C_4,C_6\) da equação de Riccati. A recorrência é \(W^{(2n)}=-C_{2n}/(2\omega)\). O código inclui verificações simbólicas exatas de cancelamento.

A primeira implementação tentou obter \(W^{(6)}\) por expansão genérica de série racional do SymPy. O processo excedeu o tempo operacional. Foi substituído pela coleta explícita dos coeficientes, sem relaxar a identidade matemática.

## Resultados numéricos

A comparação WKB4/WKB6 em 257 pontos logarítmicos \(8\le k\le2048\) encontrou:
- frequência mínima WKB4 \(7.937366634231\);
- frequência mínima WKB6 \(7.937336056781\);
- erro máximo da identidade de Bogoliubov \(8.882\times10^{-16}\);
- erros de Wronskiano \(4.441\times10^{-16}\) (WKB4) e \(2.220\times10^{-16}\) (WKB6);
- ajuste \(|\beta_{4,6}|\sim k^{-8.489158}\) para \(k\ge64\).

A integral \(I(K)=\int^K dk\,k^3|\beta|^2\) estabilizou em \(2.107104820781\times10^{-9}\) entre \(K=512\) e \(K=2048\).

## Validação

As execuções otimizadas iniciais foram aprovadas em CI (runs 49640395503 e 49640389999). Depois acrescentei asserções simbólicas explícitas para \(C_2+2\omega W^{(2)}=0\), \(C_4+2\omega W^{(4)}=0\) e \(C_6+2\omega W^{(6)}=0\); a validação dessa revisão está pendente.

## Interpretação e limites

A comparação WKB4/WKB6 apresenta cauda mais rápida do que a comparação WKB2/WKB4 anteriormente medida. A integral de energia de excitação relativa converge rapidamente na janela UV testada. O ajuste de potência em faixa finita não prova lei assintótica; a integral finita não implica Hadamard; WKB6 continua sendo truncagem finita. Nenhuma conclusão sobre retroação, energia escura ou origem nano-oscilante é autorizada.

## Próximo passo

Aguardar a CI com as asserções simbólicas finais. Depois, estudar WKB8 ou formular um critério de estado adiabático de ordem arbitrária e sua relação precisa com Hadamard, sem confundir ordem de subtração do tensor com ordem de preparação do estado.
