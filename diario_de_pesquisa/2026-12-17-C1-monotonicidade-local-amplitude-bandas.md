# Diário — monotonicidade local em amplitude das bandas amortecidas

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Motivação

A CI de sensibilidade ao corte mostrou que os dois brackets de ordem 3 estão próximos de \(\mu_q=10^{-6}\). Para não inferir uma lei a partir de três pontos, foi preparado um teste local com 13 amplitudes por caso e duas resoluções.

## Protocolo

Casos \((\gamma,n)=(0.01,3)\) e \((0.03,3)\); amplitudes centradas em 0.4974182129 e 0.7120788574, com faixa de ±0.00015. As duas resoluções são (3201,1024) e (6401,2048). Registram-se expoente máximo, frequência do pico, incrementos sucessivos, discrepância entre resoluções e primeiro ponto acima dos cortes \(10^{-7},10^{-6},10^{-5}\).

- Verificador: [C1_monotonicidade_local_amplitude_bandas.py](../verificadores/C1_monotonicidade_local_amplitude_bandas.py)
- Workflow: [CI de monotonicidade local](../.github/workflows/C1-monotonicidade-local-amplitude-bandas.yml)

## Resultado homologado — CI 49778957612

A execução [49778957612](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49778957612) terminou com sucesso. Para \(\gamma=.01\) e \(.03\), os 13 valores de \(\mu_{q,\max}\) foram não decrescentes nas duas resoluções (3201/1024 e 6401/2048). Incrementos mínimos: 1.52979e-6 e 3.20886e-6 na resolução grossa; 1.52979e-6 e 3.21715e-6 na fina. Diferenças máximas entre resoluções: 3.59e-8 e 2.02e-7, respectivamente. O erro do determinante ficou na ordem de 1e-14.

O primeiro ponto acima de 1e-6 coincidiu entre resoluções em ambos os casos: ε=.4974432129 para γ=.01 e ε=.7121038574 para γ=.03. Para corte 1e-5 no segundo caso houve diferença de uma amostra (.7121788574 contra .7121538574). Portanto, a monotonicidade local foi homologada no intervalo amostrado, mas a posição de cruzamentos operacionais continua dependente do corte e da discretização.

## Conclusão e limites

A auditoria confirma regularidade local no toy model e não certifica derivada contínua, monotonicidade global ou fronteira contínua. A modulação ainda não foi derivada das equações do Espaço Nano-Oscilante.

## Limitações

Amostragem discreta em duas janelas/resoluções não demonstra monotonicidade global nem fronteira contínua. O resultado é restrito ao toy model de Mathieu amortecido.
