# C1 — rastreamento dos picos nas 13 amplitudes (γ = 0,03)

## Pergunta

O segundo máximo local positivo observado em parte das amplitudes persiste, nasce/desaparece ou troca de ordenação ao percorrer toda a amostra de 13 amplitudes? A contagem detectada depende da resolução temporal?

## Protocolo executado

- γ = 0,03; centro de amplitude 0,7120788574 e 13 valores uniformes no intervalo centro ± 1,5×10⁻⁴;
- janelas espectrais de meias-larguras 0,32 e 0,40;
- espaçamento espectral 2,5×10⁻⁵;
- 4096 e 8192 subpassos temporais por período;
- contagem de todos os máximos locais com expoente positivo e registro dos dois maiores;
- interpolação parabólica, curvatura discreta e erro do determinante da monodromia.

## Resultados homologados

CI [49784186278](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49784186278), job `full-amplitude-peak-tracking`, concluída com sucesso.

Para ambas as janelas, a sequência de contagens em 8192 subpassos foi:
`[1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2]`.
A mesma sequência foi obtida em 4096 subpassos. Portanto, na amostra considerada, o segundo máximo local positivo é detectado a partir do índice 6 (sétimo ponto) e permanece detectável até o índice 12.

- Foram comparados 40 picos ranqueados entre resoluções;
- deslocamento máximo de frequência: 5,841515160476×10⁻⁹;
- deslocamento máximo do expoente: 9,249034711722×10⁻⁹;
- deslocamento máximo da curvatura discreta: 3,272382365083×10⁻⁵;
- nenhuma alteração na contagem de máximos entre as duas resoluções temporais;
- erro máximo do determinante da monodromia: 5,151×10⁻¹⁴;
- interpolação parabólica aceita para os picos registrados.

O expoente do pico dominante varia aproximadamente de 0,03355786 a 0,03361084. O segundo máximo positivo, quando detectado, é muito menor: aproximadamente 3,93×10⁻⁷ a 1,97×10⁻⁵ no intervalo de amplitudes. Ambos foram detectados em ambas as janelas.

## Interpretação

Há uma transição de contagem na grade de amplitudes: seis primeiros pontos com um máximo local positivo e sete últimos com dois. O segundo máximo cresce ao longo dos sete últimos pontos. A sequência é idêntica nas duas resoluções temporais e nas duas janelas investigadas.

Isso é evidência de robustez numérica do padrão amostrado, não demonstração de bifurcação contínua, nascimento de uma banda matemática ou continuidade de ramo. A primeira amplitude com segundo pico detectável está apenas localizada entre os índices 5 e 6 da amostra, sem refinamento do limiar.

## Próximo teste recomendado

Refinar a faixa entre os índices 5 e 6 com uma malha mais densa de amplitudes e manter duas resoluções temporais. Registrar separadamente a emergência do segundo máximo local e a positividade do seu expoente; testar sensibilidade à resolução espectral. O limiar encontrado continuará sendo operacional até uma análise de continuidade e convergência espectral.

## Limites

O coeficiente periódico é prescrito no toy model amortecido de Hill/Floquet. O teste não deriva a modulação das equações físicas do Espaço Nano-Oscilante e não permite inferência física direta.
