# Diário — varredura fina do onset do segundo pico (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Pergunta

Reduzir o intervalo operacional para o primeiro aparecimento do segundo máximo local positivo e testar a concordância entre resoluções.

## Protocolo

Nove amplitudes uniformes entre ε=0,7120757324 e ε=0,7120772949, janela espectral de meia-largura 0,40, espaçamentos espectrais 2,5×10⁻⁵ e 1,25×10⁻⁵, e 4096/8192 subpassos temporais. Foram contados máximos locais de expoente positivo, interpoladas as posições dos picos e auditado o determinante da monodromia.

## Resultado

CI aprovada: [run 49788288319](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49788288319), job `fine-amplitude-onset`.

As quatro combinações deram a sequência de contagens `[1,2,2,2,2,2,2,2,2]`. O primeiro segundo máximo apareceu em ε=0,7120759277; no extremo inferior ε=0,7120757324 havia apenas um máximo positivo.

O intervalo operacional foi reduzido a

[
0{,}7120757324 < \epsilon_{\mathrm{onset}} \leq 0{,}7120759277.
]

No primeiro ponto detectado, o segundo expoente interpolado ficou entre 1,6522×10⁻⁸ e 2,3260×10⁻⁸. O erro máximo do determinante foi 5,640×10⁻¹⁴. Não houve divergência de contagem nas quatro configurações.

## Interpretação e cautelas

A estabilidade entre malhas é favorável, mas a altura inicial do segundo máximo é muito pequena. A próxima auditoria deve variar explicitamente o limiar de positividade e elevar a resolução temporal. O resultado atual é um limiar operacional discreto, não uma bifurcação contínua certificada.

O modelo permanece um oscilador amortecido de Hill/Floquet com modulação prescrita, não derivado das equações físicas autoconsistentes do Espaço Nano-Oscilante.

## Próximo passo

Executar nova varredura no intervalo reduzido com mais amplitudes, 16384/32768 subpassos temporais e análise de sensibilidade a limiares positivos para o segundo máximo. Registrar separadamente a detecção de máximo local e o cruzamento de cada limiar de expoente.

- [Modelo e resultados](../modelo/C1-varredura-fina-onset-segundo-pico-gamma003.md)
- [Verificador](../verificadores/C1_varredura_fina_onset_segundo_pico_gamma003.py)
- [Workflow](../.github/workflows/C1-varredura-fina-onset-segundo-pico-gamma003.yml)
