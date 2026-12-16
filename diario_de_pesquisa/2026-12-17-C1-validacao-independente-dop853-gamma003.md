# Diário — validação independente DOP853 da monodromia C1

**Data:** 17/12/2026  
**CI final:** [49802386148](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49802386148) — aprovada.

## Resultado

A integração DOP853 foi comparada com o propagador por exponenciais matriciais congeladas em nove combinações de três amplitudes e três frequências. Discrepâncias máximas:
- traço: 1,611×10⁻¹⁰;
- expoente líquido: 3,667×10⁻¹¹;
- determinante frente à identidade de Liouville: 3,886×10⁻¹⁵.

## Registro da falha inicial

A CI 49802263696 falhou porque o propagador de referência omitia o fator escalar exp(−γh) da exponencial matricial. A integração DOP853 já respeitava o determinante de Liouville. O verificador foi corrigido no commit 92832ea e a execução seguinte aprovou. A primeira falha permanece registrada para rastreabilidade.

## Interpretação

Dois métodos numéricos independentes concordam no traço e no expoente dentro das tolerâncias estabelecidas para os nove pontos. Isso fortalece a validação numérica local da banda estreita, mas não prova resultados globais nem conexão com o modelo físico do Espaço Nano-Oscilante.

## Próximo passo

Documentar a transformação para a forma padrão de Mathieu e fixar a correspondência entre parâmetros (a,q), frequência e expoente de Floquet.

- [Modelo e resultados](../modelo/C1-validacao-independente-dop853-gamma003.md)
- [Verificador](../verificadores/C1_validacao_independente_dop853_gamma003.py)
- [Workflow](../.github/workflows/C1-validacao-independente-dop853-gamma003.yml)
