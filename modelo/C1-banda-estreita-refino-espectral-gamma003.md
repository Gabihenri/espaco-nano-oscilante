# C1 — refinamento espectral local da banda estreita (γ = 0,03)

## Motivação

A varredura global anterior (CI 49799255691) sugeriu que uma segunda componente positiva apareceria somente acima de certas amplitudes. Contudo, a grade global tinha Δω = 2,5×10⁻⁵, comparável à largura estimada da banda. A hipótese alternativa era subamostragem espectral.

## Protocolo

- γ = 0,03;
- janela local [0,6380366; 0,6381966], centrada em ω = 0,6381166;
- Δω = 10⁻⁶ (161 pontos);
- cinco amplitudes: 0,7120757568125; 0,7120757812250; 0,7120758056375; 0,7120758300500; 0,7120758544625;
- 8192, 16384 e 32768 subpassos por período;
- contagem de componentes μ>0, extremos por interpolação linear, máximos e determinante da monodromia.

## Resultado homologado — CI 49801579192

A CI concluiu com sucesso nas 15 combinações. **Uma componente positiva local foi encontrada em todas as cinco amplitudes e nas três resoluções temporais.** Logo, a banda estreita já estava presente no extremo inferior testado; a ausência em parte das varreduras globais anteriores decorreu da resolução espectral insuficiente, não de evidência de nascimento da banda nessa faixa.

Resumo para 8192 / 16384 / 32768 subpassos:

| ε | μ máximo (8192 → 32768) | Largura interpolada em 32768 |
|---:|---:|---:|
| 0,7120757568125 | 1,2680×10⁻⁹ → 3,3734×10⁻⁹ | 1,8533×10⁻⁵ |
| 0,7120757812250 | 4,4091×10⁻⁹ → 6,5145×10⁻⁹ | 2,5757×10⁻⁵ |
| 0,7120758056375 | 7,5502×10⁻⁹ → 9,6556×10⁻⁹ | 3,1362×10⁻⁵ |
| 0,7120758300500 | 1,0691×10⁻⁸ → 1,2797×10⁻⁸ | 3,6104×10⁻⁵ |
| 0,7120758544625 | 1,3832×10⁻⁸ → 1,5938×10⁻⁸ | 4,0294×10⁻⁵ |

O máximo amostrado permaneceu em ω = 0,6381246 nas três resoluções e nas cinco amplitudes. O erro do determinante ficou abaixo de 7,4×10⁻¹⁴. Os extremos e as larguras mudam pouco ao refinar o tempo, e a largura aumenta monotonicamente nas cinco amplitudes.

## Correção da interpretação anterior

A alegação operacional de uma transição de uma para duas componentes dentro do intervalo [0,7120757324; 0,7120759277] **não é sustentada**. O verificador global não tinha resolução espectral suficiente para capturar a banda estreita em todas as amostras. A CI 49799255691 continua válida como registro do que sua grade detectou, mas sua contagem de componentes não representa a topologia espectral real com resolução adequada.

O dado mais robusto agora é a persistência de uma banda estreita positiva na janela local, em todas as amplitudes e resoluções testadas. O crescimento do expoente e da largura sugere uma evolução suave na faixa amostrada, mas cinco amplitudes não estabelecem uma lei contínua nem monotonicidade global.

## Próximo teste

Reduzir Δω para 10⁻⁷ em uma janela mais estreita em torno de ω ≈ 0,6381246, testar convergência das bordas e do máximo, e acrescentar pelo menos uma resolução temporal de 65536 subpassos. Comparar também a largura obtida por interpolação com a contagem direta de pontos positivos.

## Limites físicos

Este é ainda o oscilador amortecido de Hill/Floquet com modulação prescrita. Não demonstra uma instabilidade física do Espaço Nano-Oscilante, nem uma ressonância derivada de suas equações geométricas.
