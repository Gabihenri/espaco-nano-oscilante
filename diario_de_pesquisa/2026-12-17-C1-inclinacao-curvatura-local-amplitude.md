# Diário — inclinação e curvatura locais em amplitude

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Motivação

A auditoria anterior homologou monotonicidade não decrescente em 13 amplitudes para dois casos de ordem 3. O passo seguinte é quantificar a inclinação local e verificar se a aproximação linear é adequada, sem extrapolar para uma lei global.

## Protocolo

Dois casos \((\gamma,n)=(.01,3),(.03,3)\), mesma janela de amplitude e duas resoluções (3201/1024 e 6401/2048). O verificador ajusta polinômio quadrático e registra inclinação, curvatura, \(R^2\), resíduo e diferenças segundas.

- Verificador: [C1_inclinacao_curvatura_local_amplitude.py](../verificadores/C1_inclinacao_curvatura_local_amplitude.py)
- Workflow: [CI de inclinação e curvatura](../.github/workflows/C1-inclinacao-curvatura-local-amplitude.yml)

## Estado inicial

Experimento preparado; resultados dependem da execução da CI.

## Limites

Ajuste local em dados discretos, não prova de derivabilidade, monotonicidade global ou lei física. O modelo continua sendo Mathieu amortecido com modulação externa prescrita.
