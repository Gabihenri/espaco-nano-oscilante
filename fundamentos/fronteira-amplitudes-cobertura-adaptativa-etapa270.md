# Fronteira de amplitude e cobertura adaptativa Arb — Etapa 270

## Pergunta
Até que escala de amplitudes o critério intervalar de Gershgorin certifica a Hessiana truncada no intervalo temporal \([-1,1]\), e o refinamento adaptativo reduz células inconclusivas?

## Método
- Arb/python-flint 0.9.0, precisão de 70 dígitos.
- Varredura exploratória de \(s=4,8,12,16,24,32,48,64\), para cubos \([-s,s]^4\).
- Partições uniformes de 16, 32 e 64 células.
- Algoritmo adaptativo: começa com \([-1,1]\); subdivide ao meio somente células sem quatro cotas inferiores de Gershgorin positivas, até profundidade máxima 8.
- Todas as fronteiras temporais são racionais exatas; filhos fechados adjacentes cobrem exatamente a célula-pai.

## Interpretação
A maior escala da lista com todas as células certificadas é apenas um limite inferior para a região de amplitudes demonstrada entre os pontos testados. A primeira escala inconclusiva não é um limiar físico nem prova de autovalor negativo. O método adaptativo só certifica uma caixa quando cada folha da cobertura tem quatro limites inferiores positivos.

## Limites
O resultado aplica-se à Hessiana truncada herdada da Etapa 254, ao fundo e à caixa temporal declarados. Aumentar a precisão não corrige erros de modelagem. O refinamento temporal não subdivide as amplitudes; se a inconclusão vier da largura da caixa de amplitudes, a bisseção temporal pode não resolvê-la. Não implica estabilidade dinâmica completa nem validade física da truncagem em regime não perturbativo.
