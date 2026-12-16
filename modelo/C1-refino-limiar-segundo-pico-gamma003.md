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

## Resultado — CI aprovada

Workflow: [C1 — refine second peak onset gamma 0.03](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49785423207). Job `refine-second-peak-onset` concluído com sucesso.

Nas quatro combinações (dois espaçamentos espectrais × duas resoluções temporais), a sequência de contagens foi idêntica:

`[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2]`.

O primeiro segundo máximo positivo ocorreu no índice 15:

- índice 14: ε = 0,7120757324 — um máximo positivo;
- índice 15: ε = 0,7120772949 — dois máximos positivos;
- índice 16: ε = 0,7120788574 — dois máximos positivos.

Assim, o limiar operacional observado está delimitado por

[
0{,}7120757324 < epsilon_{\mathrm{onset}} \leq 0{,}7120772949.
]

No índice 15, o segundo máximo foi interpolado em frequência aproximadamente 0,6381247, com expoente entre 1,9243×10⁻⁷ e 1,9917×10⁻⁷ nas duas resoluções temporais. No índice 16, o expoente ficou entre 3,9347×10⁻⁷ e 4,0021×10⁻⁷.

O maior erro absoluto do determinante da matriz de monodromia foi 6,173×10⁻¹⁴. Nenhum dos 17 pontos apresentou divergência de contagem entre as quatro configurações.

## Interpretação

A coincidência do primeiro índice detectado nas quatro configurações sustenta a robustez **operacional e discreta** do onset dentro da janela e das malhas testadas. O segundo máximo nasce muito próximo de zero: sua pequena altura no primeiro ponto detectado recomenda cautela com tolerâncias numéricas, arredondamento e detector de máximos locais.

O intervalo acima não é uma estimativa certificada de uma bifurcação contínua. É apenas o intervalo de amplitude que contém a primeira detecção na malha uniforme adotada. A concordância entre as resoluções não exclui um deslocamento sub-malha nem garante que o ramo de máximos tenha sido rastreado continuamente.

## Limites

O modelo continua sendo um oscilador amortecido de Hill/Floquet com modulação prescrita. Não foi derivado das equações físicas autoconsistentes do Espaço Nano-Oscilante. O experimento não demonstra a existência de uma segunda banda contínua, uma bifurcação física ou qualquer mecanismo de ressonância no sistema cosmológico proposto.

## Próximo teste

Refinar o intervalo operacional com uma malha de amplitudes mais estreita e um detector complementar baseado em continuidade/rastreamento do ramo do segundo máximo, repetindo ao menos as duas resoluções espectrais. Registrar separadamente o limiar de positividade do expoente e o surgimento de um máximo local; são condições distintas.
