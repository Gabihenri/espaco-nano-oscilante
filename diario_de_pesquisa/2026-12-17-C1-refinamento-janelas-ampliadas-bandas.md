# Diário — refinamento de bandas em janelas ampliadas

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Resultado da varredura adaptativa

A CI [49777960384](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49777960384) terminou com sucesso. Com 3201 frequências, 1024 subpassos por período e amplitudes até 0.80, foram observadas as seguintes transições:

| \(\gamma\) | Ordem 3 | Ordem 4 |
|---:|---:|---:|
| 0.01 | (0.45, 0.50] | (0.60, 0.65] |
| 0.02 | (0.60, 0.65] | (0.75, 0.80] |
| 0.03 | (0.70, 0.75] | Sem detecção até 0.80 |
| 0.04 | (0.75, 0.80] | Sem detecção até 0.80 |
| 0.05 | Sem detecção até 0.80 | Sem detecção até 0.80 |

A expressão "sem detecção" é restrita às janelas e grades testadas. As transições são brackets discretos, não limiares contínuos.

## Nova etapa

Criado o verificador `C1_refinamento_janelas_ampliadas_bandas.py`, que reexamina seis brackets com janelas mais largas, 6401 frequências e 2048 subpassos por período. A rotina rejeita explicitamente um bracket se a classificação dos extremos mudar com a janela ampliada; não força a bisseção nesse caso.

**CI:** [workflow de refinamento em janelas ampliadas](../.github/workflows/C1-refinamento-janelas-ampliadas-bandas.yml).  
**Estado:** aguardando auditoria dos logs.

## Interpretação provisória

As novas detecções mostram que a ausência de instabilidade na grade anterior era, em alguns casos, uma limitação da faixa de amplitude examinada. Ainda não se sabe se os limiares obtidos nas janelas estreitas se mantêm com janelas ampliadas.

## Próximos passos

1. Auditar os brackets rejeitados ou confirmados após ampliação das janelas.
2. Comparar os limiares refinados entre resoluções.
3. Investigar a sensibilidade à janela espectral e ao critério \(10^{-6}\).
4. Não extrapolar para o modelo cosmológico sem derivação da modulação a partir das equações físicas do projeto.
