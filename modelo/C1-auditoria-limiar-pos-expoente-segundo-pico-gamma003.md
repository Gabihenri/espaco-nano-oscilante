# C1 — auditoria do pequeno expoente do segundo pico (γ = 0,03)

## Pergunta

O segundo máximo positivo recém-detectado permanece distinguível de zero quando se aumentam as resoluções temporal e espectral e se impõem limiares explícitos à altura do expoente?

## Protocolo executado

- nove amplitudes uniformes no intervalo operacional atual (0,7120757324; 0,7120759277];
- espaçamentos espectrais 1,25×10⁻⁵ e 6,25×10⁻⁶;
- 16384 e 32768 subpassos temporais;
- limiares de altura do segundo máximo: 0, 10⁻⁹, 10⁻⁸, 2×10⁻⁸, 5×10⁻⁸ e 10⁻⁷;
- comparação da primeira amplitude detectada para cada configuração e auditoria do determinante da monodromia.

## Resultado homologado

Workflow [CI 49790646233](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49790646233), execução concluída com sucesso.

| Limiar | Primeiro índice detectado | Amplitude correspondente | Concordância |
|---:|---:|---:|---|
| 0 | 1, com uma configuração em 0 | depende da configuração | Não |
| 10⁻⁹ | 1 | 0,7120757568125 | Sim |
| 10⁻⁸ | 4 | 0,7120758300500 | Sim |
| 2×10⁻⁸ | 7 | 0,7120759032875 | Sim |
| 5×10⁻⁸ | nenhum | — | Sim |
| 10⁻⁷ | nenhum | — | Sim |

A amplitude do índice 0 é 0,7120757324. No limiar zero, a configuração espectral mais fina com 32768 subpassos já detecta um segundo máximo nessa amplitude, enquanto as outras três configurações só o detectam no índice 1. A divergência desaparece para limiar 10⁻⁹.

O expoente do segundo máximo é extremamente pequeno: no primeiro ponto do intervalo, a configuração que o detecta apresenta aproximadamente 2,35×10⁻¹⁰; no índice 1, os valores ficam próximos de 2,95×10⁻⁹ a 3,38×10⁻⁹. O limiar de 10⁻⁸ desloca a primeira detecção para o índice 4; 2×10⁻⁸, para o índice 7. Limiares de 5×10⁻⁸ e 10⁻⁷ não são alcançados nas nove amplitudes.

Erro máximo observado no determinante da monodromia: 1,104×10⁻¹³. A execução registrou 9 amplitudes, 4 configurações e uma divergência no limiar zero.

## Interpretação

A detecção de um segundo máximo local positivo em uma malha finita é robusta para limiares positivos até 2×10⁻⁸, com onsets dependentes do limiar. A positividade estrita (limiar zero) não apresentou concordância total entre as quatro configurações. Portanto, não se deve tratar o onset anterior como uma amplitude crítica única, independente do protocolo.

O resultado principal é metodológico: positividade matemática, detectabilidade numérica e relevância dinâmica são conceitos distintos. O limiar precisa ser informado junto de qualquer onset reportado.

## Limites

A análise permanece restrita ao oscilador amortecido de Hill/Floquet com modulação prescrita, em grades finitas e com detector de máximos locais. Mesmo a concordância entre configurações não demonstra bifurcação contínua, uma banda física independente ou ressonância no Espaço Nano-Oscilante. O expoente diminuto pode ser sensível a arredondamento, janela espectral e definição operacional de máximo local.

## Próximo passo

Substituir a classificação binária baseada apenas em máximos locais por uma auditoria de sensibilidade do detector: comparar o expoente interpolado, a curvatura local, a persistência do pico ao variar janela e malha, e um controle nulo/estável. Não elevar o segundo pico a resultado físico antes de obter uma margem quantitativa acima do erro numérico e de derivar a modulação a partir do modelo geométrico.
