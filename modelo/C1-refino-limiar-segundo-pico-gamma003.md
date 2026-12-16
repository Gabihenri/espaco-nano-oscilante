# C1 — refinamento do limiar operacional do segundo pico (γ = 0,03)

## Pergunta

O segundo máximo local com expoente positivo aparece de forma estável em uma faixa estreita entre as amplitudes dos índices 5 e 6 da varredura anterior? Qual é a sensibilidade à resolução espectral e temporal?

## Protocolo

- Amplitude entre 0,7120538574 e 0,7120788574, com 17 pontos uniformes;
- janela espectral de meia-largura 0,40;
- espaçamentos espectrais 2,5×10⁻⁵ e 1,25×10⁻⁵;
- 4096 e 8192 subpassos temporais por período;
- contagem de máximos locais com expoente estritamente positivo;
- registro do segundo máximo, interpolação parabólica e erro do determinante da monodromia.

## Estado

Aguardando CI. Nenhum limiar numérico é antecipado.

## Interpretação prevista

O primeiro ponto da malha com segundo máximo positivo define somente um limiar operacional dependente do detector e das resoluções. Diferenças entre malhas devem ser reportadas; coincidência entre elas é evidência de robustez, não prova de bifurcação contínua.

## Limites

O modelo continua sendo um oscilador amortecido de Hill/Floquet com modulação prescrita. O experimento não demonstra a existência de uma segunda banda contínua nem qualquer mecanismo físico do Espaço Nano-Oscilante.
