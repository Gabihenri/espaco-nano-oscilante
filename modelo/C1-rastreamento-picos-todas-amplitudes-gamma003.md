# C1 — rastreamento dos picos nas 13 amplitudes (γ = 0,03)

## Pergunta

O segundo máximo local positivo observado em parte das amplitudes persiste, nasce/desaparece ou troca de ordenação ao percorrer toda a amostra de 13 amplitudes? A contagem detectada depende da resolução temporal?

## Protocolo

- γ = 0,03; centro de amplitude 0,7120788574 e 13 valores uniformes no intervalo centro ± 1,5×10⁻⁴;
- janelas espectrais de meias-larguras 0,32 e 0,40;
- espaçamento espectral 2,5×10⁻⁵;
- 4096 e 8192 subpassos temporais por período;
- contagem de todos os máximos locais com expoente positivo e registro dos dois maiores;
- interpolação parabólica, curvatura discreta e erro do determinante da monodromia.

## Estado

Aguardando execução da CI. Nenhum resultado é antecipado.

## Critérios de interpretação

A comparação de contagens entre resoluções identifica sensibilidade numérica do detector. A sequência de contagens ao longo das amplitudes descreve somente a estrutura encontrada na grade finita. Sem controle de continuidade, bifurcações e convergência espectral, não se classificam bandas contínuas nem se afirma nascimento/desaparecimento matemático de ramos.

## Limites

O coeficiente periódico é prescrito no toy model amortecido de Hill/Floquet. O teste não deriva a modulação das equações físicas do Espaço Nano-Oscilante e não permite inferência física direta.
