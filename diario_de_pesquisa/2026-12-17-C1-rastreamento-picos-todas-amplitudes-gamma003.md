# Diário — rastreamento dos picos nas 13 amplitudes (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

A CI [49784186278](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49784186278), job `full-amplitude-peak-tracking`, concluiu com sucesso. Foram varridas 13 amplitudes, duas janelas espectrais (meias-larguras 0,32 e 0,40), espaçamento 2,5×10⁻⁵ e 4096/8192 subpassos temporais.

Nas duas janelas e resoluções, a sequência de contagens de máximos locais positivos foi:
`[1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2]`.

Assim, o segundo máximo local positivo passa a ser detectado a partir do índice 6 e persiste até o índice 12 da amostra. Seu expoente é muito menor que o do pico dominante: cerca de 3,93×10⁻⁷ a 1,97×10⁻⁵ nos pontos em que aparece. O pico dominante tem expoente aproximadamente 0,03356–0,03361.

A auditoria comparou 40 picos ranqueados entre resoluções:
- deslocamento máximo de frequência: 5,841515160476×10⁻⁹;
- deslocamento máximo do expoente: 9,249034711722×10⁻⁹;
- deslocamento máximo da curvatura: 3,272382365083×10⁻⁵;
- erro máximo do determinante: 5,151×10⁻¹⁴;
- zero mudanças na contagem entre resoluções.

**Conclusão:** padrão amostrado robusto nas duas resoluções e janelas. O aparecimento entre os índices 5 e 6 é apenas um limiar operacional na grade de amplitudes; não é prova de bifurcação contínua ou de duas bandas independentes.

Próximo passo: refinar a faixa entre os índices 5 e 6, aumentando a densidade em amplitude e mantendo controles de resolução temporal e espectral.

- [Modelo e protocolo](../modelo/C1-rastreamento-picos-todas-amplitudes-gamma003.md)
- [Verificador](../verificadores/C1_rastreamento_picos_todas_amplitudes_gamma003.py)
- [Workflow](../.github/workflows/C1-rastreamento-picos-todas-amplitudes-gamma003.yml)
