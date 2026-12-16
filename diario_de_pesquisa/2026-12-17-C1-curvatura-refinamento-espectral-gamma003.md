# Diário — refinamento espectral da curvatura local (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Motivação

A CI 49780192321 confirmou inclinação positiva nas duas resoluções, mas a curvatura mudou de sinal e magnitude entre elas. Não aceitar o ajuste grosso como evidência de convexidade ou concavidade.

## Protocolo

Mesmo intervalo de 13 amplitudes, com 6401/2048, 12801/2048 e 12801/4096. O verificador compara ajuste quadrático e segundas diferenças.

- [Verificador](../verificadores/C1_curvatura_refinamento_espectral_gamma003.py)
- [Workflow](../.github/workflows/C1-curvatura-refinamento-espectral-gamma003.yml)

## Estado

Experimento preparado; nenhuma conclusão sobre curvatura será antecipada antes da CI.

## Limites

Mesmo convergindo, a estimativa é local e depende da janela espectral; não é uma lei geral nem demonstra ressonância no Espaço Nano-Oscilante.
