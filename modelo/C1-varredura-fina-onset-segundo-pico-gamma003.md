# C1 — varredura fina do onset do segundo pico (γ = 0,03)

## Objetivo

Refinar o intervalo operacional de aparecimento do segundo máximo local positivo, inicialmente localizado em uma faixa mais larga pelo rastreamento anterior.

## Protocolo

- nove amplitudes uniformes entre 0,7120757324 e 0,7120772949, incluindo extremos;
- janela espectral de meia-largura 0,40;
- espaçamentos espectrais 2,5×10⁻⁵ e 1,25×10⁻⁵;
- 4096 e 8192 subpassos temporais;
- detector de máximos locais positivos, interpolação parabólica e auditoria do determinante da monodromia.

## Resultado — CI aprovada

Workflow [C1 — fine amplitude scan of second peak onset gamma 0.03](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49788288319), job `fine-amplitude-onset`, concluído com sucesso.

Nas quatro combinações de resolução, a sequência de contagens foi idêntica:

`[1,2,2,2,2,2,2,2,2]`.

O primeiro segundo máximo positivo ocorreu no índice 1:

- ε=0,7120757324: apenas um máximo positivo;
- ε=0,7120759277: dois máximos positivos.

O intervalo operacional fica refinado para

[
0{,}7120757324 < \epsilon_{\mathrm{onset}} \leq 0{,}7120759277.
]

No primeiro ponto detectado, a frequência interpolada do segundo máximo ficou entre 0,6381248405 e 0,6381248452. Seu expoente ficou entre 1,6522379×10⁻⁸ e 2,3259582×10⁻⁸, conforme a resolução temporal. A altura cresce monotonicamente nos pontos subsequentes da varredura apresentada, alcançando aproximadamente 1,99×10⁻⁷ no extremo superior.

O erro máximo absoluto do determinante da matriz de monodromia foi 5,640×10⁻¹⁴. Nenhum dos nove pontos apresentou divergência de contagem entre as quatro configurações.

## Interpretação

A concordância entre as duas malhas espectrais e as duas resoluções temporais sustenta a estabilidade operacional do primeiro ponto detectado. Entretanto, o expoente inicial é extremamente pequeno (ordem 10⁻⁸). A afirmação de positividade depende do cálculo numérico e do detector local, e deve ser submetida a teste explícito de limiares de positividade e maior resolução temporal.

O intervalo não certifica uma bifurcação contínua: apenas localiza a primeira detecção na malha usada. O resultado não demonstra nascimento de uma banda independente nem mecanismo físico no Espaço Nano-Oscilante.

## Próximo teste

Refinar novamente o intervalo com passos menores, aumentar os subpassos temporais e comparar o onset sob vários limiares para a altura do segundo máximo (incluindo zero e valores positivos pequenos). Separar a formação de um máximo local do cruzamento de seu expoente por zero.
