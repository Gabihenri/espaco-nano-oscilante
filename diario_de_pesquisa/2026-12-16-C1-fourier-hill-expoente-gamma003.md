# Diário — resultado do expoente independente Fourier–Hill para C1

**Data:** 16/12/2026  
**CI:** [49803511793](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49803511793) — aprovada.

## Resultado

O método Fourier–Hill no setor antiperiódico (\nu=1-i\sigma) concordou com o expoente extraído da monodromia amortecida em três pares:
- ε=0,7120757568125; Ω=0,6381155: σ=0,094026865297605; μq=8,1406964×10⁻¹¹;
- ε=0,7120758056375; Ω=0,63812485: σ=0,094025518042233; μq=9,7984364×10⁻⁹;
- ε=0,7120758544625; Ω=0,6381345: σ=0,094024104390765; μq=1,2421674×10⁻⁸.

A discrepância máxima Fourier–Hill versus monodromia foi 1,701×10⁻¹². O espalhamento máximo entre truncagens N=6–20 foi 1,700×10⁻¹². Para N≥8, o resíduo imaginário foi inferior a 1,9×10⁻¹³. O erro máximo do determinante foi 2,442×10⁻¹⁵.

## Interpretação e ressalva

Há concordância entre método espectral e integração temporal. O primeiro ponto, porém, tem crescimento líquido estimado de apenas 8,1×10⁻¹¹, muito próximo de zero; sua positividade é sensível à precisão e não deve ser promovida a afirmação robusta.

## Próximo passo

Mapear localmente o resíduo amortecido no plano (a,Q), controlando truncagem e precisão, e determinar a fronteira em que o expoente de Mathieu supera o amortecimento.

- [Formulação e resultados](../modelo/C1-fourier-hill-expoente-gamma003.md)
- [Mapeamento Mathieu](../modelo/C1-mapeamento-mathieu.md)
- [Verificador](../verificadores/C1_fourier_hill_expoente_gamma003.py)
