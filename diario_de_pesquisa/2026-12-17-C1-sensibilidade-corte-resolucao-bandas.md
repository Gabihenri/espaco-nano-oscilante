# Diário — sensibilidade ao corte e à resolução dos limiares secundários

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Motivação

A auditoria da CI [49778143923](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49778143923) encontrou dois brackets de ordem 3 cujos extremos mudaram de classe entre as resoluções (3201,1024) e (6401,2048). Em ambos, o expoente do extremo superior ficou muito próximo de \(10^{-6}\). A próxima verificação isola a sensibilidade ao corte operacional.

## Protocolo registrado

O verificador amostra três amplitudes por caso — extremo inferior, ponto médio e extremo superior — para \(\gamma=0.01\) e \(0.03\), ordem 3. Compara duas resoluções e três cortes (\(10^{-7},10^{-6},10^{-5}\)), mantendo janela ampliada e controle do determinante.

**Verificador:** [C1_sensibilidade_corte_resolucao_bandas.py](../verificadores/C1_sensibilidade_corte_resolucao_bandas.py)  
**Workflow:** [CI de sensibilidade ao corte e à resolução](../.github/workflows/C1-sensibilidade-corte-resolucao-bandas.yml)

## Estado

Protocolo criado; resultados aguardam execução da CI. Nenhuma conclusão numérica nova é antecipada.

## Limitação

Amostragem local em três amplitudes não prova monotonicidade nem localiza uma fronteira contínua. O experimento permanece no toy model de Mathieu amortecido.
