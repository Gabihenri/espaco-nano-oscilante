# Diário — convergência dos picos concorrentes (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

A CI [49783194189](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49783194189) localizou máximo global interior e estável entre janelas 0,32 e 0,40. Também detectou dois máximos locais positivos em 7/13 amplitudes. Foi então aberto teste de convergência dos dois maiores picos locais.

A CI [49783703428](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49783703428), job `competing-peak-resolution`, concluiu com sucesso. O protocolo comparou cinco amplitudes (índices 0, 3, 6, 9 e 12), duas janelas (meias-larguras 0,32 e 0,40), espaçamento espectral 2,5×10⁻⁵ e 4096/8192 subpassos temporais.

Resultados:
- 16 pares de picos comparados;
- deslocamento máximo de frequência: 5,841515160476×10⁻⁹;
- deslocamento máximo do expoente: 9,249034711722×10⁻⁹;
- deslocamento máximo da curvatura discreta: 3,272382365083×10⁻⁵;
- erro máximo do determinante da monodromia: inferior a 5,2×10⁻¹⁴;
- pico dominante interpolado em todas as amostras;
- segundo máximo local positivo detectado apenas nos índices 6, 9 e 12, não nos índices 0 e 3, em ambas as resoluções.

A contagem de picos detectados é dependente da amplitude amostrada, não da resolução temporal comparada. O segundo pico, quando presente, é numericamente estável entre as duas resoluções, mas seu expoente é muito menor que o do pico dominante.

**Conclusão:** homologada a convergência numérica dos picos detectados sob este protocolo finito. Não se conclui a existência de duas bandas contínuas independentes, nem de extremos contínuos globais. A modulação segue prescrita no toy model e não derivada da física do Espaço Nano-Oscilante.

Próximo passo: rastrear os picos nas 13 amplitudes e registrar nascimento/desaparecimento e eventuais trocas de ordenação, sem converter detecção em grade em classificação topológica contínua.

- [Modelo e protocolo](../modelo/C1-picos-concorrentes-convergencia-gamma003.md)
- [Verificador](../verificadores/C1_picos_concorrentes_convergencia_gamma003.py)
- [Workflow](../.github/workflows/C1-picos-concorrentes-convergencia-gamma003.yml)
