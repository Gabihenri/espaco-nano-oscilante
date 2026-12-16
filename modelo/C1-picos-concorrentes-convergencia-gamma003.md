# C1 — convergência dos picos concorrentes (γ = 0,03)

## Motivação

A varredura ampliada [CI 49783194189](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49783194189) detectou dois máximos locais positivos em 7/13 amplitudes, nas janelas com meia-largura 0,32 e 0,40. O máximo global amostrado ficou estável entre essas janelas, mas a identidade e a convergência dos picos locais ainda não haviam sido testadas.

## Protocolo executado

- Duas janelas: meia-largura 0,32 e 0,40;
- cinco amplitudes representativas (índices 0, 3, 6, 9, 12 dos 13 valores originais);
- espaçamento espectral 2,5×10⁻⁵;
- duas resoluções temporais: 4096 e 8192 subpassos por período;
- localização e interpolação parabólica dos dois maiores máximos locais positivos;
- curvatura discreta local e erro do determinante da monodromia;
- comparação de frequência, expoente e curvatura entre resoluções.

## Resultados homologados

CI [49783703428](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49783703428), job `competing-peak-resolution`, concluída com sucesso.

- Foram comparados 16 pares de picos (oito ocorrências de segundo pico em cada janela, contadas nas duas resoluções).
- Deslocamento máximo de frequência entre 4096 e 8192 subpassos: 5,841515160476×10⁻⁹.
- Deslocamento máximo do expoente de Floquet: 9,249034711722×10⁻⁹.
- Deslocamento máximo da curvatura discreta: 3,272382365083×10⁻⁵.
- Os determinantes da monodromia permaneceram com erro máximo inferior a 5,2×10⁻¹⁴, muito abaixo da tolerância 5×10⁻¹⁰.
- O máximo dominante foi interpolado em todas as amplitudes e janelas.
- Um segundo máximo local foi identificado nos índices 6, 9 e 12, mas não nos índices 0 e 3, nas duas resoluções e janelas. Portanto, a contagem de máximos detectados varia com a amplitude; não há mudança atribuível à resolução temporal testada.

A localização do pico dominante e a existência do segundo máximo, quando detectado, são numericamente estáveis entre as duas resoluções temporais consideradas. A estabilidade é condicional à grade espectral, ao método de interpolação e às amplitudes selecionadas.

## Interpretação e limites

O teste reforça a robustez numérica do pico dominante no domínio investigado e mostra um segundo máximo local de expoente positivo, muito menor, em parte das amplitudes. Não demonstra que esses máximos pertençam a duas bandas contínuas independentes, nem acompanha seus ramos por toda a amplitude. Tampouco prova a existência de máximo global contínuo.

O modelo é a equação de Hill/Floquet amortecida com modulação prescrita. O resultado não estabelece ressonância física no Espaço Nano-Oscilante, pois a modulação ainda não foi derivada das equações físicas do modelo.

## Próximo teste recomendado

Rastrear os máximos locais ao longo de todas as 13 amplitudes, em vez de apenas cinco amostras, com identificação explícita de nascimento, desaparecimento, troca de ordenação e proximidade entre picos. Manter a distinção entre topologia detectada na grade e estrutura contínua, e repetir em pelo menos duas resoluções temporais.
