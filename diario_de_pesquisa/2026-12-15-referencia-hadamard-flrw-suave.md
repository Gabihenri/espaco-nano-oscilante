# Referência Hadamard por evolução FLRW suave

**Data:** 15/12/2026

## Pergunta

É possível construir uma referência Hadamard para o campo escalar de teste no mesmo fundo local \(a(\eta)=\eta^2\), sem declarar uma truncagem WKB finita como estado exato?

## Construção

Foi definida uma extensão suave do fundo:
\[
a(\eta)=1+s(\eta-\tfrac12)(\eta^2-1),
\]
onde \(s=0\) para argumento não positivo, \(s=1\) para argumento pelo menos um e, no intervalo unitário, \(s=e^{-1/t}/(e^{-1/t}+e^{-1/(1-t)})\). Essa função é \(C^\infty\), positiva e plana nos extremos. Portanto, \(a=1\) no passado \(\eta\le1/2\) e \(a=\eta^2\) a partir de \(\eta=1\).

No passado estático, foi escolhido o vácuo de Minkowski do campo escalar livre, massivo e minimamente acoplado. O estado inicial é Hadamard; a propagação da equação de Klein–Gordon em geometria suave e globalmente hiperbólica preserva essa propriedade. Isso constrói uma referência Hadamard exata no instante \(\eta=1\).

## Comparação numérica

Os modos de referência foram integrados até \(\eta=1\) e comparados com dados iniciais WKB4/WKB6. A faixa foi limitada a \(2\le k\le32\), com duas resoluções de passo.

| k | beta WKB4 | beta WKB6 | diferença entre módulos complexos |
|---:|---:|---:|---:|
| 8 | 6.872534625528e-2 | 6.872355288053e-2 | 2.090301239451e-6 |
| 16 | 9.246873300200e-3 | 9.246847021854e-3 | 3.042289873920e-8 |
| 32 | 1.810179213297e-3 | 1.810178751747e-3 | 4.680399714531e-10 |

Erro Wronskiano \(2.887e-15\); erros de normalização Bogoliubov \(2.998e-15\) e \(3.109e-15\). A mudança relativa máxima em beta sob refinamento de passo foi \(1.190e-11\). CI aprovada: run 49642106201.

Uma exploração anterior com \(k\) até 2048 mostrou contaminação numérica no coeficiente de mistura e seu ajuste de potência foi descartado. Não usar aquele expoente. O protocolo foi restringido à faixa em que o integrador e o teste de refinamento sustentam a comparação.

## Conclusão

Temos uma referência Hadamard por construção analítica e uma validação numérica da evolução modal em faixa finita. Os valores finitos de \(\beta\) não constituem teste microlocal. A classificação de estados adiabáticos finitos continua dada pelo teorema de Pirk: a condição Hadamard exige ordem infinita no cenário Robertson–Walker espacialmente plano. O estudo não calcula retroação nem liga o campo de teste à hipótese nano-oscilante.

## Próximo passo

Formular explicitamente uma família de dados de Cauchy de ordem adiabática infinita, com controle do resto e da suavidade em \(k\), ou usar diretamente a referência Hadamard construída para estudar diferenças de funções de dois pontos. Não alegar Hadamard para uma truncagem finita.
