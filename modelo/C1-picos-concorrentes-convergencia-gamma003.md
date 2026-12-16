# C1 — convergência dos picos concorrentes (γ = 0,03)

## Motivação

A varredura ampliada [CI 49783194189](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49783194189) detectou dois máximos locais positivos em 7/13 amplitudes, nas janelas com meia-largura 0,32 e 0,40. O máximo global amostrado ficou estável entre essas janelas, mas a identidade e a convergência dos picos locais ainda não foram testadas.

## Protocolo

- Duas janelas: meia-largura 0,32 e 0,40;
- cinco amplitudes representativas (índices 0, 3, 6, 9, 12 dos 13 valores originais);
- espaçamento espectral 2,5×10⁻⁵;
- duas resoluções temporais: 4096 e 8192 subpassos por período;
- localização e interpolação parabólica dos dois maiores máximos locais positivos;
- curvatura discreta local e erro do determinante da monodromia;
- comparação de frequência, expoente e curvatura entre resoluções.

## Critérios

A estabilidade de um pico requer correspondência de número e ordenação dos máximos entre resoluções, interpolações interiores e deslocamentos pequenos em frequência, expoente e curvatura. Mudanças no número de picos são registradas como mudança topológica da estrutura detectada em grade, sem interpretação contínua automática.

## Estado

CI aguardando execução. Nenhum resultado numérico é antecipado.

## Limites

A amostragem usa cinco amplitudes, duas janelas e duas resoluções temporais. Mesmo com convergência, não haverá prova de extremos contínuos globais, nem derivação física da modulação no Espaço Nano-Oscilante.
