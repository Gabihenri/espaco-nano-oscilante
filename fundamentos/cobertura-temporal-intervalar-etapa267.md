# Cobertura temporal intervalar — Etapa 267

## Objetivo
Estender o certificado local da Etapa 266 por uma união finita de células temporais, mantendo amplitudes independentes em \([-1,1]^4\).

## Método
Particionamos \([-1,1]\) em 1, 2, 4, 8 e 16 células fechadas adjacentes. Em cada célula, construímos a Hessiana intervalar com o fundo FLRW da Etapa 262 e calculamos as cotas de Gershgorin da Etapa 266. A cobertura é completa porque as células são ordenadas, adjacentes e incluem os dois extremos.

## Resultado da CI
Execução [49697874069](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49697874069), concluída com sucesso; três testes aprovados. O workflow fixa mpmath 1.3.0.

| Número de células | Células sem certificado | Menor limite inferior de Gershgorin |
|---:|---:|---:|
| 1 | 1 | -0.7620601 |
| 2 | 0 | 0.0121394 |
| 4 | 0 | 0.2822333 |
| 8 | 0 | 0.2979398 |
| 16 | 0 | 0.3024782 |

A partição em uma célula é inconclusiva. Com duas ou mais células testadas, todas as células temporais tiveram limites inferiores estritamente positivos. O teste de aprovação exige explicitamente que todas as 16 células sejam certificadas.

## Conclusão delimitada
Sob as hipóteses de inclusão intervalar, simetria e validade das funções usadas, o critério de Gershgorin certifica positividade definida da Hessiana truncada em toda a caixa
\[
t\in[-1,1],\qquad (x,y,z,h)\in[-1,1]^4.
\]
A união das 16 células cobre o intervalo temporal fechado completo; não se trata de amostragem pontual.

## Limites
O resultado é relativo à Hessiana truncada e ao modelo implementado. Não implica estabilidade dinâmica completa, não cobre amplitudes fora do cubo nem tempos fora de \([-1,1]\). A documentação oficial do mpmath declara que iv fornece aritmética intervalar com garantia de inclusão, mas alerta que o suporte permanece experimental e que algumas funções ainda não têm suporte intervalar adequado: https://mpmath.org/doc/current/contexts.html. A conclusão permanece condicionada à correção das operações e funções intervalares utilizadas, não constituindo prova formal independente da biblioteca.
