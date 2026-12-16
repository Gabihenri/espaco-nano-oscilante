# Diário — resultado do refinamento da transição de componentes C1

**Data:** 17/12/2026  
**CI:** [49799255691](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49799255691) — aprovada.

## Resultado

A varredura de nove amplitudes e três resoluções temporais confirmou uma componente principal em ω ≈ 0,9579415991 em todas as amostras. A componente estreita em torno de ω ≈ 0,6381165991 foi detectada:
- somente em 16384 subpassos na segunda amplitude;
- em 8192 e 16384 na terceira e quarta amplitudes;
- em todas as três resoluções a partir de ε = 0,71207583005.

O máximo da componente secundária permanece muito pequeno, entre aproximadamente 10⁻⁹ e 2,23×10⁻⁸ na faixa analisada. O erro máximo do determinante foi 8,127×10⁻¹⁴.

## Leitura

A concordância das três resoluções a partir de ε = 0,71207583005 não fixa um limiar matemático: nas amplitudes anteriores, a contagem muda conforme a resolução temporal. Além disso, a largura estimada da componente secundária é comparável ou inferior ao espaçamento espectral global de 2,5×10⁻⁵. A interpolação linear de uma grade tão grossa não localiza com precisão os zeros de μ.

O resultado principal desta etapa é metodológico: a detecção do segundo pico exige simultaneamente refinamento temporal e espectral. A CI aprovada valida a execução e os controles numéricos codificados, não uma bifurcação contínua.

## Próximo passo

Executar uma varredura espectral local centrada em ω ≈ 0,6381166, com espaçamento ≤ 10⁻⁶, amplitudes concentradas na transição e resoluções temporais mais altas. Medir largura e expoente máximo da pequena componente sem depender da grade global.

- [Modelo e resultados](../modelo/C1-refino-transicao-componentes-gamma003.md)
- [Verificador](../verificadores/C1_refino_transicao_componentes_gamma003.py)
- [Workflow](../.github/workflows/C1-refino-transicao-componentes-gamma003.yml)
