# Diário — verificação da transformação para Mathieu por monodromia

**Data:** 16/12/2026

Foi criado um teste de três vias: integração direta do oscilador amortecido (q(t)), integração da variável desamortecida (y(t)) e integração da equação padrão de Mathieu em (z=\Omega t/2). O teste compara as matrizes fundamentais completas sob as transformações de similaridade, além dos determinantes de Liouville.

O objetivo é detectar erros de convenção, escala temporal ou fator de amortecimento que poderiam passar despercebidos em uma comparação apenas de expoentes.

**Estado:** verificador e workflow adicionados; CI pendente.

- [Derivação](../modelo/C1-mapeamento-mathieu.md)
- [Protocolo e resultados](../modelo/C1-mapeamento-mathieu-monodromia.md)
- [Verificador](../verificadores/C1_mapeamento_mathieu_monodromia.py)
- [Workflow](../.github/workflows/C1-mapeamento-mathieu-monodromia.yml)
