# Diário — resultado da verificação da transformação para Mathieu por monodromia

**Data:** 16/12/2026  
**CI:** [49802907402](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49802907402) — aprovada.

## Resultado

O teste de três vias integrou o oscilador amortecido (q(t)), a variável transformada (y(t)) e a equação padrão de Mathieu (Y(z)). As matrizes fundamentais completas concordaram sob as transformações analíticas.

| Caso | erro máx. em M_y | erro máx. em M_q |
|---|---:|---:|
| ε=0,7120757568125; Ω=0,6381155 | 7,550×10⁻¹⁵ | 3,331×10⁻¹⁵ |
| ε=0,7120758056375; Ω=0,63812485 | 4,718×10⁻¹⁵ | 5,690×10⁻¹⁵ |
| ε=0,7120758544625; Ω=0,6381345 | 4,663×10⁻¹⁵ | 3,442×10⁻¹⁵ |

A maior discrepância dos traços amortecidos foi 3,553×10⁻¹⁵. Os determinantes obedeceram às identidades de Liouville, com erros máximos da ordem de 10⁻¹⁵.

## Interpretação

A correspondência algébrica para Mathieu e a convenção (Q=-2ε/Ω²) foram verificadas numericamente nas três amostras. A etapa audita a equivalência entre representações, mas não é uma solução espectral independente nem uma derivação física da modulação.

## Próximo passo

Obter os expoentes por uma formulação espectral de Hill ou por características de Mathieu, independente da integração temporal, e comparar com o limiar de amortecimento.

- [Derivação](../modelo/C1-mapeamento-mathieu.md)
- [Protocolo e resultados](../modelo/C1-mapeamento-mathieu-monodromia.md)
- [Verificador](../verificadores/C1_mapeamento_mathieu_monodromia.py)
- [Workflow](../.github/workflows/C1-mapeamento-mathieu-monodromia.yml)
