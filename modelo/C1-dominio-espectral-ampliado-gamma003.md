# C1 — domínio espectral ampliado (γ = 0,03)

## Motivação

Na auditoria de janela [CI 49782676168](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49782676168), o máximo amostrado atingiu a borda superior para meia-largura 0,24. A investigação ampliou o domínio para localizar esse comportamento.

## Protocolo

- Oscilador de Mathieu amortecido transformado, com γ=0,03 e ordem 3;
- 13 amplitudes em torno de ε=0,7120788574;
- meias-larguras 0,28; 0,32; 0,40;
- espaçamento-alvo 5×10⁻⁵;
- 2048 subpassos temporais por período;
- localização do máximo global amostrado, interpolação parabólica interior, contagem de máximos locais positivos e erro do determinante da monodromia;
- erro máximo admissível do determinante: 5×10⁻¹⁰.

## Resultado homologado — CI 49783194189

Workflow: [C1 — expanded spectral domain gamma 0.03](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49783194189), job `expanded-domain-audit`, sucesso.

| Meia-largura | Pontos | Interpolações aceitas | Máximo global na borda | Picos positivos locais |
|---:|---:|---:|---:|---:|
| 0,28 | 11.201 | 0/13 | 13/13 | 0–1 |
| 0,32 | 12.801 | 13/13 | 0/13 | 1–2 |
| 0,40 | 16.001 | 13/13 | 0/13 | 1–2 |

Para 0,28, o máximo global amostrado ficou na borda superior, em frequência 0,946366599136, e nenhuma interpolação foi aceita. Para 0,32 e 0,40, as frequências dos máximos interpolados ficaram entre 0,957932538931 e 0,957965927316; os expoentes líquidos máximos ficaram entre 0,033557823682 e 0,033610793189. Os resultados das duas janelas maiores coincidiram até a precisão reportada.

Em 7 das 13 amplitudes houve um segundo máximo local positivo detectado na grade. Nas demais, a rotina detectou apenas um. Isso constitui evidência de máximos locais concorrentes em parte das amostras, não prova de duas bandas contínuas independentes nem de sua topologia.

O erro máximo do determinante foi 2,642×10⁻¹⁴.

## Interpretação

**Homologado:** no domínio e na grade examinados, o máximo global amostrado deixa de estar na borda ao ampliar a meia-largura para 0,32; a localização do máximo interpolado e seu expoente são estáveis entre as janelas 0,32 e 0,40. A janela 0,28 ainda termina com o máximo na borda, mostrando que o intervalo precisa ultrapassar essa região para capturar o pico.

**Não homologado:** que esse máximo seja a continuação única do ramo anterior, que seja o máximo global em todo o espectro contínuo, que os máximos concorrentes correspondam a bandas independentes, ou que exista uma instabilidade física no Espaço Nano-Oscilante. A grade é finita, a resolução temporal fixa e a contagem de extremos é discreta.

## Próximo passo

Executar convergência independente em resolução espectral e temporal para as duas estruturas locais detectadas. Registrar separadamente frequência, expoente, curvatura e separação entre picos por amplitude; evitar chamar o máximo de 0,958 de continuação do ramo anterior antes de rastrear os extremos entre janelas e parâmetros.

## Limites físicos

Trata-se de um oscilador de Mathieu com coeficientes prescritos. O cálculo não deriva a modulação das equações físicas do Espaço Nano-Oscilante e não demonstra ressonância física, backreaction ou compatibilidade FLRW.
