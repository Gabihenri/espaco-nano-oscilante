# Fronteira de amplitude e cobertura adaptativa Arb — Etapa 270

## Pergunta
Até que escala de amplitudes o critério intervalar de Gershgorin certifica a Hessiana truncada no intervalo temporal \([-1,1]\), e o refinamento adaptativo reduz células inconclusivas?

## Método
- Arb/python-flint 0.9.0, precisão de 70 dígitos.
- Varredura exploratória de \(s=4,8,12,16,24,32,48,64\), para cubos \([-s,s]^4\).
- Partições uniformes de 16, 32 e 64 células.
- Algoritmo adaptativo: começa com \([-1,1]\); subdivide ao meio somente células sem quatro cotas inferiores de Gershgorin positivas, até profundidade máxima 8.
- Todas as fronteiras temporais são racionais exatas; filhos fechados adjacentes cobrem exatamente a célula-pai.

## Resultados da CI
[Execução 49699138561](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49699138561): sucesso, cinco testes aprovados.

### Varredura uniforme — células inconclusivas
| Escala \(s\) | 16 células | 32 células | 64 células |
|---:|---:|---:|---:|
| 4 | 0 | 0 | 0 |
| 8 | 7 | 11 | 20 |
| 12 | 10 | 17 | 33 |
| 16 | 12 | 21 | 41 |
| 24 | 14 | 27 | 52 |
| 32 | 16 | 31 | 59 |
| 48 | 16 | 32 | 64 |
| 64 | 16 | 32 | 64 |

Para \(s=4\), o menor limite inferior de Gershgorin reportado foi 0.2680980, 0.2762433 e 0.2795666, respectivamente, nas malhas 16, 32 e 64. Em \(s=8\), a malha de 16 células já apresenta sete células inconclusivas; aumentar a subdivisão uniforme não resolveu todas elas nesta implementação.

### Refinamento adaptativo — profundidade máxima 8
| Escala \(s\) | Folhas certificadas | Folhas inconclusivas | Profundidade usada |
|---:|---:|---:|---:|
| 4 | 6 | 0 | 3 |
| 8 | 17 | 68 | 8 |
| 12 | 12 | 126 | 8 |
| 16 | 11 | 158 | 8 |
| 24 | 10 | 201 | 8 |
| 32 | 7 | 232 | 8 |
| 48 | 0 | 256 | 8 |
| 64 | 0 | 256 | 8 |

O algoritmo adaptativo certifica toda a cobertura temporal em \(s=4\). Para \(s\geq8\), a profundidade máxima foi atingida com folhas inconclusivas. Isso indica que subdivisão temporal isolada não é suficiente para essas caixas.

## Interpretação
A maior escala integral da varredura com certificação completa é \(s=4\). A primeira escala testada acima dela, \(s=8\), não foi integralmente certificada. Não se realizou uma busca contínua ou uma bisseção de limiar; portanto, não se afirma que o limiar de Gershgorin seja exatamente 4 ou que exista uma fronteira física nessa escala.

Uma célula inconclusiva significa somente que as quatro cotas inferiores de Gershgorin não foram todas positivas. Não prova autovalor negativo, indefinição ou instabilidade.

## Limites
O resultado aplica-se à Hessiana truncada herdada da Etapa 254, ao fundo e à caixa temporal declarados. A subdivisão foi apenas temporal; amplitudes permaneceram como uma caixa conjunta. O método não implica estabilidade dinâmica completa nem validade física da truncagem em regime não perturbativo.
