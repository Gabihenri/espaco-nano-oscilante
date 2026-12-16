# Diário — rastreamento dos picos nas 13 amplitudes (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

Após a CI [49783703428](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49783703428), que homologou a convergência temporal dos picos em cinco amplitudes selecionadas, foi aberto um rastreamento em todas as 13 amplitudes da amostra.

O novo protocolo mantém as duas janelas espectrais (meias-larguras 0,32 e 0,40), espaçamento 2,5×10⁻⁵ e as resoluções de 4096/8192 subpassos. Para cada amplitude, registra a contagem de máximos locais positivos, os dois maiores picos, interpolação, curvatura e erro do determinante.

**Estado:** aguardando CI. A sequência de contagens será tratada como detecção em grade, não como topologia de bandas contínuas.

- [Modelo e protocolo](../modelo/C1-rastreamento-picos-todas-amplitudes-gamma003.md)
- [Verificador](../verificadores/C1_rastreamento_picos_todas_amplitudes_gamma003.py)
- [Workflow](../.github/workflows/C1-rastreamento-picos-todas-amplitudes-gamma003.yml)
