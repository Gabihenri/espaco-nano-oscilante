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


## Adendo — resultados da sensibilidade ao corte e à resolução

A CI [49778706487](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49778706487) terminou com sucesso. Os expoentes máximos foram:

| \(\gamma\) | \(\epsilon\) | \(\mu_{max}\), (3201,1024) | \(\mu_{max}\), (6401,2048) |
|---:|---:|---:|---:|
| 0.01 | 0.4974121094 | 2.2570×10⁻⁷ | 2.6155×10⁻⁷ |
| 0.01 | 0.4974182129 | 5.9957×10⁻⁷ | 6.3542×10⁻⁷ |
| 0.01 | 0.4974243164 | 9.7342×10⁻⁷ | 1.0093×10⁻⁶ |
| 0.03 | 0.7120727539 | −5.9378×10⁻⁷ | −4.2166×10⁻⁷ |
| 0.03 | 0.7120788574 | 1.8974×10⁻⁷ | 3.6401×10⁻⁷ |
| 0.03 | 0.7120849609 | 9.7325×10⁻⁷ | 1.1497×10⁻⁶ |

A comparação de cortes \(10^{-7},10^{-6},10^{-5}\) mostrou que os casos problemáticos estão concentrados na vizinhança do corte \(10^{-6}\). No extremo superior de ambos os brackets, o expoente ultrapassa \(10^{-6}\) apenas na resolução maior. O corte mais permissivo \(10^{-7}\) classifica algumas amostras adicionais como instáveis; o corte \(10^{-5}\) não classifica nenhuma das seis amostras como instável.

Os erros do determinante ficaram abaixo de \(2.3\times10^{-14}\). Portanto, o alerta anterior não é evidência de falha de conservação do determinante: é sensibilidade do expoente ao corte e à resolução. Os brackets são operacionais, dependentes do protocolo; não se deve tratá-los como fronteiras universais.

**Decisão:** manter os dois brackets provisórios e relatar explicitamente o corte \(10^{-6}\), a janela e as resoluções. A amostragem local de três amplitudes não prova monotonicidade nem localiza uma fronteira contínua.
