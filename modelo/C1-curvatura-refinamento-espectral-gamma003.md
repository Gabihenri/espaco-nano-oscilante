# C1 — refinamento espectral da curvatura local para γ = 0,03

## Motivação

A auditoria de inclinação/curvatura encontrou inclinação positiva semelhante em duas resoluções, mas curvaturas com sinais opostos: +1.6789 na grade 3201/1024 e -0.2703 na grade 6401/2048. As segundas diferenças também oscilaram na grade grossa. A curvatura não está homologada.

## Protocolo

Repetir o mesmo intervalo de 13 amplitudes, centrado em ε=0.7120788574, com janela espectral de semi-largura 0.16 e três combinações:
- 6401 frequências / 2048 subpassos;
- 12801 frequências / 2048 subpassos;
- 12801 frequências / 4096 subpassos.

Comparar inclinação, curvatura quadrática, R², resíduo máximo e segundas diferenças. Controle do determinante ≤5e-10.

## Critério de interpretação

A curvatura só será considerada numericamente estável se seu sinal e magnitude convergirem entre refinamentos espectrais e temporais, e se as segundas diferenças não exibirem oscilações incompatíveis. Caso contrário, mantê-la não homologada e investigar localização do máximo espectral/interpolação.

## Limitações

A grade finita pode deslocar o máximo de Floquet e introduzir rugosidade em função da amplitude. O experimento continua restrito ao oscilador de Mathieu amortecido, não sendo uma previsão do modelo cosmológico.
