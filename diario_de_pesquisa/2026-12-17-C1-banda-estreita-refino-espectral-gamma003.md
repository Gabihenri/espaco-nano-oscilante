# Diário — resultado do refinamento espectral local da banda estreita C1

**Data:** 17/12/2026  
**CI:** [49801579192](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49801579192) — aprovada.

## Resultado

Na janela local [0,6380366; 0,6381966], com Δω = 10⁻⁶, foram encontradas uma componente positiva em todas as cinco amplitudes testadas e em todas as três resoluções temporais (8192, 16384 e 32768 subpassos).

O máximo amostrado permaneceu em ω = 0,6381246. O expoente máximo cresceu de 1,2680×10⁻⁹ para 1,5938×10⁻⁸ entre a primeira amplitude e a última (na resolução de 8192 a 32768, respectivamente). Na resolução de 32768, a largura interpolada cresceu de 1,8533×10⁻⁵ para 4,0294×10⁻⁵. O erro máximo do determinante foi 7,394×10⁻¹⁴.

## Correção científica

A hipótese de que a segunda banda nascia dentro do intervalo de amplitudes analisado não é sustentada. A varredura global com Δω = 2,5×10⁻⁵ não resolvia a banda estreita em todas as amplitudes. A contagem anterior de uma ou duas componentes era, portanto, sensível à subamostragem espectral. A CI 49799255691 permanece como registro válido do comportamento de sua grade, mas não como evidência de uma transição espectral real.

Os novos dados sustentam a presença de uma banda estreita positiva ao longo de toda a faixa local testada e crescimento de sua largura e expoente máximo. Não estabelecem uma lei contínua nem monotonicidade fora das cinco amplitudes.

## Próximo passo

Refinar a grade para Δω = 10⁻⁷ em torno de ω ≈ 0,6381246, adicionar 65536 subpassos e comparar bordas interpoladas com contagem direta de pontos positivos.

- [Modelo e resultados](../modelo/C1-banda-estreita-refino-espectral-gamma003.md)
- [Verificador](../verificadores/C1_banda_estreita_refino_espectral_gamma003.py)
- [Workflow](../.github/workflows/C1-banda-estreita-refino-espectral-gamma003.yml)
