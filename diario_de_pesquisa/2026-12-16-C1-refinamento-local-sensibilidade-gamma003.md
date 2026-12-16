# 2026-12-16 — refinamento local e sensibilidade da janela C1 (γ = 0,03)

## Resultado anterior auditado
A execução GitHub Actions `49805011829` concluiu com sucesso no job `expanded-frequency-domain`. O log reportou cinco amplitudes e 101 frequências em [0,6375; 0,6395], uma componente interior de crescimento positivo em cada linha, larguras entre 1,892903049694×10⁻⁵ e 4,047943030627×10⁻⁵, erro máximo de Liouville 6,883×10⁻¹⁵ e resíduo neutro máximo 1,804×10⁻¹⁶.

A execução fez checkout do commit `4ac82e5dc3cf068d73783b25b1f5e594e738c53d`, que contém o verificador e o workflow executados. Os commits posteriores de atualização dos índices não alteraram esse verificador.

## Questão metodológica identificada
Na malha ampla de 101 frequências, a janela instável ocupou apenas um ou dois pontos positivos por amplitude. O refinamento de Brent localizou as raízes, mas a contagem de componentes nessa malha ampla, isoladamente, não exclui componentes muito estreitas não amostradas.

## Nova verificação
Foi acrescentado `verificadores/C1_refinamento_local_sensibilidade_gamma003.py`, com:
- malha local de 81 frequências em [0,63808; 0,63817];
- repetição das cinco amplitudes;
- refinamento independente das fronteiras;
- repetição das raízes com tolerâncias de integração mais estritas e passo máximo reduzido;
- comparação com as fronteiras da execução anterior;
- controle de Liouville e monotonicidade das larguras.

A CI correspondente é `C1-refinamento-local-sensibilidade-gamma003.yml`.

## Estado epistemológico
- **Demonstrado numericamente pela CI 49805011829:** uma componente positiva detectada na malha ampla e raízes neutras refinadas para as cinco amplitudes.
- **Em verificação:** resolução local e sensibilidade das fronteiras a tolerâncias de integração.
- **Em aberto:** exclusão global de componentes não detectadas, continuidade global das curvas neutras e classificação/permuta dos ramos de Floquet.

Nenhuma fórmula universal para a largura foi ajustada. A expansão permanece limitada ao retângulo e às amplitudes explicitamente amostradas.
