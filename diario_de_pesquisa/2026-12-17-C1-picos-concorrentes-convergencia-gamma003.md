# Diário — convergência dos picos concorrentes (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

A CI [49783194189](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49783194189) localizou máximo global interior e estável entre janelas 0,32 e 0,40. Também detectou dois máximos locais positivos em 7/13 amplitudes.

Foi aberto teste de convergência dos dois maiores picos locais, com cinco amplitudes representativas, duas janelas, malha espectral de 2,5×10⁻⁵ e 4096/8192 subpassos temporais. Para cada pico, o script registra frequência, expoente, curvatura discreta e aceitação da interpolação; compara os resultados entre resoluções e assinala alterações no número de picos detectados.

- [Modelo e protocolo](../modelo/C1-picos-concorrentes-convergencia-gamma003.md)
- [Verificador](../verificadores/C1_picos_concorrentes_convergencia_gamma003.py)
- [Workflow](../.github/workflows/C1-picos-concorrentes-convergencia-gamma003.yml)

**Estado:** aguardando CI. A detecção prévia de picos concorrentes é observacional na grade e não constitui classificação de bandas contínuas. Nenhuma inferência física é autorizada.
