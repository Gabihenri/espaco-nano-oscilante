# Diário — resultado da convergência fina da banda estreita C1

**Data:** 17/12/2026  
**CI:** [49801939731](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49801939731) — aprovada.

## Resultado

A malha local Δω = 2×10⁻⁷ e as resoluções de 16384, 32768 e 65536 subpassos detectaram exatamente uma componente positiva em cada uma das três amplitudes. Nenhuma banda tocou a borda da janela.

A posição do máximo parabólico ficou entre 0,6381248457 e 0,6381248547. A largura convergiu temporalmente:
- amplitude inferior: 1,735×10⁻⁵ → 1,883×10⁻⁵;
- amplitude intermediária: 3,068×10⁻⁵ → 3,154×10⁻⁵;
- amplitude superior: 3,977×10⁻⁵ → 4,043×10⁻⁵.

Os extremos são apresentados para a progressão 16384 → 65536. O erro máximo do determinante foi 1,223×10⁻¹³.

## Interpretação

A banda estreita é numericamente persistente e sua localização central converge com boa estabilidade. A largura ainda apresenta variação de aproximadamente 0,1–0,3×10⁻⁶ entre 32768 e 65536 subpassos. A tendência crescente com amplitude aparece nas três amostras, mas não permite inferir uma lei de escala.

A interpretação anterior de nascimento de uma segunda banda no intervalo estudado foi corrigida: a varredura global subamostrava a banda estreita.

## Próximo passo

Confrontar o propagador matricial com a formulação padrão de Mathieu, após a transformação de variável e normalização dos parâmetros. Buscar uma verificação independente dos expoentes e das bordas antes de avançar para ajustes empíricos.

- [Modelo e resultados](../modelo/C1-convergencia-banda-estreita-gamma003.md)
- [Verificador](../verificadores/C1_convergencia_banda_estreita_gamma003.py)
- [Workflow](../.github/workflows/C1-convergencia-banda-estreita-gamma003.yml)
