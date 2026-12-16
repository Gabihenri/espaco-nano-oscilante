# C1 — domínio espectral ampliado (γ = 0,03)

## Motivação

Na auditoria de janela [CI 49782676168](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49782676168), o máximo do espectro amostrado atingiu a borda superior para meia-largura 0,24. O ajuste local estável observado em janelas até 0,16 não deve ser extrapolado.

## Protocolo

- Oscilador de Mathieu amortecido transformado, com γ=0,03 e ordem 3;
- 13 amplitudes em torno de ε=0,7120788574;
- meias-larguras 0,28; 0,32; 0,40;
- espaçamento-alvo 5×10⁻⁵;
- 2048 subpassos temporais por período;
- localização do máximo global amostrado, interpolação parabólica interior, contagem de máximos locais positivos e erro do determinante da monodromia;
- erro máximo admissível do determinante: 5×10⁻¹⁰.

## Critérios

O experimento procura verificar se o ramo que alcançou a borda em 0,24 encontra um máximo interior nas janelas ampliadas ou continua crescente até outra borda. Resultados são comparações em grade finita; interpolação só é aceita para máximo interior com curvatura local apropriada. Não será inferida unicidade contínua.

## Estado

Aguardando execução da CI. Nenhum resultado é antecipado.

## Limites

Trata-se de um oscilador de Mathieu com coeficientes prescritos. Mesmo uma banda espectral numericamente localizada não demonstra que a modulação exista nas equações físicas do Espaço Nano-Oscilante, nem estabelece backreaction ou compatibilidade FLRW.
