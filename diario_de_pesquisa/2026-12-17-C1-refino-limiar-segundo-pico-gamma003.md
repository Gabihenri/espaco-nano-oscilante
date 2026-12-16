# Diário — refinamento do limiar operacional do segundo pico (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Pergunta

Verificar se o primeiro aparecimento do segundo máximo local com expoente positivo, previamente localizado entre ε=0,7120538574 e ε=0,7120788574, persiste sob refinamento da amplitude e variação das resoluções.

## Protocolo

Foram avaliadas 17 amplitudes uniformes no intervalo acima, janela espectral de meia-largura 0,40, espaçamentos espectrais 2,5×10⁻⁵ e 1,25×10⁻⁵ e 4096/8192 subpassos temporais por período. O verificador contou máximos locais com expoente estritamente positivo, aplicou interpolação parabólica aos picos detectados e auditou o determinante da matriz de monodromia.

## Resultado

CI aprovada: [run 49785423207](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49785423207), job `refine-second-peak-onset`.

As quatro combinações de resolução deram exatamente a sequência de contagens:

`[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2]`.

O primeiro segundo máximo positivo apareceu no índice 15, ε=0,7120772949. No índice 14, ε=0,7120757324, havia apenas um máximo positivo. O intervalo operacional observado é, portanto,

[
0{,}7120757324 < epsilon_{\mathrm{onset}} \leq 0{,}7120772949.
]

No primeiro ponto detectado, a frequência interpolada do segundo máximo ficou próxima de 0,6381247 e seu expoente foi da ordem de 2×10⁻⁷. No ponto seguinte, o expoente foi da ordem de 4×10⁻⁷. O maior erro do determinante foi 6,173×10⁻¹⁴. Não houve discordância de contagem entre resoluções em nenhum ponto.

## Interpretação e cautelas

A coincidência nas quatro configurações dá evidência de estabilidade do **limiar operacional na malha testada**. Como o expoente do segundo máximo é muito pequeno no primeiro ponto detectado, a conclusão permanece dependente do detector e da precisão numérica.

Não se conclui bifurcação contínua, nascimento de uma banda independente nem ressonância física. A amplitude crítica pode estar em qualquer ponto do intervalo delimitado e pode haver estrutura sub-malha.

## Próximo passo

Executar uma malha mais fina de amplitudes dentro do intervalo, acrescentando um rastreador de ramo que compare localização, altura e curvatura do segundo máximo entre amplitudes adjacentes. Distinguir: (i) formação de máximo local; (ii) cruzamento do expoente por zero. Esses eventos não devem ser confundidos.

- [Modelo e resultados](../modelo/C1-refino-limiar-segundo-pico-gamma003.md)
- [Verificador](../verificadores/C1_refino_limiar_segundo_pico_gamma003.py)
- [Workflow](../.github/workflows/C1-refino-limiar-segundo-pico-gamma003.yml)
