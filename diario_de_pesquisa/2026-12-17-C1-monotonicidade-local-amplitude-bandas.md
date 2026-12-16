# Diário — monotonicidade local em amplitude das bandas amortecidas

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Motivação

A CI de sensibilidade ao corte mostrou que os dois brackets de ordem 3 estão próximos de \(\mu_q=10^{-6}\). Para não inferir uma lei a partir de três pontos, foi preparado um teste local com 13 amplitudes por caso e duas resoluções.

## Protocolo

Casos \((\gamma,n)=(0.01,3)\) e \((0.03,3)\); amplitudes centradas em 0.4974182129 e 0.7120788574, com faixa de ±0.00015. As duas resoluções são (3201,1024) e (6401,2048). Registram-se expoente máximo, frequência do pico, incrementos sucessivos, discrepância entre resoluções e primeiro ponto acima dos cortes \(10^{-7},10^{-6},10^{-5}\).

- Verificador: [C1_monotonicidade_local_amplitude_bandas.py](../verificadores/C1_monotonicidade_local_amplitude_bandas.py)
- Workflow: [CI de monotonicidade local](../.github/workflows/C1-monotonicidade-local-amplitude-bandas.yml)

## Estado

Protocolo criado. Resultados aguardam a execução automatizada; nenhuma monotonicidade é antecipada.

## Limitações

Amostragem discreta em duas janelas/resoluções não demonstra monotonicidade global nem fronteira contínua. O resultado é restrito ao toy model de Mathieu amortecido.
