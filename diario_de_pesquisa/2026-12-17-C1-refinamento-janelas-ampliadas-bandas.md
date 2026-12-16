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


## Adendo — auditoria dos logs da CI 49778143923

A execução [49778143923](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49778143923) terminou em **success**. O job `wide-window-refinement` executou integralmente. A ampliação das janelas não provocou rejeição de nenhum dos seis brackets. A bisseção reportou:

| \(\gamma\) | Ordem | Último estável | Primeiro instável | Largura |
|---:|---:|---:|---:|---:|
| 0.01 | 3 | 0.4974121094 | 0.4974243164 | 1.221×10⁻⁵ |
| 0.01 | 4 | 0.6393310547 | 0.6393432617 | 1.221×10⁻⁵ |
| 0.02 | 3 | 0.6239379883 | 0.6239501953 | 1.221×10⁻⁵ |
| 0.02 | 4 | 0.7553955078 | 0.7554077148 | 1.221×10⁻⁵ |
| 0.03 | 3 | 0.7120727539 | 0.7120849609 | 1.221×10⁻⁵ |
| 0.04 | 3 | 0.7821777344 | 0.7821899414 | 1.221×10⁻⁵ |

A auditoria dos dois níveis de resolução produziu `CAUTION` para ordem 3 em \(\gamma=0.01\) e \(0.03\). Em ambos, o extremo chamado instável ficou abaixo de \(10^{-6}\) na resolução (3201,1024) e acima desse valor em (6401,2048). Portanto, a CI aprovou o cálculo, mas não autoriza homologar esses dois brackets como estáveis em resolução. Os quatro casos restantes preservaram as classificações operacionais.

O erro máximo do determinante transformado foi da ordem de \(2.5\times10^{-14}\). Esse controle não substitui a convergência do expoente de Floquet nem resolve a dependência do limiar operacional.

### Decisão

1. Registrar os seis intervalos como brackets exploratórios refinados em janela ampliada.
2. Marcar os casos \((\gamma,n)=(0.01,3)\) e \((0.03,3)\) como **provisórios / sensíveis à resolução**.
3. Não ajustar uma lei de limiar com esses dados ainda; primeiro realizar uma análise dedicada de convergência do expoente e sensibilidade ao corte \(10^{-6}\).
4. Manter a interpretação limitada ao oscilador de Mathieu amortecido com modulação prescrita. Não inferir ressonância física no modelo cosmológico.

**Estado:** CI aprovada; auditoria científica registrada com duas ressalvas de resolução.
