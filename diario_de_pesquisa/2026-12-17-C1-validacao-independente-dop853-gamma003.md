# Diário — validação independente DOP853 da monodromia C1

**Data:** 17/12/2026  
**Motivação:** testar a banda estreita com um integrador adaptativo independente do propagador matricial de passos fixos.

## Protocolo

Integração direta do sistema amortecido original com DOP853, três amplitudes e três frequências locais. A matriz de monodromia será comparada com o produto de exponenciais de matrizes congeladas usado como controle. O determinante também será confrontado com a identidade de Liouville, det M = exp(−2γT).

## Estado

Verificador e workflow criados; CI pendente. A checagem é numérica e local.

- [Modelo e protocolo](../modelo/C1-validacao-independente-dop853-gamma003.md)
- [Verificador](../verificadores/C1_validacao_independente_dop853_gamma003.py)
- [Workflow](../.github/workflows/C1-validacao-independente-dop853-gamma003.yml)
