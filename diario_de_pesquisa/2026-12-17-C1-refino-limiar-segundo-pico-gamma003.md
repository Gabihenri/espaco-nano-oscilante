# Diário — refinamento do limiar operacional do segundo pico (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

O rastreamento em 13 amplitudes detectou um máximo local positivo nos índices 0–5 e dois nos índices 6–12, nas duas janelas e resoluções temporais. A primeira transição observada está entre ε=0,7120538574 e ε=0,7120788574.

Foi aberto refinamento nessa faixa com 17 amplitudes, uma janela espectral de meia-largura 0,40, espaçamentos 2,5×10⁻⁵ e 1,25×10⁻⁵ e resoluções temporais de 4096/8192 subpassos.

**Estado:** aguardando CI. O primeiro ponto com segundo máximo positivo será tratado como limiar operacional, sujeito à grade espectral e ao detector; não como bifurcação contínua.

- [Modelo e protocolo](../modelo/C1-refino-limiar-segundo-pico-gamma003.md)
- [Verificador](../verificadores/C1_refino_limiar_segundo_pico_gamma003.py)
- [Workflow](../.github/workflows/C1-refino-limiar-segundo-pico-gamma003.yml)
